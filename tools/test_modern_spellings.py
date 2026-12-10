#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Check source spans, uncertainty and separation of modern/search text."""
import csv
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch
from contextlib import closing

import build_database
import extract_grasnytjar
import extract_laekningabok
from modern_spellings import FIELDS, load_modern_spellings, search_text

ROOT = Path(__file__).resolve().parents[1]


class ModernSpellingTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        book = self.root/'corpus/books/example'
        (book/'transcription').mkdir(parents=True)
        (book/'reference').mkdir()
        (book/'book.json').write_text(json.dumps({
            'source': {'pdf_pages': 2},
            'transcription': {'parts': ['text.md'], 'assembled': 'complete.md'},
        }))
        # Fictional text; this tests citation behavior, not historical readings.
        self.context = 'Þá ſár vid ſár.'
        self.source = book/'transcription/text.md'
        self.assembled = book/'transcription/complete.md'
        self.write_source(self.context)
        (book/'reference/review-records.md').write_text('### X-S001 — spellings\n\n### X-R001 — unclear\n')
        self.rows = [{
            'id': 'f191df56-bcee-44d7-97da-e8a211ac9747', 'book_id': 'example',
            'source_file': 'corpus/books/example/transcription/text.md', 'pdf_page': 1,
            'source_text': self.context, 'span_start': 7, 'span_end': 10,
            'source_form': 'vid', 'modern_form': 'við', 'review_date': '2026-12-06',
            'reviewer': 'Test fixture', 'review_file': 'corpus/books/example/reference/review-records.md',
            'review_anchor': 'x-s001--spellings',
        }]

    def write_source(self, line):
        text = '## PDF page 1\n\n'+line+'\n\n## PDF page 2\n\nOther text.\n'
        self.source.write_text(text)
        self.assembled.write_text(text)

    def save(self):
        with (self.root/'corpus/modern-spelling.csv').open('w', newline='') as stream:
            writer = csv.DictWriter(stream, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(self.rows)

    def rejected(self, message):
        self.save()
        with self.assertRaisesRegex(ValueError, message):
            load_modern_spellings(self.root)

    def test_modern_form_does_not_replace_historical_source(self):
        self.save()
        before = self.source.read_bytes()
        row = load_modern_spellings(self.root)[0]
        self.assertEqual(row['source_text'][row['span_start']:row['span_end']], 'vid')
        self.assertEqual(row['modern_form'], 'við')
        self.assertEqual(self.source.read_bytes(), before)
        self.assertEqual(search_text(self.context), 'Þá sár vid sár.')

    def test_source_identifiers_survive_long_s_restoration(self):
        for extractor in [extract_grasnytjar, extract_laekningabok]:
            self.assertEqual(extractor.source_id('cross_reference:Gras:1'),
                             extractor.source_id('cross_reference:Graſ:1'))

    def test_name_markers_accept_long_s_without_changing_the_name(self):
        self.assertEqual(extract_grasnytjar.parse_names_line('Þydſk. Waſſer-Kreſſe.'),
                         [('de', 'Waſſer-Kreſſe')])

    def test_register_structure_accepts_long_s_and_preserves_literal_text(self):
        self.source.write_text('## Unnumbered — PDF 6\n\n## Regiſtur\n\n- Graſ, ſjá Önnur urt.\n')
        with patch.object(extract_laekningabok, 'TRANSCRIPTION', self.source):
            units, lines = extract_laekningabok.parse()
        self.assertEqual([b['text'] for u in units for b in u['blocks']], lines)
        plant = extract_laekningabok.register_plants(units)[0]
        self.assertEqual(plant['name'], 'Graſ')
        self.assertEqual(plant['see_target'], 'Önnur urt')
        self.assertEqual(plant['id'], extract_laekningabok.source_id('register_plant:Gras'))

    def test_wrong_span_is_rejected(self):
        self.rows[0]['span_start'] = 6
        self.rejected('Invalid modern-spelling span')

    def test_unchanged_long_s_can_protect_an_occurrence(self):
        self.rows[0].update(span_start=3, span_end=6, source_form='ſár', modern_form='ſár')
        self.save()
        row = load_modern_spellings(self.root)[0]
        self.assertEqual(row['source_form'], row['modern_form'])

    def test_wrong_page_is_rejected(self):
        self.rows[0]['pdf_page'] = 2
        self.rejected('source/page backing')

    def test_same_text_in_another_part_does_not_prove_the_cited_page(self):
        book = self.root/'corpus/books/example'
        metadata = json.loads((book/'book.json').read_text())
        metadata['transcription']['parts'].append('later.md')
        (book/'book.json').write_text(json.dumps(metadata))
        self.source.write_text('## PDF page 1\n\n'+self.context+'\n')
        later = book/'transcription/later.md'
        later.write_text('\n## PDF page 2\n\n'+self.context+'\n')
        self.assembled.write_text(self.source.read_text()+later.read_text())
        self.rows[0]['source_file'] = 'corpus/books/example/transcription/later.md'
        self.rejected('source/page backing')

    def test_stale_context_is_rejected(self):
        self.write_source(self.context+' Changed.')
        self.rejected('source/page backing')

    def test_ambiguous_repeated_context_is_rejected(self):
        self.write_source(self.context+'\n\n'+self.context)
        self.rejected('source/page backing')

    def test_generated_source_is_rejected(self):
        self.rows[0]['source_file'] = 'corpus/books/example/transcription/complete.md'
        self.rejected('editable part')

    def test_overlapping_spans_are_rejected(self):
        self.rows.append(dict(self.rows[0], id='06b68a0f-cc40-4498-90bf-c7899796f520'))
        self.rejected('Overlapping')

    def test_missing_review_is_rejected(self):
        self.rows[0]['review_anchor'] = 'missing'
        self.rejected('review anchor')

    def test_supplied_reading_stays_qualified_in_modern_record(self):
        label = '[editorial: “ſár” supplied; X-R001]'
        self.write_source(self.context+' '+label)
        registry = [{
            'id': 'X-R001', 'source_file': self.rows[0]['source_file'], 'pdf_page': 1,
            'source_text': self.context, 'display_note': label,
            'readings': [{'start': 3, 'end': 6, 'text': 'ſár', 'kind': 'supplied'}],
            'review_file': self.rows[0]['review_file'], 'review_anchor': 'x-r001--unclear',
        }]
        (self.root/'corpus/books/example/reference/transcription-annotations.json').write_text(json.dumps(registry))
        self.rows[0].update(span_start=3, span_end=6, source_form='ſár', modern_form='sár')
        self.save()
        row = load_modern_spellings(self.root)[0]
        self.assertEqual(json.loads(row['editorial_annotation_ids']), ['X-R001'])
        self.assertIn(label, self.source.read_text())

    def test_database_keeps_source_modern_and_search_forms_separate(self):
        expected = build_database.expected_rows(ROOT)
        with closing(sqlite3.connect(':memory:')) as database:
            database.executescript(build_database.SCHEMA+build_database.MODERN_SPELLING_SCHEMA)
            for table in ['books', 'text_parts', 'pages', 'modern_spellings']:
                columns = build_database.COLUMNS[table]
                database.executemany('INSERT INTO '+table+' VALUES ('+
                                     ','.join('?' for _ in columns)+')', expected[table])
            literal = database.execute("SELECT content FROM pages WHERE book_id='grasnytjar' AND pdf_page=8").fetchone()[0]
            folded = database.execute("SELECT search_text FROM page_search_text WHERE book_id='grasnytjar' AND pdf_page=8").fetchone()[0]
            self.assertIn('Leſarans', literal)
            self.assertIn('Lesarans', folded)
            self.assertIn('vid', folded)
            self.assertEqual(folded, search_text(literal))
            self.assertEqual(database.execute('SELECT count(*) FROM modern_spellings').fetchone()[0],
                             len(expected['modern_spellings']))
            self.assertEqual(database.execute('PRAGMA foreign_key_check').fetchall(), [])


if __name__ == '__main__':
    unittest.main()
