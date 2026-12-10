#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Validate occurrence-specific modern spellings without rewriting source text."""
import argparse
import csv
from datetime import date
import json
from pathlib import Path
import re
import uuid

from transcription_annotations import PAGE, load_annotations, matching_annotations, page_texts, transcribed_text

FIELDS = ('id', 'book_id', 'source_file', 'pdf_page', 'source_text',
          'span_start', 'span_end', 'source_form', 'modern_form',
          'review_date', 'reviewer', 'review_file', 'review_anchor')


def search_text(text):
    """Fold long s only; historical spelling and editorial labels stay intact."""
    return text.replace('ſ', 's')


def load_modern_spellings(root):
    root = Path(root).resolve()
    table = root/'corpus/modern-spelling.csv'
    if not table.is_file():
        raise ValueError('Missing modern-spelling table: corpus/modern-spelling.csv')
    with table.open(encoding='utf-8', newline='') as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != list(FIELDS):
            raise ValueError('Invalid modern-spelling columns')
        rows = list(reader)
    annotations = load_annotations(root)
    manifests = {}
    for path in sorted((root/'corpus/books').glob('*/book.json')):
        metadata = json.loads(path.read_text())
        parts = [(path.parent/'transcription'/part).resolve()
                 for part in metadata['transcription']['parts']]
        texts = [part.read_text() for part in parts]
        combined = ''.join(texts)
        milestones = list(PAGE.finditer(combined))
        fragments, offset = {}, 0
        for part, text in zip(parts, texts):
            end = offset+len(text)
            for i, milestone in enumerate(milestones):
                page_end = milestones[i+1].start() if i+1 < len(milestones) else len(combined)
                fragment = combined[max(offset, milestone.end()):min(end, page_end)]
                if max(offset, milestone.end()) < min(end, page_end):
                    fragments[part, int(milestone['gras'] or milestone['laek'])] = fragment.splitlines()
            offset = end
        assembled = path.parent/'transcription'/metadata['transcription']['assembled']
        manifests[path.parent.name] = (path.parent, parts, page_texts(assembled.read_text()), fragments)
    identifiers, spans = set(), {}
    for row in rows:
        rid = row['id']
        uuid.UUID(rid)
        if rid in identifiers:
            raise ValueError('Duplicate modern-spelling ID: '+rid)
        identifiers.add(rid)
        if row['book_id'] not in manifests:
            raise ValueError('Unknown modern-spelling book: '+rid)
        folder, parts, pages, fragments = manifests[row['book_id']]
        source = (root/row['source_file']).resolve()
        if source not in parts:
            raise ValueError('Modern spelling must cite an editable part: '+rid)
        page = int(row['pdf_page'])
        row['pdf_page'] = page
        context = row['source_text']
        matches = [line for line in pages.get(page, '').splitlines()
                   if transcribed_text(line) == context]
        if (not context.strip() or len(matches) != 1
                or matches[0] not in fragments.get((source, page), [])):
            raise ValueError('Modern spelling lacks unique source/page backing: '+rid)
        start, end = int(row['span_start']), int(row['span_end'])
        if (not 0 <= start < end <= len(context)
                or context[start:end] != row['source_form']
                or not row['source_form'].strip()):
            raise ValueError('Invalid modern-spelling span: '+rid)
        if (not row['modern_form'].strip() or '[editorial:' in row['modern_form']
                or ('ſ' in row['modern_form'] and row['modern_form'] != row['source_form'])):
            raise ValueError('Invalid modern form: '+rid)
        row.update(span_start=start, span_end=end)
        key = (row['book_id'], row['source_file'], page, context)
        previous = spans.setdefault(key, [])
        if any(start < stop and begin < end for begin, stop in previous):
            raise ValueError('Overlapping modern-spelling spans: '+rid)
        previous.append((start, end))
        date.fromisoformat(row['review_date'])
        if not row['reviewer'].strip():
            raise ValueError('Missing modern-spelling reviewer: '+rid)
        review = (root/row['review_file']).resolve()
        if not review.is_relative_to((folder/'reference').resolve()) or not review.is_file():
            raise ValueError('Invalid modern-spelling review file: '+rid)
        anchors = [re.sub(r'[^\w\- ]', '', h.lower()).replace(' ', '-')
                   for h in re.findall(r'^#+ (.+)$', review.read_text(), re.M)]
        if row['review_anchor'] not in anchors:
            raise ValueError('Missing modern-spelling review anchor: '+rid)
        linked = matching_annotations(annotations, row['book_id'], page, matches[0])
        row['editorial_annotation_ids'] = json.dumps([a['id'] for a in linked])
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    rows = load_modern_spellings(args.root)
    print(f'{len(rows)} source-linked modern spellings; OK.')


if __name__ == '__main__':
    main()
