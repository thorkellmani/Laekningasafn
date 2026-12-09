#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Require direct, page-level source evidence for every catalogue symptom."""
import argparse
import csv
import json
import re
from collections import defaultdict
from pathlib import Path
from transcription_annotations import reject_editorial
from source_pages import arabic_number, matches_printed_locator, printed_label
from remedies import load_remedies

PAGE = re.compile(r'^## (?:PDF page (?P<gras>\d+).*|(?:Printed page .+|Unnumbered) — PDF (?P<laek>\d+))$', re.MULTILINE)


def read_csv(path):
    with path.open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))


def validate_associations(root, associations, evidence, page_cache):
    """Verify references and scope evidence; semantic review remains manual."""
    errors = []
    evidence_by_id = {row['evidence_id']: row for row in evidence}
    attestations = {}
    units = {}
    unit_books = {}
    sections = {}
    for folder in sorted((root / 'corpus/books').iterdir()):
        path = folder / 'indexes/ailment_attestations.csv'
        if path.is_file():
            attestations.update({row['id']: row for row in read_csv(path)})
        for name in ['sections.json', 'plant_entries.json']:
            path = folder / 'indexes' / name
            if not path.is_file():
                continue
            for unit in json.loads(path.read_text()):
                units[unit['id']] = unit
                unit_books[unit['id']] = folder.name
                locator = unit.get('section_number') if name == 'sections.json' else unit.get('entry_number')
                if locator is not None:
                    sections[(folder.name, str(locator))] = unit
    ids = set()
    pairs = set()
    for row in associations:
        rid = row['association_id']
        pair = (row['ailment_attestation_id'], row['symptom_evidence_id'])
        if not rid or rid in ids or pair in pairs:
            errors.append(f'Duplicate or empty association: {rid}')
        ids.add(rid)
        pairs.add(pair)
        anchor = attestations.get(pair[0])
        source = evidence_by_id.get(pair[1])
        if anchor is None or source is None:
            errors.append(f'Association has an unknown evidence reference: {rid}')
            continue
        if source['evidence_basis'] != 'description':
            kind = 'Question-prompt' if source['evidence_basis'] == 'question_prompt' else 'Name-only'
            errors.append(f'{kind} evidence cannot establish an association: {rid}')
        if anchor['book_id'] != source['book']:
            errors.append(f'Association evidence comes from different books: {rid}')
            continue
        heading = units.get(anchor['source_unit_id'])
        locator = source['section_number'] if source['book'] == 'laekningabok' else source['entry_number']
        target = sections.get((source['book'], locator))
        if heading is None or target is None:
            errors.append(f'Association lacks indexed source units: {rid}')
            continue
        mode = row.get('review_basis')
        try:
            context = json.loads(row.get('context_unit_ids', ''))
        except (TypeError, ValueError):
            context = None
        if (not isinstance(context, list) or not context
                or any(not isinstance(uid, str) for uid in context)):
            errors.append(f'Association lacks a valid context-unit list: {rid}')
            continue
        if (len(set(context)) != len(context)
                or heading['id'] not in context or target['id'] not in context
                or any(unit_books.get(uid) != source['book'] for uid in context)):
            errors.append(f'Association context omits its evidence or crosses books: {rid}')
        if mode == 'heading_context':
            if anchor['basis'] != 'heading' or source['book'] != 'laekningabok':
                errors.append(f'Association lacks a supported governing heading: {rid}')
            elif (not heading['topic_start'] or not heading['topic_title']
                  or heading['topic_title'] != target['topic_title']
                  or heading['chapter'] != target['chapter']
                  or target['sequence'] < heading['sequence']):
                errors.append(f'Association heading does not govern the symptom passage: {rid}')
            if any(unit.get('topic_start') and heading['sequence'] < unit['sequence'] <= target['sequence']
                   for uid, unit in units.items() if unit_books[uid] == source['book']):
                errors.append(f'Association crosses an intervening topic heading: {rid}')
            if not any(block['type'] == 'title' and block['text'] == anchor['source_text']
                       for block in heading['section_content']['blocks']):
                errors.append(f'Ailment anchor is not the cited source heading: {rid}')
        elif mode == 'same_unit':
            if heading['id'] != target['id']:
                errors.append(f'Same-unit relationship crosses source units: {rid}')
        elif mode == 'explicit_context':
            # Narrow cross-unit references/continued notes, individually reviewed.
            # This checks citation structure, not semantic truth or clinical validity.
            if (source['book'] != 'laekningabok' or heading['id'] == target['id']
                    or heading['chapter'] != target['chapter']
                    or not 0 < target['sequence'] - heading['sequence'] <= 3):
                errors.append(f'Explicit context is not a nearby forward reference: {rid}')
        else:
            errors.append(f'Unsupported association review basis: {rid}')
        if (not anchor['historical_name'].strip()
                or anchor['historical_name'] not in anchor['source_text']
                or (anchor['latin_name'] and anchor['latin_name'] not in anchor['source_text'])):
            errors.append(f'Ailment name lacks backing in the cited passage: {rid}')
        anchor_file = (root / anchor['source_file']).resolve()
        if not any(anchor['source_text'] in page for page in page_cache.get(anchor_file, {}).get(int(anchor['pdf_page']), [])):
            errors.append(f'Ailment passage lacks page-level source backing: {rid}')
        if not any(block['text'] == anchor['source_text']
                   and block['pdf_page'] == int(anchor['pdf_page'])
                   and block.get('printed_page') == int(anchor['printed_page_number'])
                   for block in heading['section_content']['blocks']):
            errors.append(f'Ailment attestation does not belong to its source unit: {rid}')
        if not any(block['text'] == source['source_context']
                   and block['pdf_page'] == int(source['pdf_page'])
                   and block.get('printed_page') == arabic_number(source['printed_page'])
                   and printed_label('Printed page '+str(block.get('printed_page_label') or block.get('printed_page') or '')) == (source['printed_page_label'] or None)
                   for block in target['section_content']['blocks']):
            errors.append(f'Symptom evidence does not belong to the cited source unit: {rid}')
        qualification = row['qualification_excerpt']
        try:
            reject_editorial(qualification, 'exact qualification excerpt')
        except ValueError as exc:
            errors.append(str(exc)+': '+rid)
        if not row['qualification_summary'].strip() or not qualification.strip() or qualification not in source['source_context']:
            errors.append(f'Association qualification lacks exact source backing: {rid}')
    return errors


def validate_source_reviews(root, reviews, evidence, associations):
    """Validate the bounded extraction ledger; missing units imply no review claim."""
    errors = []
    units = {}
    for book in (root / 'corpus/books').iterdir():
        for name in ['sections.json', 'plant_entries.json']:
            path = book / 'indexes' / name
            if path.is_file():
                units.update({u['id']: (book.name, u) for u in json.loads(path.read_text())})
    evidence_by_id = {r['evidence_id']: r for r in evidence}
    associations_by_id = {r['association_id']: r for r in associations}
    seen = set()
    for row in reviews:
        key = (row['book'], row['source_unit_id'], row['review_scope'])
        if key in seen or not row['review_scope'].strip() or not row['notes'].strip():
            errors.append(f'Duplicate or incomplete source review: {key}')
        seen.add(key)
        located = units.get(row['source_unit_id'])
        if (located is None or located[0] != row['book']
                or str(located[1].get('section_number') or '') != row['section_number']):
            errors.append(f'Source review has an invalid source locator: {key}')
            continue
        lists = {}
        for field in ['evidence_ids', 'association_ids']:
            try:
                ids = json.loads(row[field])
            except (TypeError, ValueError):
                ids = None
            if (not isinstance(ids, list) or any(not isinstance(x, str) for x in ids)
                    or len(set(ids)) != len(ids)):
                errors.append(f'Source review has an invalid citation list: {key}')
                lists[field] = []
            else:
                lists[field] = ids
        status = row['review_status']
        if status not in {'reviewed_added', 'reviewed_no_addition', 'reviewed_with_deferrals'}:
            errors.append(f'Unknown source-review status: {key}')
        if (status == 'reviewed_added' and not lists['evidence_ids']) or (status == 'reviewed_no_addition' and any(lists.values())):
            errors.append(f'Source-review status disagrees with its additions: {key}')
        for eid in lists['evidence_ids']:
            citation = evidence_by_id.get(eid)
            if (citation is None or citation['book'] != row['book']
                    or citation['section_number'] != row['section_number']
                    or (row['book'] == 'grasnytjar' and citation['entry_number'] != str(located[1].get('entry_number') or ''))):
                errors.append(f'Source review cites evidence from another unit: {key}')
            elif row['book'] == 'laekningabok' and not row['section_number']:
                if not any(block['text'] == citation['source_context']
                           and block['pdf_page'] == int(citation['pdf_page'])
                           for block in located[1]['section_content']['blocks']):
                    errors.append(f'Source review cites evidence outside its source unit: {key}')
        for aid in lists['association_ids']:
            association = associations_by_id.get(aid)
            if association is None or association['symptom_evidence_id'] not in lists['evidence_ids']:
                errors.append(f'Source review cites an unknown or unrelated association: {key}')
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--catalogue', type=Path, help='override the catalogue directory for validation')
    args = parser.parse_args()
    root = args.root.resolve()
    folder = args.catalogue or root / 'catalogue'
    symptoms = read_csv(folder / 'symptoms.csv')
    evidence = read_csv(folder / 'symptom_evidence.csv')
    associations = read_csv(folder / 'ailment_symptoms.csv')
    reviews = read_csv(folder / 'source_review.csv')
    errors = []
    labels = {}
    for row in symptoms:
        sid = row['symptom_id']
        if sid in labels or not sid.strip() or not row['label'].strip():
            errors.append(f'Duplicate or empty symptom definition: {sid}')
        labels[sid] = row['label']
        try:
            reject_editorial(row['label'], 'normalized symptom label')
        except ValueError as exc:
            errors.append(str(exc)+': '+sid)
    ids = set()
    backed = set()
    page_cache = {}
    for row in evidence:
        eid = row['evidence_id']
        if not eid or eid in ids:
            errors.append(f'Duplicate or empty evidence ID: {eid}')
        ids.add(eid)
        sid = row['symptom_id']
        if sid not in labels:
            errors.append(f'Evidence references undefined symptom: {sid}')
        if row['evidence_basis'] not in {'description', 'named_complaint', 'question_prompt'}:
            errors.append(f'Unsupported evidence basis: {eid}')
        book = root / 'corpus/books' / row['book']
        if not (book / 'book.json').is_file():
            errors.append(f'Unknown source book: {eid}')
            continue
        metadata = json.loads((book / 'book.json').read_text())
        if not re.fullmatch(r'[0-9]+', row['pdf_page']):
            errors.append(f'Missing page evidence: {eid}')
            continue
        page_number = int(row['pdf_page'])
        if not 1 <= page_number <= metadata['source']['pdf_pages']:
            errors.append(f'PDF page out of range: {eid}')
            continue
        source = (root / row['source_file']).resolve()
        if not source.is_relative_to((book / 'transcription').resolve()) or not source.is_file():
            errors.append(f'Invalid source file: {eid}')
            continue
        if source not in page_cache:
            text = source.read_text()
            headings = list(PAGE.finditer(text))
            pages = defaultdict(list)
            for i, match in enumerate(headings):
                number = int(match['gras'] or match['laek'])
                end = headings[i + 1].start() if i + 1 < len(headings) else len(text)
                pages[number].append(text[match.start():end])
            page_cache[source] = pages
        fragments = page_cache[source].get(page_number, [])
        context = row['source_context']
        excerpt = row['exact_excerpt']
        try:
            reject_editorial(excerpt, 'exact source excerpt')
        except ValueError as exc:
            errors.append(str(exc)+': '+eid)
        valid = bool(excerpt.strip() and context.strip() and excerpt in context)
        valid = valid and any(context in page for page in fragments)
        # The source page heading must also attest the claimed printed page.
        printed_ok = False
        for page in fragments:
            heading = page.splitlines()[0]
            printed_ok |= matches_printed_locator(row, heading)
        if not valid or not printed_ok:
            errors.append(f'Exact source/page evidence not found: {eid} ({sid})')
        else:
            backed.add(sid)
    for sid in sorted(set(labels) - backed):
        errors.append(f'Symptom has no valid direct source evidence: {sid}')
    errors.extend(validate_associations(root, associations, evidence, page_cache))
    errors.extend(validate_source_reviews(root, reviews, evidence, associations))
    try:
        load_remedies(root)
    except (ValueError, KeyError, TypeError) as exc:
        errors.append('Remedies: '+str(exc))
    for error in errors[:30]:
        print('ERROR:', error)
    if len(errors) > 30:
        print(f'... {len(errors) - 30} additional errors')
    print(f'{len(symptoms)} symptoms; {len(evidence)} evidence records; {len(associations)} reviewed associations; {len(reviews)} source reviews; {len(errors)} errors.')
    return int(bool(errors))


if __name__ == '__main__':
    raise SystemExit(main())
