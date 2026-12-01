#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Require direct, page-level source evidence for every catalogue symptom."""
import argparse
import csv
import json
import re
from collections import defaultdict
from pathlib import Path

PAGE = re.compile(r'^## (?:PDF page (?P<gras>\d+).*|(?:Printed page .+|Unnumbered) — PDF (?P<laek>\d+))$', re.MULTILINE)


def read_csv(path):
    with path.open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--catalogue', type=Path, help='override the catalogue directory for validation')
    args = parser.parse_args()
    root = args.root.resolve()
    folder = args.catalogue or root / 'catalogue'
    symptoms = read_csv(folder / 'symptoms.csv')
    evidence = read_csv(folder / 'symptom_evidence.csv')
    errors = []
    labels = {}
    for row in symptoms:
        sid = row['symptom_id']
        if sid in labels or not sid.strip() or not row['label'].strip():
            errors.append(f'Duplicate or empty symptom definition: {sid}')
        labels[sid] = row['label']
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
        if row['evidence_basis'] not in {'description', 'named_complaint'}:
            errors.append(f'Unsupported evidence basis: {eid}')
        book = root / 'books' / row['book']
        if not (book / 'book.json').is_file():
            errors.append(f'Unknown source book: {eid}')
            continue
        metadata = json.loads((book / 'book.json').read_text())
        if not row['printed_page'].isdigit() or not row['pdf_page'].isdigit():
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
        valid = bool(excerpt.strip() and context.strip() and excerpt in context)
        valid = valid and any(context in page for page in fragments)
        # The source page heading must also attest the claimed printed page.
        printed_ok = False
        for page in fragments:
            heading = page.splitlines()[0]
            if row['book'] == 'grasnytjar':
                printed_ok |= bool(re.search(r'printed page \[?' + re.escape(row['printed_page']) + r'\]?(?:\D|$)', heading))
            else:
                printed_ok |= bool(re.search(r'Printed page \[?' + re.escape(row['printed_page']) + r'\]?(?:\D|$)', heading))
        if not valid or not printed_ok:
            errors.append(f'Exact source/page evidence not found: {eid} ({sid})')
        else:
            backed.add(sid)
    for sid in sorted(set(labels) - backed):
        errors.append(f'Symptom has no valid direct source evidence: {sid}')
    for error in errors[:30]:
        print('ERROR:', error)
    if len(errors) > 30:
        print(f'... {len(errors) - 30} additional errors')
    print(f'{len(symptoms)} symptoms; {len(evidence)} evidence records; {len(errors)} errors.')
    return int(bool(errors))


if __name__ == '__main__':
    raise SystemExit(main())
