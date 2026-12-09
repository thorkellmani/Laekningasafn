#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Validate localized editorial readings and attach them to source exports."""
import json
import re
from pathlib import Path

PAGE = re.compile(r'^## (?:PDF page (?P<gras>\d+)[^\n]*|(?:Printed page .+|Unnumbered) — PDF (?P<laek>\d+))$', re.M)
NOTE = re.compile(r' \[editorial: [^\]\n]+\]')


def transcribed_text(text):
    """Remove explicit editorial labels only; retain historical spelling/markup."""
    result = NOTE.sub('', text)
    if '[editorial:' in result:
        raise ValueError('Malformed editorial label')
    return result


def reject_editorial(text, field):
    if '[editorial:' in text:
        raise ValueError('Editorial label in '+field)


def page_texts(text):
    matches = list(PAGE.finditer(text))
    return {int(m['gras'] or m['laek']): text[m.end():matches[i+1].start() if i+1 < len(matches) else len(text)]
            for i, m in enumerate(matches)}


def load_annotations(root):
    """Load per-book registries, failing on stale, missing or unregistered labels."""
    root = Path(root).resolve()
    result, identifiers = [], set()
    for manifest in sorted((root/'corpus/books').glob('*/book.json')):
        metadata = json.loads(manifest.read_text())
        folder, book = manifest.parent, manifest.parent.name
        parts = {(folder/'transcription'/part).resolve() for part in metadata['transcription']['parts']}
        sources = {part: part.read_text() for part in parts}
        assembled = page_texts((folder/'transcription'/metadata['transcription']['assembled']).read_text())
        registry = folder/'reference/transcription-annotations.json'
        rows = json.loads(registry.read_text()) if registry.exists() else []
        if not isinstance(rows, list):
            raise ValueError('Editorial registry must be a list: '+book)
        registered = set()
        for entry in rows:
            row = dict(entry)
            rid = row['id']
            if not re.fullmatch(r'[A-Z]+-R\d+', rid) or rid in identifiers:
                raise ValueError('Duplicate or invalid editorial ID: '+rid)
            identifiers.add(rid)
            source = (root/row['source_file']).resolve()
            if source not in parts:
                raise ValueError('Editorial source is not an editable book part: '+rid)
            page = row['pdf_page']
            if type(page) is not int or not 1 <= page <= metadata['source']['pdf_pages']:
                raise ValueError('Invalid editorial page: '+rid)
            note = row['display_note']
            if not NOTE.fullmatch(' '+note) or not note.endswith('; '+rid+']'):
                raise ValueError('Invalid editorial display label: '+rid)
            lines = page_texts(sources[source]).get(page, '').splitlines()
            candidates = [line for line in lines if note in line and transcribed_text(line) == row['source_text']]
            if len(candidates) != 1:
                raise ValueError('Editorial source/page/label mismatch: '+rid)
            row['source_context'] = candidates[0]
            if row['source_context'] not in assembled.get(page, '').splitlines():
                raise ValueError('Editorial reading-copy/page mismatch: '+rid)
            if sources[source].count(note) != 1:
                raise ValueError('Editorial label is not unique: '+rid)
            reject_editorial(row['source_text'], 'annotation source_text')
            spans = row['readings']
            if not isinstance(spans, list) or not spans:
                raise ValueError('Missing editorial reading spans: '+rid)
            clauses = note[len('[editorial: '):-len('; '+rid+']')].split('; ')
            displayed = [re.fullmatch(r'(?:initial |following )?“([^”]+)”(?: after “[^”]+”)? (unclear|supplied|illegible)', clause)
                         for clause in clauses]
            if (not all(displayed) or [(m[1], m[2]) for m in displayed]
                    != [(span['text'], span['kind']) for span in spans]):
                raise ValueError('Editorial display/reading disagreement: '+rid)
            occupied = set()
            for span in spans:
                start, end = span['start'], span['end']
                if (type(start) is not int or type(end) is not int
                        or not 0 <= start < end <= len(row['source_text'])
                        or row['source_text'][start:end] != span['text']
                        or span['kind'] not in {'unclear', 'supplied', 'illegible'}):
                    raise ValueError('Invalid editorial reading span: '+rid)
                positions = set(range(start, end))
                if occupied & positions:
                    raise ValueError('Overlapping editorial reading spans: '+rid)
                occupied |= positions
            review = (root/row['review_file']).resolve()
            if not review.is_relative_to((folder/'reference').resolve()) or not review.is_file():
                raise ValueError('Invalid editorial review file: '+rid)
            slugs = [re.sub(r'[^\w\- ]', '', title.lower()).replace(' ', '-')
                     for title in re.findall(r'^#+ (.+)$', review.read_text(), re.M)]
            if row['review_anchor'] not in slugs:
                raise ValueError('Missing editorial review anchor: '+rid)
            row['book_id'] = book
            result.append(row)
            registered.add((source, note))
        observed = {(source, match[0][1:]) for source, text in sources.items() for match in NOTE.finditer(text)}
        for text in sources.values():
            transcribed_text(text)  # Also reject malformed labels not matched by NOTE.
        if observed != registered:
            raise ValueError('Unregistered editorial labels: '+book)
    return result


def matching_annotations(rows, book, page, context):
    return [row for row in rows if row['book_id'] == book and row['pdf_page'] == page
            and row['source_context'] == context]


def annotate_blocks(records, annotations):
    for table, book in [('plants', 'grasnytjar'), ('laekningabok_sections', 'laekningabok')]:
        for unit in records[table]:
            annotate_block_list(unit['section_content']['blocks'], annotations, book)


def annotate_block_list(blocks, annotations, book):
    for block in blocks:
        matches = matching_annotations(annotations, book, block['pdf_page'], block['text'])
        if matches:
            block['transcribed_text'] = transcribed_text(block['text'])
            block['editorial_annotation_ids'] = [row['id'] for row in matches]
