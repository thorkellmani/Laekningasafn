#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Check remedy citation boundaries, literal quantities and export retention."""
import json
import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path
import build_database
from remedies import load_remedies

ROOT = Path(__file__).resolve().parents[1]


class RemedyTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        (self.root/'corpus').symlink_to(ROOT/'corpus', target_is_directory=True)
        (self.root/'catalogue').mkdir()
        self.rows = json.loads((ROOT/'catalogue/remedies.json').read_text())

    def save(self):
        (self.root/'catalogue/remedies.json').write_text(json.dumps(self.rows, ensure_ascii=False))

    def rejected(self, message):
        self.save()
        with self.assertRaisesRegex(ValueError, message):
            load_remedies(self.root)

    def test_missing_catalogue_is_rejected(self):
        with self.assertRaisesRegex(ValueError, 'Missing remedy catalogue'):
            load_remedies(self.root)

    def test_empty_catalogue_is_explicit(self):
        self.rows = []
        self.save()
        self.assertEqual(load_remedies(self.root), [])

    def test_remedies_including_page_marker_in_preceding_part(self):
        self.save()
        rows = load_remedies(self.root)
        self.assertEqual(len(rows), 6)
        recipe = next(r for r in rows if r['pdf_page'] == 254)
        self.assertNotIn('PDF 254', (ROOT/recipe['source_file']).read_text())
        self.assertEqual(recipe['materials'][2]['quantity_quote'], 'ʒß')

    def test_valid_excerpt_cannot_be_assigned_to_another_unit(self):
        self.rows[1]['source_unit_id'] = self.rows[2]['source_unit_id']
        self.rejected('page/unit backing')

    def test_valid_excerpt_cannot_move_to_another_page(self):
        self.rows[1].update(pdf_page=255, printed_page_label='242')
        self.rejected('page/unit backing')

    def test_invented_or_converted_quantity_is_rejected(self):
        self.rows[1]['materials'][2]['quantity_quote'] = 'half a dram'
        self.rejected('exact source backing')

    def test_numeric_quantity_is_not_literal_evidence(self):
        self.rows[1]['materials'][2]['quantity_quote'] = 0.5
        self.rejected('exact source backing')

    def test_invented_claim_is_rejected(self):
        self.rows[0]['claim_quotes'] = ['Proven effective treatment']
        self.rejected('exact source backing')

    def test_unregistered_review_link_is_rejected(self):
        self.rows[0]['review_anchor'] = 'missing-review'
        self.rejected('review anchor')

    def test_database_retains_quotes_qualifications_and_open_status(self):
        expected = build_database.expected_rows(ROOT)
        with closing(sqlite3.connect(':memory:')) as database:
            database.executescript(build_database.SCHEMA+build_database.REMEDY_SCHEMA)
            for table in ['books', 'text_parts', 'pages', 'remedies']:
                columns = build_database.COLUMNS[table]
                database.executemany('INSERT INTO '+table+' VALUES ('+
                                     ','.join('?' for _ in columns)+')', expected[table])
            for rid, raw, status in database.execute('SELECT id,record_json,review_status FROM remedies'):
                row = next(r for r in self.rows if r['id'] == rid)
                self.assertEqual(json.loads(raw), row)
                self.assertEqual(status, row['review_status'])
            self.assertEqual(database.execute("SELECT count(*) FROM remedies WHERE review_status='reviewed—open'").fetchone()[0], 1)


if __name__ == '__main__':
    unittest.main()
