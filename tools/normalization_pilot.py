#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Validate, search and export the five-excerpt spelling pilot; never rewrite text."""
import argparse
import hashlib
import json
from pathlib import Path

from source_pages import printed_label
from transcription_annotations import PAGE, load_annotations, reject_editorial

ROOT = Path(__file__).resolve().parents[1]


def fingerprint(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_pilot(root=ROOT):
    root = Path(root).resolve()
    data = json.loads((root/'catalogue/normalization-pilot.json').read_text())
    if data['schema_version'] != 1 or not data['records']:
        raise ValueError('Unsupported or empty normalization pilot')
    annotations = load_annotations(root)
    seen = set()
    for rule in data['rules'].values():
        if not rule['pairs'] or not rule['citations'] or not rule['decision']:
            raise ValueError('Missing rule evidence')
        for citation in rule['citations']:
            if citation not in data['authorities']:
                raise ValueError('Unknown rule citation')
    for row in data['records']:
        rid = row['id']
        if rid in seen:
            raise ValueError('Duplicate normalization ID: '+rid)
        seen.add(rid)
        folder = root/'books'/row['book']
        metadata = json.loads((folder/'book.json').read_text())
        parts = [(folder/'transcription'/p).resolve()
                 for p in metadata['transcription']['parts']]
        part = (root/row['source_file']).resolve()
        if part not in parts:
            raise ValueError('Source is not an editable book part: '+rid)
        if fingerprint(part) != row['source_file_sha256']:
            raise ValueError('Stale source fingerprint; review before updating: '+rid)
        texts = [p.read_text() for p in parts]
        text = texts[parts.index(part)]
        combined = ''.join(texts)
        part_start = sum(len(t) for t in texts[:parts.index(part)])
        page = row['pdf_page']
        if type(page) is not int or not 1 <= page <= metadata['source']['pdf_pages']:
            raise ValueError('Invalid PDF page: '+rid)
        milestones = list(PAGE.finditer(combined))
        fragment, heading = '', ''
        for index, milestone in enumerate(milestones):
            if int(milestone['gras'] or milestone['laek']) == page:
                end = milestones[index+1].start() if index+1 < len(milestones) else len(combined)
                fragment = combined[max(part_start, milestone.end()):min(part_start+len(text), end)]
                heading = milestone[0]
                break
        source = row['source_text']
        if (not isinstance(source, str) or not source.strip()
                or text.count(source) != 1 or source not in fragment
                or row['printed_page_label'] != printed_label(heading)):
            raise ValueError('Source excerpt/page mismatch: '+rid)
        reject_editorial(source, 'pilot source')
        reject_editorial(row['search_text'], 'pilot search')
        alignment = row['alignment']
        if (not alignment or ''.join(s['source'] for s in alignment) != source
                or ''.join(s['search'] for s in alignment) != row['search_text']):
            raise ValueError('Alignment does not reconstruct both layers: '+rid)
        for segment in alignment:
            a, b, rule = segment['source'], segment['search'], segment['rule']
            if not a or not b:
                raise ValueError('Empty alignment segment: '+rid)
            if rule is None:
                if a != b:
                    raise ValueError('Undeclared transformation: '+rid)
            elif (rule not in data['rules'] or [a, b] not in data['rules'][rule]['pairs']):
                raise ValueError('Transformation outside declared alignment pairs: '+rid)
        if row['language'] != 'is' and source != row['search_text']:
            raise ValueError('Foreign text changed by Icelandic policy: '+rid)
        # Include paragraph-level qualifications even when the excerpt does not
        # itself overlap a damaged letter (e.g. uppí in the lykst paragraph).
        applicable = {a['id'] for a in annotations
                      if a['source_file'] == row['source_file']
                      and a['pdf_page'] == page and source in a['source_text']}
        if set(row['editorial_annotation_ids']) != applicable:
            raise ValueError('Lost or unrelated editorial qualification: '+rid)
        if not row['qualifications'] or row['review_status'] not in {
                'reviewed—proposed', 'reviewed—open', 'excluded—foreign language'}:
            raise ValueError('Missing qualification or review status: '+rid)
        for identifier in applicable:
            annotation = next(a for a in annotations if a['id'] == identifier)
            # Preserve uncertain spans. Finer segments may normalize secure
            # letters elsewhere in the word while retaining its qualification.
            for span in annotation['readings']:
                if source in annotation['source_text']:
                    offset = annotation['source_text'].index(source)
                    start, end = span['start']-offset, span['end']-offset
                    position = 0
                    for segment in alignment:
                        next_position = position+len(segment['source'])
                        if max(start, position) < min(end, next_position):
                            if segment['source'] != segment['search']:
                                raise ValueError('Uncertain reading transformed: '+rid)
                        position = next_position
    return data


def export_pilot(root=ROOT):
    root = Path(root).resolve()
    data = load_pilot(root)
    data['export_format'] = 'transcription-depot-normalization-pilot/1'
    data['export_scope'] = 'Five proposed excerpts; not an MSA submission or full normalized edition.'
    data['books'] = {}
    for book in sorted({r['book'] for r in data['records']}):
        folder = root/'books'/book
        metadata = json.loads((folder/'book.json').read_text())
        data['books'][book] = {
            'metadata': metadata,
            'editorial_declaration_markdown': (folder/metadata['editorial']['declaration'].split('#', 1)[0]).read_text(),
        }
    ids = {i for r in data['records'] for i in r['editorial_annotation_ids']}
    data['editorial_annotations'] = [a for a in load_annotations(root) if a['id'] in ids]
    data['license_text'] = (root/'LICENSE').read_text()
    data['rights_scope'] = 'Depot editorial/transcription contributions only; third-party scans are not bundled or relicensed.'
    return data


def search_pilot(bundle, query):
    """Literal case-insensitive substring search, restricted to the five excerpts."""
    query = query.strip().casefold()
    if not query:
        raise ValueError('Query must not be empty')
    # Return complete records, including their mandatory qualifications.
    return [row for row in bundle['records']
            if query in row['source_text'].casefold() or query in row['search_text'].casefold()]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--export', type=Path, help='Write a portable JSON export')
    parser.add_argument('--query', help='Search only the five pilot excerpts')
    args = parser.parse_args()
    bundle = export_pilot(args.root)
    if args.export:
        args.export.write_text(json.dumps(bundle, ensure_ascii=False, indent=2)+'\n')
        print('Exported '+str(len(bundle['records']))+' qualified excerpts to '+str(args.export))
    if args.query is not None:
        print(json.dumps(search_pilot(bundle, args.query), ensure_ascii=False, indent=2))
    if args.query is None and not args.export:
        print('Validated '+str(len(bundle['records']))+' aligned excerpts ('+bundle['policy_version']+').')


if __name__ == '__main__':
    main()
