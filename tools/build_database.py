#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Build the portable SQLite publication from editable depot sources."""
import argparse
import csv
import json
import re
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path
from contextlib import closing
import build_indexes
from preview_modernization import build_preview
from transcription_annotations import load_annotations
from source_pages import arabic_number
from remedies import load_remedies
from modern_spellings import FIELDS as SPELLING_FIELDS, load_modern_spellings

ROOT = Path(__file__).resolve().parents[1]
PAGE = re.compile(r'^## (?:PDF page (?P<gras>\d+)(?P<gras_label>[^\n]*)|(?P<laek_label>Printed page .+|Unnumbered) — PDF (?P<laek>\d+))$', re.MULTILINE)
SCHEMA = '''
PRAGMA foreign_keys = ON;
CREATE TABLE books (
 id TEXT PRIMARY KEY,
 title TEXT NOT NULL,
 author TEXT NOT NULL,
 edition_year INTEGER NOT NULL,
 language TEXT NOT NULL,
 source_url TEXT NOT NULL,
 source_pdf TEXT NOT NULL,
 source_sha256 TEXT NOT NULL,
 pdf_page_count INTEGER NOT NULL,
 metadata_json TEXT NOT NULL
);
CREATE TABLE text_parts (
 book_id TEXT NOT NULL REFERENCES books(id),
 position INTEGER NOT NULL,
 source_file TEXT NOT NULL UNIQUE,
 content TEXT NOT NULL,
 PRIMARY KEY (book_id, position)
);
CREATE TABLE pages (
 book_id TEXT NOT NULL REFERENCES books(id),
 pdf_page INTEGER NOT NULL,
 printed_page_label TEXT,
 heading TEXT NOT NULL,
 content TEXT NOT NULL,
 editorial_annotation_ids TEXT NOT NULL,
 PRIMARY KEY (book_id, pdf_page)
);
CREATE TABLE symptoms (
 symptom_id TEXT PRIMARY KEY,
 label TEXT NOT NULL
);
CREATE TABLE symptom_evidence (
 evidence_id TEXT PRIMARY KEY,
 symptom_id TEXT NOT NULL REFERENCES symptoms(symptom_id),
 book TEXT NOT NULL,
 source_file TEXT NOT NULL,
 printed_page INTEGER,
 pdf_page INTEGER NOT NULL,
 section_number INTEGER,
 printed_section_label TEXT,
 entry_number INTEGER,
 printed_entry_label TEXT,
 evidence_basis TEXT NOT NULL CHECK (evidence_basis IN ('description', 'named_complaint', 'question_prompt')),
 exact_excerpt TEXT NOT NULL,
 source_context TEXT NOT NULL,
 printed_page_label TEXT,
 FOREIGN KEY (book, pdf_page) REFERENCES pages(book_id, pdf_page)
);
CREATE INDEX symptom_evidence_symptom ON symptom_evidence(symptom_id);
CREATE INDEX symptom_evidence_page ON symptom_evidence(book, pdf_page);
CREATE VIEW symptom_sources AS
 SELECT s.symptom_id, s.label, b.title AS book_title, b.edition_year,
        e.printed_page, e.pdf_page, e.evidence_basis, e.exact_excerpt,
        e.source_context, e.source_file, b.source_url, e.evidence_id,
        e.printed_page_label
 FROM symptoms s JOIN symptom_evidence e ON e.symptom_id = s.symptom_id
 JOIN books b ON b.id = e.book;
'''
COLUMNS = {
 'books': ('id','title','author','edition_year','language','source_url','source_pdf','source_sha256','pdf_page_count','metadata_json'),
 'text_parts': ('book_id','position','source_file','content'),
 'pages': ('book_id','pdf_page','printed_page_label','heading','content','editorial_annotation_ids'),
 'symptoms': ('symptom_id','label'),
 'symptom_evidence': ('evidence_id','symptom_id','book','source_file','printed_page','pdf_page','section_number','printed_section_label','entry_number','printed_entry_label','evidence_basis','exact_excerpt','source_context','printed_page_label'),
}
COLUMNS.update({'plants': ('id',
            'sequence',
            'kind',
            'entry_number',
            'roman_index',
            'plant_name',
            'printed_page_number',
            'pdf_page',
            'latin_heading',
            'cross_reference_target',
            'section_content'),
 'plant_names': ('id',
                 'plant_id',
                 'language',
                 'name',
                 'position',
                 'source',
                 'source_text',
                 'printed_page_number',
                 'pdf_page',
                 'source_file',
                 'source_context',
                 'printed_reference',
                 'reference_inherited',
                 'editorial_annotation_ids'),
 'laekningabok_sections': ('id',
                           'sequence',
                           'kind',
                           'chapter',
                           'section_number',
                           'section_label',
                           'recipe_number',
                           'heading',
                           'chapter_title',
                           'topic_title',
                           'topic_start',
                           'printed_page_label',
                           'printed_page_number',
                           'pdf_page',
                           'section_content'),
 'laekningabok_plants': ('id',
                         'sequence',
                         'name',
                         'name_text',
                         'latin_text',
                         'see_target',
                         'entry_text',
                         'printed_page_number',
                         'pdf_page'),
 'ailment_attestations': ('id',
                          'book_id',
                          'source_unit_id',
                          'historical_name',
                          'latin_name',
                          'basis',
                          'printed_page_number',
                          'pdf_page',
                          'source_text',
                          'source_file')})
ATTESTATION_SCHEMA = """
CREATE TABLE ailment_attestations (
 id TEXT PRIMARY KEY,
 book_id TEXT NOT NULL REFERENCES books(id),
 source_unit_id TEXT NOT NULL,
 historical_name TEXT NOT NULL,
 latin_name TEXT,
 basis TEXT NOT NULL CHECK (basis IN ('heading','mention')),
 printed_page_number INTEGER NOT NULL,
 pdf_page INTEGER NOT NULL,
 source_text TEXT NOT NULL,
 source_file TEXT NOT NULL,
 FOREIGN KEY (book_id,pdf_page) REFERENCES pages(book_id,pdf_page)
);
CREATE INDEX ailment_attestations_name ON ailment_attestations(historical_name);
"""

ASSOCIATION_SCHEMA = """
CREATE TABLE ailment_symptoms (
 association_id TEXT PRIMARY KEY,
 ailment_attestation_id TEXT NOT NULL REFERENCES ailment_attestations(id),
 symptom_evidence_id TEXT NOT NULL REFERENCES symptom_evidence(evidence_id),
 qualification_summary TEXT NOT NULL,
 qualification_excerpt TEXT NOT NULL,
 review_basis TEXT NOT NULL CHECK (review_basis IN ('heading_context','same_unit','explicit_context')),
 context_unit_ids TEXT NOT NULL,
 UNIQUE (ailment_attestation_id, symptom_evidence_id)
);
CREATE VIEW ailment_symptom_sources AS
 SELECT r.association_id, a.historical_name, a.latin_name,
        s.symptom_id, s.label AS symptom, b.title AS book_title,
        e.printed_page, e.pdf_page, e.section_number, e.exact_excerpt,
        r.qualification_summary, r.qualification_excerpt,
        r.review_basis, r.context_unit_ids,
        e.source_context, e.source_file,
        a.printed_page_number AS ailment_printed_page,
        a.source_text AS ailment_heading,
        a.basis AS ailment_basis, a.source_unit_id AS ailment_source_unit_id,
        e.printed_page_label
 FROM ailment_symptoms r
 JOIN ailment_attestations a ON a.id = r.ailment_attestation_id
 JOIN symptom_evidence e ON e.evidence_id = r.symptom_evidence_id
 JOIN symptoms s ON s.symptom_id = e.symptom_id
 JOIN books b ON b.id = e.book;
"""
COLUMNS['ailment_symptoms'] = ('association_id','ailment_attestation_id','symptom_evidence_id','qualification_summary','qualification_excerpt','review_basis','context_unit_ids')

SOURCE_REVIEW_SCHEMA = """
CREATE TABLE source_reviews (
 book TEXT NOT NULL REFERENCES books(id),
 source_unit_id TEXT NOT NULL,
 section_number INTEGER,
 review_scope TEXT NOT NULL,
 review_status TEXT NOT NULL CHECK (review_status IN ('reviewed_added','reviewed_no_addition','reviewed_with_deferrals')),
 evidence_ids TEXT NOT NULL,
 association_ids TEXT NOT NULL,
 notes TEXT NOT NULL,
 PRIMARY KEY (book, source_unit_id, review_scope)
);
"""
COLUMNS['source_reviews'] = ('book','source_unit_id','section_number','review_scope','review_status','evidence_ids','association_ids','notes')

ANNOTATION_SCHEMA = """
CREATE TABLE editorial_annotations (
 id TEXT PRIMARY KEY,
 book_id TEXT NOT NULL REFERENCES books(id),
 source_file TEXT NOT NULL REFERENCES text_parts(source_file),
 pdf_page INTEGER NOT NULL,
 source_text TEXT NOT NULL,
 source_context TEXT NOT NULL,
 display_note TEXT NOT NULL,
 readings TEXT NOT NULL,
 review_file TEXT NOT NULL,
 review_anchor TEXT NOT NULL,
 FOREIGN KEY (book_id,pdf_page) REFERENCES pages(book_id,pdf_page)
);
CREATE INDEX editorial_annotations_page ON editorial_annotations(book_id,pdf_page);
CREATE VIEW plant_name_annotations AS
 SELECT p.id AS plant_name_id, p.name, a.*
 FROM plant_names p JOIN editorial_annotations a
 ON a.book_id = 'grasnytjar' AND a.source_file = p.source_file
 AND a.pdf_page = p.pdf_page AND a.source_context = p.source_context;
"""
COLUMNS['editorial_annotations'] = ('id','book_id','source_file','pdf_page','source_text','source_context','display_note','readings','review_file','review_anchor')

REMEDY_SCHEMA = """
CREATE TABLE remedies (
 id TEXT PRIMARY KEY,
 book TEXT NOT NULL REFERENCES books(id),
 source_unit_id TEXT NOT NULL,
 source_file TEXT NOT NULL REFERENCES text_parts(source_file),
 pdf_page INTEGER NOT NULL,
 printed_page_label TEXT,
 discourse TEXT NOT NULL,
 source_excerpt TEXT NOT NULL,
 review_status TEXT NOT NULL,
 record_json TEXT NOT NULL,
 FOREIGN KEY (book,pdf_page) REFERENCES pages(book_id,pdf_page)
);
CREATE INDEX remedies_source_unit ON remedies(book,source_unit_id);
"""
COLUMNS['remedies'] = ('id','book','source_unit_id','source_file','pdf_page',
                       'printed_page_label','discourse','source_excerpt','review_status','record_json')

MODERN_SPELLING_SCHEMA = """
CREATE TABLE modern_spellings (
 id TEXT PRIMARY KEY,
 book_id TEXT NOT NULL REFERENCES books(id),
 source_file TEXT NOT NULL REFERENCES text_parts(source_file),
 pdf_page INTEGER NOT NULL,
 source_text TEXT NOT NULL,
 span_start INTEGER NOT NULL CHECK (span_start >= 0),
 span_end INTEGER NOT NULL CHECK (span_end > span_start),
 source_form TEXT NOT NULL,
 modern_form TEXT NOT NULL,
 review_date TEXT NOT NULL,
 reviewer TEXT NOT NULL,
 review_file TEXT NOT NULL,
 review_anchor TEXT NOT NULL,
 editorial_annotation_ids TEXT NOT NULL,
 FOREIGN KEY (book_id,pdf_page) REFERENCES pages(book_id,pdf_page)
);
CREATE INDEX modern_spellings_page ON modern_spellings(book_id,pdf_page);
CREATE VIEW page_search_text AS
 SELECT book_id, pdf_page, replace(content, 'ſ', 's') AS search_text,
        editorial_annotation_ids FROM pages;
"""
COLUMNS['modern_spellings'] = (*SPELLING_FIELDS, 'editorial_annotation_ids')

ORDER = {'books':'id','text_parts':'book_id, position','pages':'book_id, pdf_page','symptoms':'symptom_id','symptom_evidence':'evidence_id'}
ORDER.update({'plants':'sequence','plant_names':'id','laekningabok_sections':'sequence','laekningabok_plants':'sequence','ailment_attestations':'id'})
ORDER['ailment_symptoms'] = 'association_id'
ORDER['source_reviews'] = 'book, source_unit_id, review_scope'
ORDER['editorial_annotations'] = 'id'
ORDER['remedies'] = 'id'
ORDER['modern_spellings'] = 'id'


def read_csv(path):
    with path.open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))


ALIGNMENT_SCHEMA = """
CREATE TABLE modernization_lines (
 source_file TEXT NOT NULL REFERENCES text_parts(source_file),
 source_line INTEGER NOT NULL,
 rule_set_version TEXT NOT NULL,
 changes TEXT NOT NULL,
 readings TEXT NOT NULL,
 editorial_annotation_ids TEXT NOT NULL,
 PRIMARY KEY (source_file, source_line)
);
"""
COLUMNS['modernization_lines'] = ('source_file', 'source_line', 'rule_set_version',
                                  'changes', 'readings', 'editorial_annotation_ids')
ORDER['modernization_lines'] = 'source_file, source_line'


def expected_rows(root, modernized=False):
    records = {table: [] for table in COLUMNS}
    by_part = {}
    if modernized:
        report = build_preview(root)
        for line in report['lines']:
            path = line['source_file']
            number = line['source_line']
            by_part.setdefault(path, []).append(line)
            records['modernization_lines'].append((
                path, number, report['rule_set_version'],
                *(json.dumps(line[key], ensure_ascii=False)
                  for key in ('changes', 'readings', 'editorial_annotation_ids'))))
    else:
        del records['modernization_lines']
    annotations = load_annotations(root)
    for annotation in annotations:
        values = dict(annotation)
        values['readings'] = json.dumps(values['readings'],ensure_ascii=False)
        records['editorial_annotations'].append(tuple(values[c] for c in COLUMNS['editorial_annotations']))
    for manifest in sorted((root / 'corpus/books').glob('*/book.json')):
        metadata = json.loads(manifest.read_text())
        book = manifest.parent.name
        source = metadata['source']
        records['books'].append((book,metadata['title'],metadata['author'],metadata['edition_year'],metadata['language'],source['url'],f'corpus/books/{book}/'+source['pdf'],source['sha256'],source['pdf_pages'],json.dumps(metadata,ensure_ascii=False,sort_keys=True)))
        parts = []
        for position, relative in enumerate(metadata['transcription']['parts'],1):
            path = manifest.parent / 'transcription' / relative
            source_file = path.relative_to(root).as_posix()
            content = path.read_text()
            if source_file in by_part:
                lines = content.splitlines(keepends=True)
                for row in by_part[source_file]:
                    index = row['source_line'] - 1
                    source_line = row['source_text']
                    if lines[index].splitlines() != [source_line]:
                        raise ValueError(f"Modernization source mismatch: {source_file}:{index+1}")
                    lines[index] = row['preview_text'] + lines[index][len(source_line):]
                content = ''.join(lines)
            records['text_parts'].append((book, position, source_file, content))
            parts.append(content)
        text = ''.join(parts)
        headings = list(PAGE.finditer(text))
        seen = set()
        for index, match in enumerate(headings):
            number = int(match['gras'] or match['laek'])
            if number in seen:
                raise ValueError(f'Duplicate PDF page: {book} {number}')
            seen.add(number)
            raw = match['gras_label'] or match['laek_label']
            label = re.search(r'(?:printed|Printed) page (.+)',raw or '')
            printed = label[1].strip() if label else None
            end = headings[index+1].start() if index+1<len(headings) else len(text)
            ids = [a['id'] for a in annotations if a['book_id']==book and a['pdf_page']==number]
            records['pages'].append((book,number,printed,match[0],text[match.start():end],json.dumps(ids)))
        if seen != set(range(1,source['pdf_pages']+1)):
            raise ValueError(f'PDF-page coverage mismatch: {book}')
    for row in read_csv(root / 'catalogue/symptoms.csv'):
        records['symptoms'].append((row['symptom_id'],row['label']))
    for row in read_csv(root / 'catalogue/symptom_evidence.csv'):
        values = dict(row)
        values['printed_page'] = arabic_number(values['printed_page'])
        for column in ['pdf_page','section_number','entry_number']:
            values[column] = int(values[column]) if values[column] else None
        for column in ['printed_section_label','printed_entry_label','printed_page_label']:
            values[column] = values[column] or None
        records['symptom_evidence'].append(tuple(values[c] for c in COLUMNS['symptom_evidence']))
    for table, rows in build_indexes.load_published(root).items():
        for row in rows:
            values=dict(row)
            if isinstance(values.get('section_content'),dict):
                values['section_content']=json.dumps(values['section_content'],ensure_ascii=False)
            records[table].append(tuple(values[column] for column in COLUMNS[table]))
    for row in read_csv(root / 'catalogue/ailment_symptoms.csv'):
        records['ailment_symptoms'].append(tuple(row[column] for column in COLUMNS['ailment_symptoms']))
    for row in read_csv(root / 'catalogue/source_review.csv'):
        values = dict(row)
        values['section_number'] = int(values['section_number']) if values['section_number'] else None
        records['source_reviews'].append(tuple(values[c] for c in COLUMNS['source_reviews']))
    for row in load_remedies(root):
        values = dict(row, record_json=json.dumps(row, ensure_ascii=False))
        records['remedies'].append(tuple(values[c] for c in COLUMNS['remedies']))
    for row in load_modern_spellings(root):
        records['modern_spellings'].append(tuple(row[c] for c in COLUMNS['modern_spellings']))
    return records


def check_database(path, expected):
    with closing(sqlite3.connect(path.resolve().as_uri()+'?mode=ro',uri=True)) as database:
        if database.execute('PRAGMA integrity_check').fetchall() != [('ok',)]:
            raise ValueError('SQLite integrity check failed')
        if database.execute('PRAGMA foreign_key_check').fetchall():
            raise ValueError('SQLite foreign-key check failed')
        for table in expected:
            columns = COLUMNS[table]
            actual = database.execute(f'SELECT {", ".join(columns)} FROM {table} ORDER BY {ORDER[table]}').fetchall()
            indexes = [columns.index(name.strip()) for name in ORDER[table].split(',')]
            ordered = sorted(expected[table],key=lambda row:tuple(row[i] for i in indexes))
            if actual != ordered:
                raise ValueError(f'Published database is stale: {table}')
        unsupported = database.execute('SELECT symptom_id FROM symptoms WHERE symptom_id NOT IN (SELECT symptom_id FROM symptom_evidence)').fetchall()
        if unsupported:
            raise ValueError('Database contains unsupported symptoms')
        if database.execute('SELECT count(*) FROM symptom_sources').fetchone()[0] != len(expected['symptom_evidence']):
            raise ValueError('Source lookup view has incomplete evidence')
        if database.execute('SELECT count(*) FROM ailment_symptom_sources').fetchone()[0] != len(expected['ailment_symptoms']):
            raise ValueError('Association lookup view has incomplete evidence')
        annotations = {row[0]:row for row in expected['editorial_annotations']}
        for book, page, ids in database.execute('SELECT book_id,pdf_page,editorial_annotation_ids FROM pages'):
            expected_ids = [a[0] for a in annotations.values() if a[1]==book and a[3]==page]
            if json.loads(ids) != expected_ids:
                raise ValueError('Page lost editorial annotation links')
        expected_links = sorted((row[0], rid) for row in expected['plant_names']
                                for rid in json.loads(row[COLUMNS['plant_names'].index('editorial_annotation_ids')]))
        actual_links = database.execute('SELECT plant_name_id,id FROM plant_name_annotations ORDER BY plant_name_id,id').fetchall()
        if actual_links != expected_links:
            raise ValueError('Plant-name annotation view has incomplete links')
        search_pages = database.execute('SELECT book_id,pdf_page,search_text,editorial_annotation_ids '
                                        'FROM page_search_text ORDER BY book_id,pdf_page').fetchall()
        expected_search = sorted((r[0],r[1],r[4].replace('ſ','s'),r[5]) for r in expected['pages'])
        if search_pages != expected_search:
            raise ValueError('Search text lost source text or qualification links')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=ROOT)
    parser.add_argument('--modernized', action='store_true', help='build the modernized reading edition')
    parser.add_argument('--output',type=Path)
    parser.add_argument('--check',action='store_true',help='verify the published database without rewriting it')
    args = parser.parse_args()
    root = args.root.resolve()
    filename = 'transcription-depot-modernized.sqlite3' if args.modernized else 'transcription-depot.sqlite3'
    output = args.output or root / 'data' / filename
    for tool in ['build_transcriptions.py','validate_catalogue.py','build_indexes.py']:
        command = [sys.executable,str(root / 'tools' / tool)]
        command += ['--root',str(root)]
        if tool=='build_indexes.py' or (tool=='build_transcriptions.py' and args.check):
            command += ['--check']
        subprocess.run(command,check=True)
    expected = expected_rows(root, args.modernized)
    if args.check:
        check_database(output,expected)
        print('Database is current and valid:',output)
        return 0
    output.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.NamedTemporaryFile(prefix='.transcriptions-',suffix='.tmp',dir=output.parent,delete=False) as stream:
        temporary = Path(stream.name)
    try:
        with closing(sqlite3.connect(temporary)) as database:
            database.executescript(SCHEMA+(root/'tools/source_schema.sql').read_text()+ATTESTATION_SCHEMA+ASSOCIATION_SCHEMA+SOURCE_REVIEW_SCHEMA+ANNOTATION_SCHEMA+REMEDY_SCHEMA+MODERN_SPELLING_SCHEMA)
            if args.modernized:
                database.executescript(ALIGNMENT_SCHEMA)
            for table in expected:
                columns = COLUMNS[table]
                database.executemany(f'INSERT INTO {table} ({", ".join(columns)}) VALUES ({", ".join("?" for _ in columns)})',expected[table])
            database.commit()
        check_database(temporary,expected)
        temporary.replace(output)
    finally:
        temporary.unlink(missing_ok=True)
    print('Built',output)
    print('; '.join(f'{table}: {len(rows)}' for table,rows in expected.items()))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
