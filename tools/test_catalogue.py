#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Check that malformed or incorrectly scoped association citations are rejected."""
import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from validate_catalogue import read_csv


class AssociationValidationTests(unittest.TestCase):
    def setUp(self):
        self.rows = read_csv(ROOT / 'catalogue/ailment_symptoms.csv')

    def reject(self, expected):
        with tempfile.TemporaryDirectory() as folder:
            folder = Path(folder)
            for name in ['symptoms.csv', 'symptom_evidence.csv']:
                (folder / name).write_bytes((ROOT / 'catalogue' / name).read_bytes())
            with (folder / 'ailment_symptoms.csv').open('w', newline='') as stream:
                writer = csv.DictWriter(stream, fieldnames=list(self.rows[0]))
                writer.writeheader()
                writer.writerows(self.rows)
            result = subprocess.run(
                [sys.executable, str(ROOT / 'tools/validate_catalogue.py'),
                 '--catalogue', str(folder)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn(expected, result.stdout)

    def test_invented_qualification(self):
        self.rows[0]['qualification_excerpt'] = 'Invented source wording'
        self.reject('qualification lacks exact source backing')

    def test_name_only_evidence(self):
        evidence = read_csv(ROOT / 'catalogue/symptom_evidence.csv')
        source = next(e for e in evidence if e['evidence_basis'] == 'named_complaint')
        self.rows[0]['symptom_evidence_id'] = source['evidence_id']
        self.reject('Name-only evidence cannot establish an association')

    def test_duplicate_association(self):
        self.rows.append(dict(self.rows[0]))
        self.reject('Duplicate or empty association')

    def test_unknown_context(self):
        row = self.rows[0]
        row['context_unit_ids'] = json.dumps(json.loads(row['context_unit_ids']) + ['unknown'])
        self.reject('context omits its evidence or crosses books')

    def test_malformed_context(self):
        self.rows[0]['context_unit_ids'] = '{}'
        self.reject('valid context-unit list')

    def test_continued_note_cannot_inherit_body_heading(self):
        row = next(r for r in self.rows if 'tentatively identifies' in r['qualification_summary'])
        row['review_basis'] = 'heading_context'
        self.reject('supported governing heading')

    def test_comparison_cannot_claim_same_unit(self):
        row = next(r for r in self.rows if r['review_basis'] == 'explicit_context')
        row['review_basis'] = 'same_unit'
        self.reject('Same-unit relationship crosses source units')

    def test_context_must_retain_both_citations(self):
        row = next(r for r in self.rows if r['review_basis'] == 'explicit_context')
        row['context_unit_ids'] = json.dumps(json.loads(row['context_unit_ids'])[:1])
        self.reject('context omits its evidence or crosses books')


if __name__ == '__main__':
    unittest.main()
