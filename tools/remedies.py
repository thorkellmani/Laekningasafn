#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Validate curated remedies against existing source units."""
import json
import re
import uuid
from pathlib import Path
from source_pages import printed_label
from transcription_annotations import PAGE, reject_editorial

QUOTE_FIELDS = ('name_quotes', 'target_quotes', 'preparation_quotes',
                'administration_quotes', 'frequency_duration_quotes',
                'alternative_quotes', 'qualification_quotes', 'claim_quotes',
                'attribution_quotes')
FIELDS = {'id', 'book', 'source_unit_id', 'source_file', 'pdf_page',
          'printed_page_label', 'source_excerpt', 'discourse', 'materials',
          'editorial_notes', 'review_date', 'reviewer', 'review_status',
          'review_file', 'review_anchor', *QUOTE_FIELDS}


def load_remedies(root):
    root = Path(root).resolve()
    path = root/'catalogue/remedies.json'
    if not path.exists():
        raise ValueError('Missing remedy catalogue: catalogue/remedies.json')
    rows = json.loads(path.read_text())
    if not isinstance(rows, list):
        raise ValueError('Remedies must be a list')
    units, books = {}, {}
    for manifest in (root/'corpus/books').glob('*/book.json'):
        book = manifest.parent.name
        books[book] = json.loads(manifest.read_text())
        for filename in ['plant_entries.json', 'sections.json']:
            index = manifest.parent/'indexes'/filename
            if index.exists():
                units.update({(book, u['id']): u for u in json.loads(index.read_text())})
    seen = set()
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError('Each remedy must be an object')
        rid = row.get('id', '(missing)')
        if set(row) != FIELDS or not isinstance(rid, str) or rid in seen:
            raise ValueError('Duplicate remedy ID or invalid fields: '+rid)
        uuid.UUID(rid)
        seen.add(rid)
        book = row['book']
        unit = units.get((book, row['source_unit_id']))
        if book not in books or unit is None:
            raise ValueError('Remedy has an unknown book/source unit: '+rid)
        folder = root/'corpus/books'/book
        part = (root/row['source_file']).resolve()
        parts = [(folder/'transcription'/p).resolve()
                 for p in books[book]['transcription']['parts']]
        allowed = set(parts)
        if part not in allowed:
            raise ValueError('Remedy source is not an editable book part: '+rid)
        page = row['pdf_page']
        if type(page) is not int or not 1 <= page <= books[book]['source']['pdf_pages']:
            raise ValueError('Invalid remedy PDF page: '+rid)
        text = part.read_text()
        # A page milestone may occur in the preceding part (recipe list PDF254).
        # Use the assembly's page span intersected with the cited editable part.
        texts = [p.read_text() for p in parts]
        combined = ''.join(texts)
        start = sum(len(t) for t in texts[:parts.index(part)])
        milestones = list(PAGE.finditer(combined))
        heading, fragment = '', ''
        for index, milestone in enumerate(milestones):
            if int(milestone['gras'] or milestone['laek']) != page:
                continue
            heading = milestone[0]
            end = milestones[index+1].start() if index+1 < len(milestones) else len(combined)
            fragment = combined[max(start, milestone.end()):min(start+len(text), end)]
            break
        if row['printed_page_label'] != printed_label(heading):
            raise ValueError('Remedy page label disagrees with source: '+rid)
        excerpt = row['source_excerpt']
        blocks = '\n\n'.join(b['text'] for b in unit['section_content']['blocks']
                              if b['pdf_page'] == page and b['type'] != 'editorial')
        if not isinstance(excerpt, str) or not excerpt.strip() or excerpt not in fragment or excerpt not in blocks:
            raise ValueError('Remedy excerpt lacks page/unit backing: '+rid)
        reject_editorial(excerpt, 'remedy source excerpt')

        def quoted(value):
            if not isinstance(value, str) or not value.strip() or value not in excerpt:
                raise ValueError('Remedy field lacks exact source backing: '+rid)
            reject_editorial(value, 'remedy field quote')

        for field in QUOTE_FIELDS:
            if not isinstance(row[field], list):
                raise ValueError('Remedy quote field must be a list: '+rid)
            for quote in row[field]:
                quoted(quote)
        if not isinstance(row['materials'], list):
            raise ValueError('Remedy materials must be a list: '+rid)
        for material in row['materials']:
            if not isinstance(material, dict) or set(material) != {'quote', 'quantity_quote'}:
                raise ValueError('Invalid remedy material fields: '+rid)
            quoted(material['quote'])
            if material['quantity_quote'] is not None:
                quoted(material['quantity_quote'])
        if row['discourse'] not in {'instruction', 'remedy_claim', 'attributed_recommendation'}:
            raise ValueError('Unsupported remedy discourse classification: '+rid)
        if (row['review_status'] not in {'reviewed—open', 'reviewed—no open findings in scope'}
                or not re.fullmatch(r'\d{4}-\d{2}-\d{2}', row['review_date'])
                or not row['reviewer'].strip()
                or not isinstance(row['editorial_notes'], list)
                or not row['editorial_notes']
                or any(not isinstance(n, str) or not n.strip() for n in row['editorial_notes'])):
            raise ValueError('Incomplete remedy review metadata: '+rid)
        review = (root/row['review_file']).resolve()
        if not review.is_relative_to((folder/'reference').resolve()) or not review.is_file():
            raise ValueError('Invalid remedy review file: '+rid)
        anchors = [re.sub(r'[^\w\- ]', '', h.lower()).replace(' ', '-')
                   for h in re.findall(r'^#+ (.+)$', review.read_text(), re.M)]
        if row['review_anchor'] not in anchors:
            raise ValueError('Missing remedy review anchor: '+rid)
    return rows
