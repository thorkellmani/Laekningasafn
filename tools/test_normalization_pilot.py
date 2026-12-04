#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Protect source alignment, editorial caveats and portable pilot exports."""
import json
import tempfile
import unittest
from pathlib import Path

from normalization_pilot import ROOT, export_pilot, load_pilot, search_pilot


class NormalizationPilotTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        (self.root/'books').symlink_to(ROOT/'books', target_is_directory=True)
        (self.root/'LICENSE').symlink_to(ROOT/'LICENSE')
        (self.root/'catalogue').mkdir()
        self.data = json.loads((ROOT/'catalogue/normalization-pilot.json').read_text())

    def save(self):
        (self.root/'catalogue/normalization-pilot.json').write_text(
            json.dumps(self.data, ensure_ascii=False))

    def reject(self, message):
        self.save()
        with self.assertRaisesRegex(ValueError, message):
            load_pilot(self.root)

    def test_export_round_trip_keeps_sources_and_caveats(self):
        self.save()
        bundle = json.loads(json.dumps(export_pilot(self.root)))
        self.assertEqual(bundle['records'], self.data['records'])
        self.assertEqual(set(bundle['books']), {'grasnytjar', 'laekningabok'})
        for book, exported in bundle['books'].items():
            self.assertEqual(exported['editorial_declaration_markdown'],
                             (ROOT/'books'/book/'METHODOLOGY.md').read_text())
        annotation = bundle['editorial_annotations'][0]
        self.assertEqual(annotation['id'], 'L-R005')
        self.assertEqual(annotation['readings'][0]['kind'], 'unclear')
        self.assertFalse(bundle['review']['independent_human_review'])

    def test_readable_table_agrees_with_machine_readable_pairs(self):
        guide = (ROOT/'catalogue/README.md').read_text()
        for row in self.data['records']:
            line = next(s for s in guide.splitlines() if s.startswith('| '+row['id']+';'))
            cells = line.split('|')
            self.assertEqual(cells[2].strip(), '`'+row['source_text']+'`')
            self.assertEqual(cells[3].strip(), '`'+row['search_text']+'`')

    def test_modern_query_returns_historical_form_with_qualification(self):
        self.save()
        rows = search_pilot(export_pilot(self.root), 'AUGNALOKIÐ')
        self.assertEqual(len(rows), 1)
        self.assertIn('augnalokid', rows[0]['source_text'])
        self.assertEqual(rows[0]['editorial_annotation_ids'], ['L-R005'])
        self.assertIn('unclear', rows[0]['qualifications'][0])

    def test_word_split_and_semantic_hold(self):
        self.save()
        bundle = export_pilot(self.root)
        row = search_pilot(bundle, 'upp í')[0]
        self.assertEqual(row['source_text'], 'uppí lærkyrtilinn')
        self.assertEqual(search_pilot(bundle, 'sedation'), [])
        with self.assertRaisesRegex(ValueError, 'empty'):
            search_pilot(bundle, ' ')

    def test_correct_excerpt_on_wrong_page_is_rejected(self):
        self.data['records'][1]['pdf_page'] = 120
        self.reject('excerpt/page mismatch')

    def test_stale_source_fingerprint_is_rejected(self):
        self.data['records'][0]['source_file_sha256'] = '0'*64
        self.reject('Stale source fingerprint')

    def test_paragraph_caveat_cannot_be_dropped(self):
        self.data['records'][2]['editorial_annotation_ids'] = []
        self.reject('editorial qualification')

    def test_silent_candidate_change_is_rejected(self):
        row = self.data['records'][1]
        row['search_text'] = row['search_text'].replace('lýkst', 'lýst')
        self.reject('Alignment does not reconstruct')

    def test_unregistered_change_is_rejected_even_if_aligned(self):
        row = self.data['records'][1]
        row['alignment'][1]['search'] = ' swells, so '
        row['search_text'] = ''.join(s['search'] for s in row['alignment'])
        self.reject('Undeclared transformation')

    def test_declaring_a_rule_cannot_settle_an_uncertain_letter(self):
        row = self.data['records'][1]
        segment = next(s for s in row['alignment'] if s['source'] == 'k')
        segment.update(search='r', rule='NS-D')
        self.data['rules']['NS-D']['pairs'].append(['k', 'r'])
        row['search_text'] = ''.join(s['search'] for s in row['alignment'])
        self.reject('Uncertain reading transformed')

    def test_accent_change_preserves_uncertain_consonant_and_caveat(self):
        self.save()
        row = search_pilot(export_pilot(self.root), 'lýkst oft aftur')[0]
        self.assertIn('lykst opt aptur', row['source_text'])
        self.assertEqual(row['editorial_annotation_ids'], ['L-R005'])
        self.assertIn({'source': 'k', 'search': 'k', 'rule': None}, row['alignment'])
        self.assertIn('unclear', row['qualifications'][0])

    def test_reviewed_spellings_are_searchable_without_semantic_substitution(self):
        self.save()
        bundle = export_pilot(self.root)
        for query, historical in [('haulinn', 'haulin'),
                                  ('lærkirtilinn', 'lærkyrtilinn'),
                                  ('svefnlétta', 'svefn-letta')]:
            with self.subTest(query=query):
                rows = search_pilot(bundle, query)
                self.assertEqual(len(rows), 1)
                self.assertIn(historical, rows[0]['source_text'])
        self.assertEqual(search_pilot(bundle, 'kviðslit'), [])

    def test_icelandic_rules_cannot_be_applied_to_foreign_text(self):
        self.data['records'][0]['language'] = 'la'
        self.reject('Foreign text changed')


if __name__ == '__main__':
    unittest.main()
