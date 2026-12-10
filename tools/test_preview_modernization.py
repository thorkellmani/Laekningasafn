#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Test rule scope, local precedence, protected text and preview alignment."""
import csv
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from modern_spellings import FIELDS
from preview_modernization import build_preview, load_contextual_rules, preview_line, write_preview

ROOT = Path(__file__).resolve().parents[1]


def decision(text, source, modern, rid='fixture'):
    start = text.index(source)
    return dict(id=rid, span_start=start, span_end=start+len(source),
                source_form=source, modern_form=modern)


class RulePreviewTests(unittest.TestCase):
    def test_only_long_s_is_language_independent(self):
        result = preview_line('ſ s S ß f z ɔ: ck qv ø')
        self.assertEqual(result['preview_text'], 's s S ß f z ɔ: ck qv ø')
        self.assertEqual(len(result['changes']), 1)
        self.assertEqual({p['rule_id'] for p in result['proposals']}, {'MS-CK', 'MS-QV', 'MS-O'})
        self.assertTrue(all(p['status'] == 'needs_language_review' for p in result['proposals']))

    def test_explicit_icelandic_scope_preserves_case(self):
        result = preview_line('mocka Mocka MOCKA qvenna Qvenna QVENNA ø Ø', language='is')
        self.assertEqual(result['preview_text'], 'mokka Mokka MOKKA kvenna Kvenna KVENNA ö Ö')
        self.assertFalse(result['proposals'])

    def test_foreign_scope_keeps_spelling_but_regularizes_long_s(self):
        result = preview_line('Waſſer qv ck ø dupt', language='de')
        self.assertEqual(result['preview_text'], 'Wasser qv ck ø dupt')
        self.assertFalse(result['proposals'])

    def test_approved_contextual_words_apply_in_icelandic(self):
        result = preview_line('dupt opt aptur meria lykſt uppí heﬁr hefir ádr metr sióar', language='is', contextual={k: ('CTX', v) for k, v in {'dupt':'duft','opt':'oft','aptur':'aftur','meria':'merja','lykst':'lýkst','uppí':'upp í'}.items()})
        self.assertEqual(result['preview_text'], 'duft oft aftur merja lýkst upp í heﬁr hefir ádr metr sióar')
        self.assertEqual(len(result['changes']), 6)
        self.assertFalse(result['proposals'])

    def test_decisions_override_rules_and_unchanged_forms_block_them(self):
        text = 'druckid og ſár'
        result = preview_line(text, [decision(text, 'druckid', 'drukkið'),
                                    decision(text, 'ſár', 'ſár', 'preserve')], language='is')
        self.assertEqual(result['preview_text'], 'drukkið og ſár')
        self.assertFalse(result['proposals'])
        self.assertEqual([r['status'] for r in result['changes']], ['applied', 'preserved'])

    def test_replacements_do_not_cascade(self):
        text = 'her'
        result = preview_line(text, [decision(text, 'her', 'ſck')], language='is')
        self.assertEqual(result['preview_text'], 'ſck')
        self.assertEqual(len(result['changes']), 1)

    def test_markdown_labels_targets_and_notes_are_protected(self):
        text = ('[ſár](https://example.test/ſø(a)) `ſck` <a title="ſø">ſár</a> '
                '[editorial: “ſø” unclear; X-R001] ![ſø](crop-ſø.png) [framh.] '
                'https://example.test/ſø [ſár][id-ſø]')
        result = preview_line(text, language='is')
        self.assertEqual(result['preview_text'],
                         text.replace('[ſár]', '[sár]').replace('>ſár<', '>sár<'))
        self.assertFalse(result['proposals'])

    def test_locators_editorial_lines_and_reference_definitions_are_unchanged(self):
        for text in ['## Printed page ø — PDF 8', '# Editorial ſø',
                     'Running head: ſø', '[Editorial ſø]', '*[Editorial ſø]*',
                     '[ref]: https://example.test/ſø']:
            with self.subTest(text=text):
                result = preview_line(text, language='is')
                self.assertEqual(result['preview_text'], text)
                self.assertFalse(result['proposals'])

    def test_qualified_letter_and_note_survive_length_change(self):
        clean = 'uppí lykſt ſár'
        note = '[editorial: “k” after “ly” unclear; X-R001]'
        text = clean+' '+note
        annotation = dict(id='X-R001', readings=[dict(start=clean.index('k'),
                          end=clean.index('k')+1, text='k', kind='unclear')])
        result = preview_line(text, [decision(clean, 'uppí', 'upp í')], [annotation])
        self.assertEqual(result['preview_text'], 'upp í lykst sár '+note)
        reading = result['readings'][0]
        self.assertEqual(reading['source_start'], clean.index('k'))
        self.assertEqual(reading['output_start'], clean.index('k')+1)
        self.assertEqual(reading['output_form'], 'k')
        self.assertEqual(result['editorial_annotation_ids'], ['X-R001'])

    def test_uncertain_letter_cannot_be_replaced(self):
        text = 'mocka'
        annotation = dict(id='X-R001', readings=[dict(start=2, end=3, text='c', kind='unclear')])
        result = preview_line(text, annotations=[annotation], language='is')
        self.assertEqual(result['preview_text'], text)
        self.assertEqual(result['proposals'][0]['status'], 'needs_reading_review')
        with self.assertRaisesRegex(ValueError, 'unresolved'):
            preview_line(text, [decision(text, 'mocka', 'mokka')], [annotation])

    def test_occurrence_can_modernize_around_an_unchanged_uncertain_letter(self):
        text = 'lykſt'
        annotation = dict(id='X-R001', readings=[dict(start=2, end=3, text='k', kind='unclear')])
        result = preview_line(text, [decision(text, text, 'lýkst')], [annotation])
        self.assertEqual(result['preview_text'], 'lýkst')
        self.assertEqual(result['readings'][0]['output_form'], 'k')
        self.assertEqual(result['editorial_annotation_ids'], ['X-R001'])

    def test_inserted_space_stays_outside_adjacent_reading_spans(self):
        text = 'uppí'
        annotation = dict(id='X-R001', readings=[
            dict(start=0, end=3, text='upp', kind='supplied'),
            dict(start=3, end=4, text='í', kind='supplied')])
        result = preview_line(text, [decision(text, text, 'upp í')], [annotation])
        self.assertEqual([r['output_form'] for r in result['readings']], ['upp', 'í'])

    def test_repeated_word_decision_does_not_affect_other_occurrence(self):
        text = 'mocka mocka'
        result = preview_line(text, [decision(text, 'mocka', 'mocka')], language='is')
        self.assertEqual(result['preview_text'], 'mocka mokka')

    def test_invalid_overlapping_and_markup_decisions_are_rejected(self):
        for text, rows in [('mocka', [decision('mocka', 'mocka', 'mokka')]*2),
                           ('`mocka`', [decision('`mocka`', 'mocka', 'mokka')])]:
            with self.subTest(text=text), self.assertRaisesRegex(ValueError, 'conflicts'):
                preview_line(text, rows)

    def test_alignment_records_both_ends_of_variable_length_replacement(self):
        text = 'uppí ſár'
        result = preview_line(text, [decision(text, 'uppí', 'upp í')])
        for change in result['changes']:
            self.assertEqual(text[change['source_start']:change['source_end']], change['source_form'])
            self.assertEqual(result['preview_text'][change['output_start']:change['output_end']],
                             change['modern_form'])


class CorpusPreviewTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.book = self.root/'corpus/books/example'
        (self.book/'transcription').mkdir(parents=True)
        (self.book/'book.json').write_text(json.dumps({
            'source': {'pdf_pages': 2},
            'transcription': {'parts': ['first.md', 'last.md'], 'assembled': 'complete.md'}}))
        self.first = self.book/'transcription/first.md'
        self.last = self.book/'transcription/last.md'
        (self.root/'corpus/contextual-spelling.csv').write_text('source_form,modern_form,review_status,review_date,reviewer\nmocka,mokka,approved,2026-12-09,Test\n')
        self.first.write_text('# Editorial ſø\n\n## PDF page 1\n\nſár mocku\n')
        # The page continues into the next part. Fenced code and locators must
        # not become spelling proposals or change the page assignment.
        self.last.write_text('ſár qv\n\n```\n## PDF page 99\nſø\n```\n\n## PDF page 2\n\nø ſár\n')
        (self.book/'transcription/complete.md').write_text(self.first.read_text()+self.last.read_text())
        with (self.root/'corpus/modern-spelling.csv').open('w', newline='') as stream:
            csv.DictWriter(stream, fieldnames=FIELDS).writeheader()

    def test_part_order_locators_proposals_and_source_integrity(self):
        before = {p: hashlib.sha256(p.read_bytes()).hexdigest() for p in [self.first, self.last]}
        report = build_preview(self.root)
        self.assertEqual([r['pdf_page'] for r in report['lines']], [1, 1, 2])
        self.assertEqual([r['preview_text'] for r in report['lines']], ['sár mokku', 'sár kv', 'ö sár'])
        for path, checksum in before.items():
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), checksum)
            self.assertEqual(report['source_sha256'][path.relative_to(self.root).as_posix()], checksum)
        output = self.root/'preview.json'
        write_preview(report, output)
        self.assertEqual(json.loads(output.read_text()), report)
        with output.with_suffix('.csv').open(newline='') as stream:
            rows = list(csv.DictReader(stream))
        self.assertEqual(len(rows), 3)
        self.assertIn('MS-CK', rows[0]['applied'])
        self.assertEqual(rows[0]['proposals'], '')

    def test_approved_contextual_mappings_are_applied_and_csv_backed(self):
        contextual = load_contextual_rules(ROOT)
        result = preview_line('ad med eda vid þad bædi einúngis', language='is',
                              contextual=contextual)
        self.assertEqual(result['preview_text'], 'að með eða við það bæði einungis')
        self.assertEqual(len(result['changes']), 7)
        self.assertFalse(result['proposals'])

    def test_unknown_book_is_rejected(self):
        with self.assertRaisesRegex(ValueError, 'Unknown preview books'):
            build_preview(self.root, ['missing'])


if __name__ == '__main__':
    unittest.main()
