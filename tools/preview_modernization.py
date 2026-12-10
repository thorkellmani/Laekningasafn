#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Preview spelling changes without editing sources or the published database.

Run python3 tools/build_transcriptions.py first, then:
    python3 tools/preview_modernization.py --output dist/modernization-preview.json

Writes JSON with changes and alignment, and a CSV with one row per source line.
The corpus preview treats ordinary prose as Icelandic, excludes explicit foreign
name lines and fully italicized scientific headings from Icelandic rules, and
preserves literal quotations. preview_line(language='is') is also available for
explicitly scoped Icelandic text.
"""
import argparse
from collections import Counter, defaultdict
import csv as csv_module
import csv
from difflib import SequenceMatcher
import hashlib
import json
from pathlib import Path
import re

from modern_spellings import load_modern_spellings
from transcription_annotations import NOTE, PAGE, load_annotations, matching_annotations

ROOT = Path(__file__).resolve().parents[1]
RULE_SET_VERSION = 'MS-0.2'
RULES = (
    ('MS-S', 'ſ', 's'),
    ('MS-CK', 'ck', 'kk'),
    ('MS-QV', 'qv', 'kv'),
    ('MS-O', 'ø', 'ö'),
)
def load_contextual_rules(root):
    path = Path(root)/'corpus/contextual-spelling.csv'
    with path.open(encoding='utf-8', newline='') as stream:
        rows = list(csv_module.DictReader(stream))
    result = {}
    for row in rows:
        source, modern = row['source_form'], row['modern_form']
        if row['review_status'] != 'approved' or source in result or not source or not modern:
            raise ValueError('Invalid or duplicate contextual spelling rule: '+source)
        result[source.replace('ſ', 's').lower()] = ('CTX-'+hashlib.sha1(source.encode()).hexdigest()[:8].upper(), modern)
    return result


WORD = re.compile(r'[^\W\d_]+(?:-[^\W\d_]+)*', re.UNICODE)
EDITORIAL = re.compile(
    r'^(?:Running head:|Title page\.|Verso of title leaf:|No page number printed'
    r'|Page ends here|Digital cover sheet|Binding|Inside front board|Flyleaf|Blank )')


def overlaps(start, end, spans):
    return any(start < stop and begin < end for begin, stop in spans)


def protected_spans(text):
    """Protect labels, code, destinations and editorial brackets in one line."""
    if (PAGE.fullmatch(text) or EDITORIAL.match(text) or text.startswith('# ')
            or re.match(r'^\s*\[[^\]]+\]:', text)):
        return [(0, len(text))]
    spans = [(m.start(), m.end()) for m in NOTE.finditer(text)]
    for pattern in [r'(`+).*?\1', r'<[^>]*>', r'(?:https?://|mailto:|www\.)\S+', r'\\.']:
        spans.extend((m.start(), m.end()) for m in re.finditer(pattern, text))
    for match in re.finditer(r'\[[^\]]*\]', text):
        # Visible link labels remain text; ordinary brackets and reference IDs
        # are protected, including [?], [framh.] and editorial descriptions.
        if text[match.end():match.end()+1] not in {'(', '['}:
            spans.append((match.start(), match.end()))
        if match.start() and text[match.start()-1] == '!':
            spans.append((match.start()-1, match.end()))
    for match in re.finditer(r'\]\(', text):
        start, depth, cursor = match.end()-1, 1, match.end()
        while cursor < len(text) and depth:
            if text[cursor] == '\\':
                cursor += 2
                continue
            depth += (text[cursor] == '(') - (text[cursor] == ')')
            cursor += 1
        spans.append((start, min(cursor, len(text))))
    return spans


FOREIGN_NAME_LABELS = {'dan', 'nor', 'þydsk', 'norm', 'sv', 'n', 'd'}


def source_language(text):
    """Classify source lines in these Icelandic books for spelling rules."""
    stripped = text.lstrip()
    label = re.match(r'([\wÞÐÆØÅþðæøåſ]+)\.', stripped, re.UNICODE)
    if label and label[1].replace('ſ', 's').casefold() in FOREIGN_NAME_LABELS:
        return 'other'
    if stripped.startswith('*') and not stripped.startswith('**') and stripped.endswith('*'):
        return 'other'  # Latin scientific headings are wholly italicized.
    return 'is'


def literal_quote_spans(text, state=None):
    """Protect literal quotations, including passages continued on the next line."""
    spans, cursor = [], 0
    if state:
        closers = state
        ends = [(text.find(mark), mark) for mark in closers if text.find(mark, 0) >= 0]
        if not ends:
            return ([(0, len(text))] if text else []), state
        end, mark = min(ends)
        spans.append((0, end+len(mark)))
        cursor = end+len(mark)
        state = None
    openers = {'„': ('"', '“'), '“': ('”',), '«': ('»',)}
    while cursor < len(text):
        starts = [(text.find(mark, cursor), mark) for mark in openers]
        starts = [(pos, mark) for pos, mark in starts if pos >= 0]
        if not starts:
            break
        start, opener = min(starts)
        closers = openers[opener]
        ends = [(text.find(mark, start+len(opener)), mark) for mark in closers]
        ends = [(pos, mark) for pos, mark in ends if pos >= 0]
        if not ends:
            spans.append((start, len(text)))
            state = closers
            break
        end, closer = min(ends)
        spans.append((start, end+len(closer)))
        cursor = end+len(closer)
    return spans, state


def case_form(source, modern):
    if source.isupper():
        return modern.upper()
    if source[:1].isupper() and source[1:].islower():
        return modern[:1].upper()+modern[1:]
    if source.islower():
        return modern
    return None


def original_positions(text):
    """Map annotation-free CSV character positions back into the raw line."""
    excluded = [(m.start(), m.end()) for m in NOTE.finditer(text)]
    return [i for i in range(len(text)) if not overlaps(i, i+1, excluded)]


def map_boundary(position, changes, right=False):
    delta = 0
    for change in changes:
        start, end = change['source_start'], change['source_end']
        if position <= start:
            return position+delta
        if position < end:
            # Preserve an exact inner position when the replacement retains it.
            opcodes = SequenceMatcher(None, change['source_form'],
                                      change['modern_form'], autojunk=False).get_opcodes()
            local = position-start
            for tag, a, b, c, d in opcodes:
                if tag == 'equal' and ((a < local <= b) if right else (a <= local < b)):
                    return start+delta+c+local-a
            for tag, a, b, c, d in opcodes:
                if a <= local <= b:
                    if local == a:
                        return start+delta+c
                    if local == b:
                        return start+delta+d
                    return start+delta+(d if right else c)
        delta += len(change['modern_form'])-(end-start)
    return position+delta


def preview_line(text, decisions=(), annotations=(), language='und', contextual=None,
                 extra_protected=()):
    """Render safe changes and separately return unapproved review proposals.

    Offsets address the raw source line, including Markdown and display notes.
    'und' means unclassified language. Any other language except 'is' excludes
    Icelandic spelling rules. Editorial annotation offsets retain their own
    original, annotation-free coordinate system alongside mapped raw positions.
    """
    protected = protected_spans(text)+list(extra_protected)
    positions = original_positions(text)
    readings = []
    for annotation in annotations:
        for reading in annotation['readings']:
            start = positions[reading['start']]
            end = positions[reading['end']-1]+1
            readings.append((annotation['id'], reading, start, end))
    unresolved = [(a, b) for _, r, a, b in readings if r['kind'] in {'unclear', 'illegible'}]
    changes, proposals, occupied = [], [], []

    def entry(start, end, modern, rule, status, decision_id=None):
        return dict(source_start=start, source_end=end, source_form=text[start:end],
                    modern_form=modern, rule_id=rule, decision_id=decision_id, status=status)

    for decision in decisions:
        a, b = decision['span_start'], decision['span_end']
        if not 0 <= a < b <= len(positions):
            raise ValueError('Invalid occurrence span: '+decision['id'])
        start, end = positions[a], positions[b-1]+1
        if (text[start:end] != decision['source_form'] or end-start != b-a
                or overlaps(start, end, protected) or overlaps(start, end, occupied)):
            raise ValueError('Occurrence conflicts with source or protected text: '+decision['id'])
        modern = decision['modern_form']
        equal = [(start+a, start+b) for tag, a, b, _, _ in SequenceMatcher(
            None, text[start:end], modern, autojunk=False).get_opcodes() if tag == 'equal']
        for a, b in unresolved:
            if any(not overlaps(i, i+1, equal) for i in range(max(start, a), min(end, b))):
                raise ValueError('Occurrence would replace an unresolved reading: '+decision['id'])
        changes.append(entry(start, end, modern, 'OCCURRENCE',
                             'preserved' if modern == text[start:end] else 'applied', decision['id']))
        occupied.append((start, end))

    for rid, source, modern in RULES:
        for match in re.finditer(re.escape(source), text, 0 if rid == 'MS-S' else re.I):
            start, end = match.span()
            if overlaps(start, end, protected+occupied):
                continue
            replacement = case_form(match[0], modern)
            if replacement is None:
                continue
            if overlaps(start, end, unresolved):
                status = 'needs_reading_review'
            elif rid != 'MS-S' and language == 'und':
                status = 'needs_language_review'
            elif rid != 'MS-S' and language != 'is':
                continue
            else:
                status = 'applied'
            item = entry(start, end, replacement, rid, status)
            (changes if status == 'applied' else proposals).append(item)

    if language in {'und', 'is'}:
        for match in WORD.finditer(text):
            start, end = match.span()
            key = match[0].replace('ſ', 's').lower()
            rules = contextual or {}
            if key not in rules or overlaps(start, end, protected+occupied+unresolved):
                continue
            rid, modern = rules[key]
            replacement = case_form(match[0].replace('ſ', 's'), modern)
            if replacement is not None:
                # An approved whole-word mapping supersedes character proposals
                # and long-s changes within that word.
                changes = [item for item in changes
                           if not overlaps(start, end,
                                           [(item['source_start'], item['source_end'])])]
                proposals = [item for item in proposals
                             if not overlaps(start, end,
                                             [(item['source_start'], item['source_end'])])]
                changes.append(entry(start, end, replacement, rid, 'applied'))

    changed_spans = [(item['source_start'], item['source_end']) for item in changes]
    proposals = [item for item in proposals
                 if not overlaps(item['source_start'], item['source_end'], changed_spans)]
    changes.sort(key=lambda row: row['source_start'])
    for previous, following in zip(changes, changes[1:]):
        if previous['source_end'] > following['source_start']:
            raise ValueError('Overlapping modernization changes')
    chunks, cursor, output_position = [], 0, 0
    for change in changes:
        start, end = change['source_start'], change['source_end']
        prefix = text[cursor:start]
        chunks.extend((prefix, change['modern_form']))
        output_position += len(prefix)
        change['output_start'] = output_position
        output_position += len(change['modern_form'])
        change['output_end'] = output_position
        cursor = end
    chunks.append(text[cursor:])
    preview = ''.join(chunks)
    mapped = []
    for rid, reading, start, end in readings:
        a = map_boundary(start, changes)
        b = map_boundary(end, changes, right=True)
        mapped.append(dict(id=rid, kind=reading['kind'],
                           source_start=reading['start'], source_end=reading['end'],
                           source_form=reading['text'], raw_source_start=start,
                           raw_source_end=end, output_start=a, output_end=b,
                           output_form=preview[a:b]))
    return dict(source_text=text, preview_text=preview, changes=changes,
                proposals=sorted(proposals, key=lambda r: (r['source_start'], r['rule_id'])),
                editorial_annotation_ids=[a['id'] for a in annotations], readings=mapped)


def build_preview(root, books=()):
    root = Path(root).resolve()
    annotations = load_annotations(root)
    decisions = load_modern_spellings(root)
    contextual = load_contextual_rules(root)
    by_line = defaultdict(list)
    for row in decisions:
        by_line[(row['book_id'], row['source_file'], row['pdf_page'], row['source_text'])].append(row)
    manifests = sorted((root/'corpus/books').glob('*/book.json'))
    available = {m.parent.name for m in manifests}
    if set(books)-available:
        raise ValueError('Unknown preview books: '+', '.join(sorted(set(books)-available)))
    report = dict(schema_version=1, rule_set_version=RULE_SET_VERSION,
                  contextual_mappings=len(contextual),
                  rules=[dict(id=rid, source_form=source, modern_form=modern)
                         for rid, source, modern in RULES],
                  mode='review-preview', lines=[], source_sha256={}, summary={})
    used, expected = set(), {r['id'] for r in decisions if not books or r['book_id'] in books}
    counts = Counter()
    for manifest in manifests:
        book = manifest.parent.name
        if books and book not in books:
            continue
        metadata = json.loads(manifest.read_text())
        page, fence = None, None
        for part in metadata['transcription']['parts']:
            path = manifest.parent/'transcription'/part
            relative = path.relative_to(root).as_posix()
            report['source_sha256'][relative] = hashlib.sha256(path.read_bytes()).hexdigest()
            quote_state = None
            for number, text in enumerate(path.read_text().splitlines(), 1):
                marker = re.match(r'^\s{0,3}(`{3,}|~{3,})', text)
                if fence:
                    if re.fullmatch(r'\s{0,3}'+re.escape(fence[0])+'{'+str(len(fence))+r',}\s*', text):
                        fence = None
                    continue
                if marker:
                    fence = marker[1]
                    continue
                match = PAGE.fullmatch(text)
                if match:
                    page = int(match['gras'] or match['laek'])
                    continue
                # Known digitizer cover sheets are metadata, not historical text.
                if (page is None or (book in {'grasnytjar', 'laekningabok'} and page == 1)
                        or not text.strip() or text.startswith(('    ', '\t'))):
                    continue
                clean = NOTE.sub('', text)
                local = by_line.get((book, relative, page, clean), [])
                linked = matching_annotations(annotations, book, page, text)
                quote_spans, quote_state = literal_quote_spans(text, quote_state)
                language = source_language(text)
                result = preview_line(text, local, linked, language=language,
                                      contextual=contextual, extra_protected=quote_spans)
                used.update(row['id'] for row in local)
                if result['changes'] or result['proposals'] or linked:
                    result.update(book_id=book, source_file=relative, pdf_page=page,
                                  source_line=number, language=language)
                    report['lines'].append(result)
                for item in result['changes']+result['proposals']:
                    counts[item['status']] += 1
                    counts[item['rule_id']] += 1
    if used != expected:
        raise ValueError('Occurrence decisions not consumed: '+', '.join(sorted(expected-used)))
    report['summary'] = dict(sorted(counts.items()))
    return report


def write_preview(report, output):
    output = Path(output)
    if output.suffix != '.json':
        raise ValueError('Preview output must end in .json')
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n')
    with output.with_suffix('.csv').open('w', encoding='utf-8', newline='') as stream:
        fields = ('book_id', 'pdf_page', 'source_file', 'source_line', 'source_text',
                  'preview_text', 'applied', 'proposals', 'editorial_annotation_ids')
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        for line in report['lines']:
            row = {key: line[key] for key in fields if key in line}
            row['applied'] = '; '.join(f"{r['rule_id']}@{r['source_start']}: {r['source_form']} → {r['modern_form']}"
                                      for r in line['changes'])
            row['proposals'] = '; '.join(f"{r['rule_id']}@{r['source_start']}: {r['source_form']} → {r['modern_form']} ({r['status']})"
                                        for r in line['proposals'])
            row['editorial_annotation_ids'] = '; '.join(line['editorial_annotation_ids'])
            writer.writerow(row)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--book', action='append', default=[])
    parser.add_argument('--output', type=Path, help='JSON report path; also writes adjacent CSV')
    args = parser.parse_args()
    report = build_preview(args.root, args.book)
    output = args.output or args.root/'dist/modernization-preview.json'
    # Never overwrite an input file, including through a symlink.
    for target in (output, output.with_suffix('.csv')):
        resolved = target.resolve()
        root = args.root.resolve()
        if (resolved.is_relative_to(root)
                and not any(resolved.is_relative_to(root/folder) for folder in ('dist', '.cache'))):
            parser.error('Preview output within the repository must use dist/ or .cache/')
    write_preview(report, output)
    print(json.dumps(report['summary'], ensure_ascii=False, sort_keys=True))
    print(f'Preview: {output}\nReview table: {output.with_suffix(".csv")}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
