#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Regenerate source-only book indexes and validate historical attestations."""
import argparse
import csv
import json
import re
import sqlite3
import subprocess
import sys
from collections import defaultdict,deque
from contextlib import closing
from pathlib import Path
from transcription_annotations import load_annotations, matching_annotations, annotate_blocks, reject_editorial

ROOT = Path(__file__).resolve().parents[1]
FILES = {
 'plants': ('grasnytjar','plant_entries.json'),
 'plant_names': ('grasnytjar','plant_names.csv'),
 'laekningabok_sections': ('laekningabok','sections.json'),
 'laekningabok_plants': ('laekningabok','plant_register.csv'),
}
INTEGERS = {'plant_names':{'id','position','printed_page_number','pdf_page','reference_inherited'},'laekningabok_plants':{'sequence','printed_page_number','pdf_page'},'ailment_attestations':{'printed_page_number','pdf_page'}}
PAGE = re.compile(r'^## (?:PDF page (?P<gras>\d+)[^\n]*|(?:Printed page .+|Unnumbered) — PDF (?P<laek>\d+))$',re.MULTILINE)


def csv_rows(path,table):
    with path.open(encoding='utf-8',newline='') as stream:
        records = list(csv.DictReader(stream))
    for row in records:
        for key,value in row.items():
            if key in INTEGERS.get(table,set()):
                row[key] = int(value) if value else None
            elif value == '':
                row[key] = None
    return records


def page_texts(path):
    text=path.read_text()
    matches=list(PAGE.finditer(text))
    return {int(m['gras'] or m['laek']):text[m.start():matches[i+1].start() if i+1<len(matches) else len(text)] for i,m in enumerate(matches)}


def source_records(root):
    annotations = load_annotations(root)
    with closing(sqlite3.connect(':memory:')) as database:
        database.row_factory=sqlite3.Row
        database.executescript((root/'tools/source_schema.sql').read_text())
        for book in ['grasnytjar','laekningabok']:
            result=subprocess.run([sys.executable,str(root/'tools'/f'extract_{book}.py')],capture_output=True,text=True,check=True)
            database.executescript(result.stdout)
        records={table:[dict(row) for row in database.execute('SELECT * FROM '+table+' ORDER BY '+('id' if table=='plant_names' else 'sequence'))] for table in FILES}
    for table in ['plants','laekningabok_sections']:
        for row in records[table]:row['section_content']=json.loads(row['section_content'])
    plants={row['id']:row for row in records['plants']}
    register=defaultdict(deque)
    for row in csv_rows(root/'corpus/books/grasnytjar/reference/latin-crossreferences.csv','register'):
        if row['comparison']=='printed reference error':continue
        register[(int(row['body_entry_order']),row['expanded_name'],row['printed_name'])].append(row)
    body=root/'corpus/books/grasnytjar/transcription/plant-entries.md'
    body_pages=page_texts(body)
    index=root/'corpus/books/grasnytjar/transcription/indexes.md'
    index_pages=page_texts(index)
    for name in records['plant_names']:
        plant=plants[name['plant_id']]
        if name['source']=='heading':
            page=plant['pdf_page'];printed=plant['printed_page_number'];file=body
            candidates=[line for line in body_pages[page].splitlines() if plant['plant_name'] in line]
            if not candidates:raise ValueError('Plant heading not found: '+plant['id'])
            context=candidates[0];reference=None;inherited=None
        elif name['source']=='names_line':
            block=next(b for b in plant['section_content']['blocks'] if b['text']==name['source_text'])
            page=block['pdf_page'];printed=block['printed_page'];file=body;context=block['text'];reference=None;inherited=None
        else:
            key=(plant['entry_number'],name['name'],name['source_text'])
            if not register[key]:raise ValueError('Latin name has no reviewed register row: '+name['name'])
            row=register[key].popleft();page=int(row['register_pdf']);printed=None;file=index;inherited=int(row['reference_inherited']=='true');reference='idem' if inherited else row['printed_reference']
            candidates=[line for line in index_pages[page].splitlines() if name['source_text'] in line.replace('*','')]
            if not candidates:raise ValueError('Printed Latin name not found: '+name['source_text'])
            specific=[line for line in candidates if not reference or reference in line]
            context=(specific or candidates)[0]
        name.update(printed_page_number=printed,pdf_page=page,source_file=file.relative_to(root).as_posix(),source_context=context,printed_reference=reference,reference_inherited=inherited)
        matches = matching_annotations(annotations, 'grasnytjar', page, context)
        name['editorial_annotation_ids'] = json.dumps([row['id'] for row in matches])
        reject_editorial(name['name'], 'plant name')
        reject_editorial(name['source_text'], 'printed plant-name label')
    if any(queue for queue in register.values()):raise ValueError('Unmatched Latin register rows')
    annotate_blocks(records, annotations)
    return records


def load_published(root):
    records={}
    for table,(book,name) in FILES.items():
        path=root/'corpus/books'/book/'indexes'/name
        records[table]=json.loads(path.read_text()) if name.endswith('.json') else csv_rows(path,table)
    records['ailment_attestations']=[]
    for book in ['grasnytjar','laekningabok']:
        records['ailment_attestations'].extend(csv_rows(root/'corpus/books'/book/'indexes/ailment_attestations.csv','ailment_attestations'))
    return records


def whole_term(term,text):
    return any((m.start()==0 or not text[m.start()-1].isalpha()) and (m.end()==len(text) or not text[m.end()].isalpha()) for m in re.finditer(re.escape(term),text))


def validate(root,records):
    annotations = load_annotations(root)
    units={row['id']:('grasnytjar',row) for row in records['plants']}
    units.update({row['id']:('laekningabok',row) for row in records['laekningabok_sections']})
    pages={}
    for table in ['plants','laekningabok_sections']:
        for row in records[table]:
            book=units[row['id']][0]
            source=root/'corpus/books'/book/'transcription'/('plant-entries.md' if book=='grasnytjar' else 'complete.md')
            if source not in pages:pages[source]=page_texts(source)
            for block in row['section_content']['blocks']:
                if block['text'] not in pages[source].get(block['pdf_page'],''):
                    raise ValueError('Source block not found on its page: '+row['id'])
                matches = matching_annotations(annotations, book, block['pdf_page'], block['text'])
                if matches and block.get('editorial_annotation_ids') != [a['id'] for a in matches]:
                    raise ValueError('Source block lost editorial annotations: '+row['id'])
                if matches and block.get('transcribed_text') != matches[0]['source_text']:
                    raise ValueError('Source block has incorrect transcribed_text: '+row['id'])
    for row in records['plant_names']:
        reject_editorial(row['name'], 'plant name')
        reject_editorial(row['source_text'], 'printed plant-name label')
        source=(root/row['source_file']).resolve()
        if not source.is_relative_to((root/'corpus/books/grasnytjar/transcription').resolve()):raise ValueError('Invalid name source path')
        if source not in pages:pages[source]=page_texts(source)
        if not row['source_context'] or row['source_context'] not in pages[source].get(row['pdf_page'],''):
            raise ValueError('Plant name missing direct page evidence: '+str(row['id']))
        if row['source_text'] not in row['source_context'].replace('*',''):
            raise ValueError('Printed name/line not in source context: '+str(row['id']))
        if row['printed_reference'] and row['printed_reference'] not in row['source_context'].replace('*',''):
            raise ValueError('Printed reference not in source context: '+str(row['id']))
        expected_ids = [a['id'] for a in matching_annotations(annotations, 'grasnytjar', row['pdf_page'], row['source_context'])]
        if json.loads(row['editorial_annotation_ids']) != expected_ids:
            raise ValueError('Plant name lost editorial annotations: '+str(row['id']))
    register_source=root/'corpus/books/laekningabok/transcription/complete.md'
    if register_source not in pages:pages[register_source]=page_texts(register_source)
    for row in records['laekningabok_plants']:
        for field in ['name', 'name_text', 'latin_text']:
            reject_editorial(row[field] or '', 'plant register '+field)
        if row['entry_text'] not in pages[register_source].get(row['pdf_page'],''):
            raise ValueError('Plant-register entry missing source backing: '+row['id'])
    seen=set()
    occurrences=set()
    for row in records['ailment_attestations']:
        reject_editorial(row['historical_name'], 'historical ailment name')
        reject_editorial(row['latin_name'] or '', 'historical Latin name')
        occurrence=tuple(row.get(key) for key in ("book_id","source_unit_id","historical_name","latin_name","basis","printed_page_number","pdf_page","source_text"))
        if occurrence in occurrences:raise ValueError("Duplicate historical-name occurrence")
        occurrences.add(occurrence)
        if row['id'] in seen:raise ValueError('Duplicate ailment attestation')
        seen.add(row['id'])
        if row['source_unit_id'] not in units:raise ValueError('Unknown source unit for ailment name')
        book,unit=units[row['source_unit_id']]
        if book!=row['book_id']:raise ValueError('Ailment source points at wrong book')
        expected=f'corpus/books/{book}/transcription/'+('plant-entries.md' if book=='grasnytjar' else 'complete.md')
        if row['source_file']!=expected:raise ValueError('Wrong ailment source file')
        matches=[b for b in unit['section_content']['blocks'] if b['text']==row['source_text'] and b.get('printed_page')==row['printed_page_number'] and b['pdf_page']==row['pdf_page']]
        if not matches or not whole_term(row['historical_name'],row['source_text']):raise ValueError('Historical ailment name lacks exact backing: '+row['id'])
        if row['latin_name'] and row['latin_name'] not in row['source_text']:raise ValueError('Historical Latin label lacks backing')
        if row['basis'] not in {'heading','mention'}:raise ValueError('Unsupported ailment evidence type')
        if row['basis']=='heading' and not any(b['type']=='title' for b in matches):raise ValueError('Heading attestation not a printed title')


def write_records(root,records):
    for table,(book,name) in FILES.items():
        path=root/'corpus/books'/book/'indexes'/name;path.parent.mkdir(exist_ok=True)
        if name.endswith('.json'):path.write_text(json.dumps(records[table],ensure_ascii=False,indent=2)+'\n')
        else:
            with path.open('w',newline='') as stream:
                writer=csv.DictWriter(stream,fieldnames=list(records[table][0]),lineterminator='\n');writer.writeheader();writer.writerows(records[table])


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=ROOT)
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args();root=args.root.resolve()
    generated=source_records(root)
    if args.check:
        published=load_published(root)
        for table in FILES:
            if published[table]!=generated[table]:raise ValueError('Source index is stale: '+table)
    else:
        write_records(root,generated);published=load_published(root)
    validate(root,published)
    print('; '.join(f'{table}: {len(rows)}' for table,rows in published.items()))
    return 0


if __name__=='__main__':
    raise SystemExit(main())
