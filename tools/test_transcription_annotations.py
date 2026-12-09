#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Check uncertainty spans, provenance, and preservation in source exports."""
import copy
import json
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import build_database
import build_indexes
from transcription_annotations import load_annotations, reject_editorial

ROOT = Path(__file__).resolve().parents[1]


class AnnotationValidationTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        self.book = self.root/'corpus/books/grasnytjar'
        (self.book/'reference').mkdir(parents=True)
        (self.book/'transcription').mkdir()
        self.registry = self.book/'reference/transcription-annotations.json'
        self.rows = json.loads((ROOT/'corpus/books/grasnytjar/reference/transcription-annotations.json').read_text())
        self.source = self.root/self.rows[0]['source_file']
        original = (ROOT/self.rows[0]['source_file']).read_text()
        line = next(line for line in original.splitlines() if self.rows[0]['display_note'] in line)
        self.source.write_text('## PDF page 273\n\n'+line+'\n')
        self.assembled = self.book/'transcription/complete.md'
        self.assembled.write_text(self.source.read_text())
        (self.book/'book.json').write_text(json.dumps({
            'source': {'pdf_pages': 305},
            'transcription': {'parts': ['indexes.md'], 'assembled': 'complete.md'},
        }))
        (self.root/self.rows[0]['review_file']).write_text('### G-R001 — Latin register r\n')
        self.save()

    def save(self):
        self.registry.write_text(json.dumps(self.rows, ensure_ascii=False))

    def rejected(self, message):
        self.save()
        with self.assertRaisesRegex(ValueError, message):
            load_annotations(self.root)

    def test_localized_reading(self):
        row, = load_annotations(self.root)
        span, = row['readings']
        self.assertEqual(row['source_text'][span['start']:span['end']], 'r')
        self.assertEqual(span['kind'], 'unclear')
        self.assertIn(row['display_note'], row['source_context'])

    def test_removed_label_is_rejected(self):
        self.source.write_text(self.source.read_text().replace(' '+self.rows[0]['display_note'], ''))
        self.rejected('source/page/label mismatch')

    def test_stale_reading_copy_is_rejected(self):
        self.assembled.write_text('## PDF page 273\nUnqualified reading\n')
        self.rejected('reading-copy/page mismatch')

    def test_unregistered_label_is_rejected(self):
        self.rows = []
        self.rejected('Unregistered editorial labels')

    def test_wrong_page_is_rejected(self):
        self.rows[0]['pdf_page'] = 272
        self.rejected('source/page/label mismatch')

    def test_wrong_span_is_rejected(self):
        self.rows[0]['readings'][0]['start'] += 1
        self.rejected('Invalid editorial reading span')

    def test_overlapping_spans_are_rejected(self):
        self.rows[0]['readings'].append(copy.deepcopy(self.rows[0]['readings'][0]))
        self.rows[0]['display_note'] = '[editorial: “r” after “f” unclear; “r” after “f” unclear; G-R001]'
        old = json.loads((ROOT/'corpus/books/grasnytjar/reference/transcription-annotations.json').read_text())[0]['display_note']
        self.source.write_text(self.source.read_text().replace(old, self.rows[0]['display_note']))
        self.assembled.write_text(self.source.read_text())
        self.rejected('Overlapping editorial reading spans')

    def test_display_cannot_disagree_with_reading_status(self):
        self.rows[0]['readings'][0]['kind'] = 'supplied'
        self.rejected('Editorial display/reading disagreement')

    def test_missing_review_is_rejected(self):
        self.rows[0]['review_anchor'] = 'nonexistent'
        self.rejected('Missing editorial review anchor')

    def test_display_note_is_not_a_printed_name(self):
        with self.assertRaisesRegex(ValueError, 'Editorial label in plant name'):
            reject_editorial('fruticulosus '+self.rows[0]['display_note'], 'plant name')


class ExportAnnotationTests(unittest.TestCase):
    def test_structural_sql_keeps_annotation_links(self):
        with sqlite3.connect(':memory:') as database:
            database.executescript((ROOT/'tools/source_schema.sql').read_text())
            for book in ['grasnytjar', 'laekningabok']:
                result = subprocess.run([sys.executable, str(ROOT/'tools'/f'extract_{book}.py')],
                                        check=True, capture_output=True, text=True)
                database.executescript(result.stdout)
            ids, = database.execute("SELECT editorial_annotation_ids FROM plant_names WHERE name='Lichen fruticuloſus perforatus'").fetchone()
            self.assertEqual(json.loads(ids), ['G-R001'])
            blocks = [b for row in database.execute('SELECT section_content FROM laekningabok_sections')
                      for b in json.loads(row[0])['blocks'] if b.get('editorial_annotation_ids')]
            registered = json.loads((ROOT/'corpus/books/laekningabok/reference/transcription-annotations.json').read_text())
            self.assertEqual({rid for b in blocks for rid in b['editorial_annotation_ids']},
                             {r['id'] for r in registered})

    def test_annotations_survive_indexes_and_database_rows(self):
        annotations = load_annotations(ROOT)
        registered = [r for path in (ROOT/'corpus/books').glob('*/reference/transcription-annotations.json')
                      for r in json.loads(path.read_text())]
        self.assertEqual({r['id'] for r in annotations}, {r['id'] for r in registered})
        self.assertEqual(sum(len(r['readings']) for r in annotations),
                         sum(len(r['readings']) for r in registered))
        records = build_indexes.source_records(ROOT)
        name = next(r for r in records['plant_names'] if r['name'] == 'Lichen fruticuloſus perforatus')
        self.assertEqual(json.loads(name['editorial_annotation_ids']), ['G-R001'])
        self.assertNotIn('[editorial:', name['name'])
        self.assertNotIn('[editorial:', name['source_text'])
        blocks = [b for u in records['laekningabok_sections'] for b in u['section_content']['blocks']
                  if b.get('editorial_annotation_ids')]
        self.assertEqual({rid for b in blocks for rid in b['editorial_annotation_ids']},
                         {r['id'] for r in annotations if r['book_id'] == 'laekningabok'})
        for block in blocks:
            self.assertNotIn('[editorial:', block['transcribed_text'])
            self.assertIn('[editorial:', block['text'])
        expected = build_database.expected_rows(ROOT)
        self.assertEqual(len(expected['editorial_annotations']), len(registered))
        pages = {(r[0], r[1]): json.loads(r[-1]) for r in expected['pages']}
        self.assertEqual(pages['grasnytjar', 273], ['G-R001'])
        self.assertEqual(pages['laekningabok', 241], ['L-R001', 'L-R002'])
        for record in annotations:
            self.assertIn(record['id'], pages[record['book_id'], record['pdf_page']])
        self.assertEqual(pages['laekningabok', 240], [])


if __name__ == '__main__':
    unittest.main()
