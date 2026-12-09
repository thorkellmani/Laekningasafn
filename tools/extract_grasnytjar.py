#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Export source-only SQL from the reviewed grasnytjar transcription.

Run from this repository with python3 tools/extract_grasnytjar.py. The parser preserves
historical text and printed labels; tools/build_indexes.py uses the same export
to build the public source indexes. Stable UUID namespaces are retained from
the original importer for compatibility, not as game-specific interpretation.
"""

import csv
import json
import re
import sys
import uuid
from pathlib import Path
from transcription_annotations import load_annotations, annotate_block_list
from modern_spellings import search_text

ROOT = Path(__file__).resolve().parents[1]
DEPOT = ROOT
SOURCE_DIR = DEPOT / "corpus/books" / "grasnytjar"
TRANSCRIPTION = SOURCE_DIR / "transcription" / "plant-entries.md"
LATIN_REGISTER = SOURCE_DIR / "reference" / "latin-crossreferences.csv"

# Fixed namespace so plant UUIDs are identical on every run (UUIDv5).
NAMESPACE = uuid.uuid5(uuid.NAMESPACE_URL, "st-vincents-snow-patrol/grasnytjar")

PAGE_RE = re.compile(r"^## PDF page (\d+) — printed page \[?(\d+)\]?$")
NUMBERED_RE = re.compile(r"^### ([IVXLC]+)\. (.+)$")
UNNUMBERED_RE = re.compile(r"^### (.+)$")
# A standalone "Name v. Other." line pointing to another entry.
CROSS_REF_RE = re.compile(r"^(?P<name>[^\s,.][^,.]{0,30}?),? v\. (?P<target>[^.]{1,35})\.$")

# Language markers that open a names line, longest first. Each maps to one or
# more ISO 639-1 codes ("Dan. og Nor." names both languages).
MARKERS = [
    (r"Danir og Normenn kalla(?: þessa urt| hana| hann)?:?", ("da", "no")),
    # Joint abbreviations: "Dan. og Nor.", "Nor. og Sv." ...
    (r"(?:Dan|Nor|Norm|Sv)\. og (?:Dan|Nor|Norm|Sv)\.", None),
    (r"Danir kalla(?: þessa urt| hana| hann)?:?", ("da",)),
    (r"Danir:", ("da",)),
    (r"Dan\.", ("da",)),
    (r"(?:Normenn|Nordmenn) kalla(?: þessa urt| hana| hann)?:?", ("no",)),
    (r"Normenn:", ("no",)),
    (r"Norm\.", ("no",)),
    (r"Nor\.", ("no",)),
    (r"N\.", ("no",)),
    (r"(?:Þydskir|Tydskir) kalla(?: þessa urt| hana| hann)?:?", ("de",)),
    (r"(?:Þydskir|Tydskir):", ("de",)),
    (r"(?:Þydsk|Tydsk)[.:]?", ("de",)),
    (r"Svíar kalla(?: þessa urt| hana| hann)?:?", ("sv",)),
    (r"Sv\.", ("sv",)),
]
MARKERS = [(re.sub(r'(?<!\\)s', '[sſ]', pattern), languages) for pattern, languages in MARKERS]
MARKER_RE = re.compile("|".join(f"(?:{m})" for m, _ in MARKERS))
LINE_START_MARKER_RE = re.compile(rf"^(?:{MARKER_RE.pattern})(?= )")


def die(message):
    sys.exit(f"extract_grasnytjar: {message}")


def source_id(key):
    """Keep existing identifiers when a source s form is restored."""
    return str(uuid.uuid5(NAMESPACE, search_text(key)))


def warn(message):
    print(f"note: {message}", file=sys.stderr)


def marker_langs(marker):
    for pattern, langs in MARKERS:
        if re.fullmatch(pattern, marker):
            if langs is None:  # joint marker: map each half
                return tuple(lang for part in marker.split(" og ") for lang in marker_langs(part))
            return langs
    die(f"unmapped marker {marker!r}")


UPPER = "A-ZÞÆØÖÁÉÍÓÚÝ"
# Fragments that describe the plant rather than name it: "med gulu blómstri",
# "som voxer paa Træer". They remain in source_text and section content.
QUALIFIER_RE = re.compile(r"^(?:med|som)\b")


def split_names(text, keep_parentheticals=False):
    """Split a run of names on commas, sentence periods and 'or' words.

    Parenthetical remarks in names lines ('(Som voxer i Moradser.)') are
    descriptions and are dropped; in a heading the one parenthetical is an
    alternative name and is kept. 'eda'/'edr' ("or") only splits when a
    capitalised name follows, so 'Netlan daufa eda blinda' stays whole.
    Everything dropped here survives in source_text and section content.
    """
    extra = []
    if keep_parentheticals:
        extra = [m.strip().rstrip(".") for m in re.findall(r"\(([^)]*)\)", text)]
    text = re.sub(r"\([^)]*\)", " ", text)
    parts = re.split(rf",\s*|\.\s+|\s+(?:eda|edr|v\.)\s+(?=[{UPPER}])", text)
    names = []
    for part in parts + extra:
        part = re.sub(r"^(?:eda|edr)\s+", "", part.strip()).rstrip(".").strip()
        if not part:
            continue
        if QUALIFIER_RE.match(part):
            warn(f"qualifier, not a name: {part!r}")
            continue
        names.append(part)
    return names


def parse_names_line(line):
    """Return [(lang, name)] for a names line; one line may hold several languages."""
    hits = list(MARKER_RE.finditer(line))
    # Only markers at the start or after a sentence break count; this keeps
    # words such as 'Dan.' inside a name from starting a new language.
    hits = [h for h in hits if h.start() == 0 or line[: h.start()].rstrip().endswith((".", ":"))]
    result = []
    for i, hit in enumerate(hits):
        end = hits[i + 1].start() if i + 1 < len(hits) else len(line)
        for lang in marker_langs(hit.group(0)):
            for name in split_names(line[hit.end():end]):
                result.append((lang, name))
    return result


def heading_names(heading):
    """Icelandic names in a heading: 'Birki, eda Biørk.' -> ['Birki', 'Biørk']."""
    return split_names(heading, keep_parentheticals=True)


def parse_sections():
    lines = TRANSCRIPTION.read_text(encoding="utf-8").split("\n")
    sections = []
    page = None
    current = None
    started = False
    for lineno, line in enumerate(lines, 1):
        if m := PAGE_RE.match(line):
            page = (int(m.group(2)), int(m.group(1)))
            started = True
            continue
        if not started or not line.strip():
            continue
        if line.startswith("## "):
            die(f"line {lineno}: unrecognised page header {line!r}")

        if m := NUMBERED_RE.match(line):
            current = new_section("entry", m.group(2), m.group(1), page, lineno)
            sections.append(current)
            continue
        if m := UNNUMBERED_RE.match(line):
            current = new_section("unnumbered_entry", m.group(1), None, page, lineno)
            sections.append(current)
            continue
        if m := CROSS_REF_RE.match(line):
            if not LINE_START_MARKER_RE.match(line):
                current = new_section("cross_reference", m.group("name"), None, page, lineno)
                current["target"] = m.group("target")
                current["blocks"].append(block("reference", line, page))
                sections.append(current)
                continue

        if current is None:
            die(f"line {lineno}: text before the first entry")
        if current["kind"] == "cross_reference":
            die(f"line {lineno}: text follows cross-reference {current['plant_name']!r}; "
                "the parser would attach it to the wrong section")
        current["blocks"].append(block(classify(current, line), line, page))
    return sections


def new_section(kind, heading, roman, page, lineno):
    if page is None:
        die(f"line {lineno}: section before any page header")
    return {
        "kind": kind,
        "plant_name": heading,
        "roman": roman,
        "printed_page": page[0],
        "pdf_page": page[1],
        "blocks": [],
        "lineno": lineno,
        "in_header": True,
    }


def block(kind, text, page):
    return {"type": kind, "text": text, "printed_page": page[0], "pdf_page": page[1]}


def classify(section, line):
    """Classify a paragraph. The header block (Latin line, names lines) ends at
    the first ordinary paragraph after the Latin line."""
    if line.startswith("|"):
        kind = "table"
    elif section["in_header"] and line.startswith("*") and line.endswith("*"):
        kind = "latin"
    elif section["in_header"] and LINE_START_MARKER_RE.match(line):
        kind = "names"
    else:
        kind = "paragraph"
        if any(b["type"] == "latin" for b in section["blocks"]):
            section["in_header"] = False
    return kind


def sql(value):
    if value is None:
        return "NULL"
    if isinstance(value, int):
        return str(value)
    return "'" + str(value).replace("'", "''") + "'"


def main():
    annotations = load_annotations(ROOT)
    for source in (TRANSCRIPTION, LATIN_REGISTER):
        if not source.is_file():
            die(f"missing source {source}; restore the text parts listed in this book's book.json")
    sections = parse_sections()

    entry_number = 0
    for seq, s in enumerate(sections, 1):
        s["sequence"] = seq
        if s["kind"] == "entry":
            entry_number += 1
            s["entry_number"] = entry_number
            key = f"entry:{entry_number}"
        else:
            s["entry_number"] = None
            key = f"{s['kind']}:{s['plant_name']}:{s['printed_page']}"
        s["id"] = source_id(key)
        latin = [b["text"] for b in s["blocks"] if b["type"] == "latin"]
        s["latin_heading"] = latin[0].strip("*") if latin else None

    counts = {k: sum(1 for s in sections if s["kind"] == k) for k in ("entry", "unnumbered_entry", "cross_reference")}
    if counts["entry"] != 190:
        die(f"expected 190 numbered entries, found {counts['entry']}")
    if len({s["id"] for s in sections}) != len(sections):
        die("duplicate plant ids")

    # Names --------------------------------------------------------------
    names = []  # (plant_id, language, name, position, source, source_text)
    by_entry = {s["entry_number"]: s for s in sections if s["entry_number"]}
    for s in sections:
        pos = 0
        def add(lang, name, source, source_text):
            nonlocal pos
            pos += 1
            names.append((s["id"], lang, name, pos, source, source_text, '[]'))

        for n in heading_names(s["plant_name"]):
            add("is", n, "heading", s["plant_name"])
        for b in s["blocks"]:
            if b["type"] == "names":
                parsed = parse_names_line(b["text"])
                if not parsed:
                    warn(f"{s['plant_name']}: names line yielded nothing: {b['text']!r}")
                for lang, n in parsed:
                    add(lang, n, "names_line", b["text"])

    with LATIN_REGISTER.open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            target = by_entry.get(int(row["body_entry_order"]))
            if target is None:
                die(f"register row {row['printed_name']!r} points to missing entry {row['body_entry_order']}")
            if target["roman"] != row["body_printed_heading"]:
                die(f"register row {row['printed_name']!r}: entry {row['body_entry_order']} is "
                    f"{target['roman']}, CSV says {row['body_printed_heading']}")
            if row["comparison"] == "printed reference error":
                # The printed register points at the wrong entry; linking it
                # would attach the name to the wrong plant.
                warn(f"skipped register name {row['expanded_name']!r}: printed reference error "
                     f"(-> {row['body_printed_heading']})")
                continue
            pos = 1 + max((n[3] for n in names if n[0] == target["id"]), default=0)
            ids = [a['id'] for a in annotations if a['book_id']=='grasnytjar'
                   and a['pdf_page']==int(row['register_pdf'])
                   and a['source_file']=='corpus/books/grasnytjar/transcription/indexes.md'
                   and a['source_text']==f"| {row['printed_name']} | {row['printed_reference']} |"]
            names.append((target["id"], "la", row["expanded_name"], pos, "latin_register", row["printed_name"], json.dumps(ids)))

    # Output ---------------------------------------------------------------
    out = sys.stdout
    out.write("-- Generated by tools/extract_grasnytjar.py from corpus/books/grasnytjar/.\n")
    out.write("-- Do not edit by hand; fix the transcription and regenerate.\n")
    out.write("-- Editorial IDs refer to corpus/books/grasnytjar/reference/transcription-annotations.json; retain that registry with this structural export.\n")
    out.write("BEGIN;\n")
    for s in sections:
        annotate_block_list(s['blocks'], annotations, 'grasnytjar')
        content = json.dumps({"blocks": s["blocks"]}, ensure_ascii=False)
        out.write(
            "INSERT INTO plants (id, sequence, kind, entry_number, roman_index, plant_name, "
            "printed_page_number, pdf_page, latin_heading, cross_reference_target, section_content) VALUES ("
            + ", ".join(sql(v) for v in (
                s["id"], s["sequence"], s["kind"], s["entry_number"], s["roman"], s["plant_name"],
                s["printed_page"], s["pdf_page"], s["latin_heading"], s.get("target"), content,
            ))
            + ");\n"
        )
    for n in names:
        out.write(
            "INSERT INTO plant_names (plant_id, language, name, position, source, source_text, editorial_annotation_ids) VALUES ("
            + ", ".join(sql(v) for v in n) + ");\n"
        )
    out.write("COMMIT;\n")

    warn(f"{counts['entry']} entries, {counts['unnumbered_entry']} unnumbered, "
         f"{counts['cross_reference']} cross-references, {len(names)} names")


if __name__ == "__main__":
    main()
