#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Check that malformed or incorrectly scoped association citations are rejected."""
import csv
import json
import subprocess
import sys
import tempfile
import unittest
import sqlite3
from contextlib import closing
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from validate_catalogue import read_csv, validate_source_reviews
from source_pages import arabic_number, matches_printed_locator, printed_label
import build_database


class PageLocatorTests(unittest.TestCase):
    def test_literal_and_editorial_page_labels(self):
        for heading, label, number in [
            ('## Printed page V — PDF 10', 'V', None),
            ('## Printed page [III] — PDF 8', '[III]', None),
            ('## Printed page [1] — PDF 14', '[1]', 1),
            ('## Printed page 232 [sic; expected 236] — PDF 249', '232', 232),
            ('## PDF page 108 — printed page 93', '93', 93),
            ('## Unnumbered — PDF 257', None, None),
            ('## PDF page 273', None, None),
        ]:
            with self.subTest(heading=heading):
                self.assertEqual(printed_label(heading), label)
                self.assertEqual(arabic_number(label), number)
                self.assertTrue(matches_printed_locator(
                    {'printed_page_label': label or '',
                     'printed_page': str(number) if number is not None else ''}, heading))

    def validate_fixture(self, change=None):
        # Deliberately small fictional text: test locator integrity, not admission.
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            book = root/'corpus/books/grasnytjar'
            (book/'transcription').mkdir(parents=True)
            (book/'book.json').write_text(json.dumps({'source': {'pdf_pages': 2}}))
            source = 'corpus/books/grasnytjar/transcription/sample.md'
            (root/source).write_text('## PDF page 1 — printed page IV\n\nLost sight.\n\n'
                                     '## PDF page 2\n\nLost sight again.\n')
            folder = root/'catalogue'
            folder.mkdir()
            (folder/'remedies.json').write_text('[]\n')
            fields = list(read_csv(ROOT/'catalogue/symptom_evidence.csv')[0])
            rows = []
            for page, label, text in [(1, 'IV', 'Lost sight.'), (2, '', 'Lost sight again.')]:
                row = dict.fromkeys(fields, '')
                row.update(evidence_id='test-'+str(page), symptom_id='test_sight_loss',
                           book='grasnytjar', source_file=source, pdf_page=str(page),
                           printed_page_label=label, evidence_basis='description',
                           exact_excerpt=text, source_context=text)
                rows.append(row)
            if change:
                change(rows)
            with (folder/'symptom_evidence.csv').open('w', newline='') as stream:
                writer = csv.DictWriter(stream, fieldnames=fields)
                writer.writeheader()
                writer.writerows(rows)
            (folder/'symptoms.csv').write_text('symptom_id,label\ntest_sight_loss,Test sight loss\n')
            for name in ['ailment_symptoms.csv', 'source_review.csv']:
                (folder/name).write_text((ROOT/'catalogue'/name).read_text().splitlines()[0]+'\n')
            return subprocess.run([sys.executable, str(ROOT/'tools/validate_catalogue.py'),
                                   '--root', str(root)], capture_output=True, text=True)

    def test_roman_and_unnumbered_citations_validate(self):
        result = self.validate_fixture()
        self.assertEqual(result.returncode, 0, result.stdout+result.stderr)

    def test_bad_labels_and_pdf_locators_are_rejected(self):
        for index, changes in [
            (0, {'printed_page_label': 'V'}),
            (0, {'printed_page': '4'}),
            (0, {'printed_page_label': ''}),
            (1, {'printed_page_label': '2', 'printed_page': '2'}),
            (1, {'pdf_page': '1'}),
            (1, {'pdf_page': ''}),
            (1, {'pdf_page': '3'}),
        ]:
            with self.subTest(index=index, changes=changes):
                result = self.validate_fixture(lambda rows: rows[index].update(changes))
                self.assertEqual(result.returncode, 1, result.stdout+result.stderr)
                self.assertIn('ERROR:', result.stdout)
                self.assertNotIn('Traceback', result.stderr)

    def test_database_preserves_numeric_roman_and_unnumbered_labels(self):
        expected = build_database.expected_rows(ROOT)
        columns = build_database.COLUMNS['symptom_evidence']
        actual = [dict(zip(columns, row)) for row in expected['symptom_evidence']]
        roman = next(row for row in actual if row['printed_page_label'] == 'V')
        numeric = next(row for row in actual if row['printed_page'] is not None)
        unnumbered = dict(roman, evidence_id='test-unnumbered', book='grasnytjar',
                          pdf_page=273, printed_page=None, printed_page_label=None)
        with closing(sqlite3.connect(':memory:')) as database:
            database.executescript(build_database.SCHEMA)
            for table in ['books', 'pages', 'symptoms']:
                database.executemany('INSERT INTO '+table+' VALUES ('+
                                     ','.join('?' for _ in build_database.COLUMNS[table])+')',
                                     expected[table])
            database.executemany('INSERT INTO symptom_evidence VALUES ('+
                                 ','.join('?' for _ in columns)+')',
                                 [tuple(row[c] for c in columns) for row in [roman, numeric, unnumbered]])
            for row in [roman, numeric, unnumbered]:
                stored = database.execute('SELECT printed_page, printed_page_label, pdf_page '
                                          'FROM symptom_sources WHERE evidence_id=?',
                                          (row['evidence_id'],)).fetchone()
                self.assertEqual(stored, (row['printed_page'], row['printed_page_label'], row['pdf_page']))


class AssociationValidationTests(unittest.TestCase):
    def setUp(self):
        self.rows = read_csv(ROOT / 'catalogue/ailment_symptoms.csv')

    def reject(self, expected):
        with tempfile.TemporaryDirectory() as folder:
            folder = Path(folder)
            for name in ['symptoms.csv', 'symptom_evidence.csv', 'source_review.csv']:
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

    def test_editorial_label_cannot_be_quoted_as_source(self):
        self.rows[0]['qualification_excerpt'] += ' [editorial: unclear; L-R001]'
        self.reject('Editorial label in exact qualification excerpt')

    def test_name_only_evidence(self):
        evidence = read_csv(ROOT / 'catalogue/symptom_evidence.csv')
        source = next(e for e in evidence if e['evidence_basis'] == 'named_complaint')
        self.rows[0]['symptom_evidence_id'] = source['evidence_id']
        self.reject('Name-only evidence cannot establish an association')

    def test_question_prompt_evidence(self):
        evidence = read_csv(ROOT / 'catalogue/symptom_evidence.csv')
        source = next(e for e in evidence if e['evidence_basis'] == 'question_prompt')
        self.rows[0]['symptom_evidence_id'] = source['evidence_id']
        self.reject('Question-prompt evidence cannot establish an association')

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


class SourceReviewValidationTests(unittest.TestCase):
    def setUp(self):
        self.rows = read_csv(ROOT / 'catalogue/source_review.csv')
        self.evidence = read_csv(ROOT / 'catalogue/symptom_evidence.csv')
        self.associations = read_csv(ROOT / 'catalogue/ailment_symptoms.csv')

    def errors(self):
        return validate_source_reviews(ROOT, self.rows, self.evidence, self.associations)

    def test_published_ledger(self):
        self.assertEqual(self.errors(), [])

    def test_unknown_source(self):
        self.rows[0]['source_unit_id'] = 'unknown'
        self.assertTrue(any('invalid source locator' in e for e in self.errors()))

    def test_unrelated_evidence(self):
        row = self.rows[0]
        other = next(e for e in self.evidence if e['book'] != row['book'])
        row['evidence_ids'] = json.dumps([other['evidence_id']])
        self.assertTrue(any('another unit' in e for e in self.errors()))

    def test_preface_evidence_cannot_move_to_another_unsectioned_unit(self):
        row = next(r for r in self.rows if 'Haldór' in r['notes'])
        units = json.loads((ROOT/'corpus/books/laekningabok/indexes/sections.json').read_text())
        row['source_unit_id'] = next(u['id'] for u in units
                                     if u['section_number'] is None and u['id'] != row['source_unit_id'])
        self.assertTrue(any('outside its source unit' in e for e in self.errors()))

    def test_unrelated_association(self):
        self.rows[0]['association_ids'] = json.dumps([self.associations[0]['association_id']])
        self.assertTrue(any('unrelated association' in e for e in self.errors()))

    def test_no_additions_status_cannot_hide_additions(self):
        row = next(r for r in self.rows if json.loads(r['evidence_ids']))
        row['review_status'] = 'reviewed_no_addition'
        self.assertTrue(any('status disagrees' in e for e in self.errors()))


class EditorialSeparationTests(unittest.TestCase):
    def reject(self, filename, column, expected):
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)
            for name in ['symptoms.csv', 'symptom_evidence.csv', 'source_review.csv', 'ailment_symptoms.csv']:
                (folder/name).write_bytes((ROOT/'catalogue'/name).read_bytes())
            rows = read_csv(folder/filename)
            rows[0][column] += ' [editorial: initial “x” unclear; L-R001]'
            with (folder/filename).open('w', newline='') as stream:
                writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
                writer.writeheader()
                writer.writerows(rows)
            result = subprocess.run([sys.executable, str(ROOT/'tools/validate_catalogue.py'),
                                     '--catalogue', str(folder)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertIn(expected, result.stdout)

    def test_normalized_label_cannot_include_editorial_note(self):
        self.reject('symptoms.csv', 'label', 'Editorial label in normalized symptom label')

    def test_exact_excerpt_cannot_include_editorial_note(self):
        self.reject('symptom_evidence.csv', 'exact_excerpt', 'Editorial label in exact source excerpt')


if __name__ == '__main__':
    unittest.main()
