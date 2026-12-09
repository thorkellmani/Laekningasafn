#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Export source-only SQL from the reviewed laekningabok transcription.

Run from this repository with python3 tools/extract_laekningabok.py. The parser preserves
historical text and printed labels; tools/build_indexes.py uses the same export
to build the public source indexes. Stable UUID namespaces are retained from
the original importer for compatibility, not as game-specific interpretation.
"""

import json
import re
import sys
import uuid
from pathlib import Path
from transcription_annotations import load_annotations, annotate_block_list
from modern_spellings import search_text

ROOT = Path(__file__).resolve().parents[1]
DEPOT = ROOT
TRANSCRIPTION = DEPOT / "corpus/books" / "laekningabok" / "transcription" / "complete.md"

# Fixed namespace so section UUIDs are identical on every run (UUIDv5).
NAMESPACE = uuid.uuid5(uuid.NAMESPACE_URL, "st-vincents-snow-patrol/laekningabok")

PAGE_RE = re.compile(r"^## (?:Printed page (?P<label>.+?)(?: \[sic; expected \d+\])?|Unnumbered) — PDF (?P<pdf>\d+)$")
CHAPTER_RE = re.compile(r"^## ([IVX]+)\. Kapítuli\.$")
SECTION_RE = re.compile(r"^### §\.? (\d+)\.$")
RECIPE_RE = re.compile(r"^### No\. (\d+)\.$")
INDEX_LETTER_RE = re.compile(r"^### ([A-ZÞÆØ])\.$")
BACK_MATTER = {
    "## Adal-Registur": "index",
    "## Registur": "plant_register",
    "## Listi": "recipe_list",
    "## Prentvillur.": "errata",
}
# Editorial lines written by the transcribers, not printed in the book.
EDITORIAL_RE = re.compile(
    r"^(?:Running head:|\[|Title page\.|No page number printed|Page ends here"
    r"|Digital cover sheet|Binding|Inside front board|Flyleaf|Blank )"
)
# PDF pages that hold only editorial descriptions (cover, binding, blank leaves).
NON_BOOK_PAGES = {1, 2, 3, 4, 5, 258, 259, 260, 261}
# A topic line: short, one sentence, ends in a full stop (optionally after
# footnote markers), e.g. "Um Vørtur (*Verrucæ*)." or "Børn líflítil."
TOPIC_LINE_RE = re.compile(r"^(?!\*\*|>|\||- |\[).{3,110}\.(?:\s*(?:\\\*)+\))?$")


def die(message):
    sys.exit(f"extract_laekningabok: {message}")


def source_id(key):
    """Keep existing identifiers when a source s form is restored."""
    return str(uuid.uuid5(NAMESPACE, search_text(key)))


def warn(message):
    print(f"note: {message}", file=sys.stderr)


def page_number(label):
    """'193' -> 193; '[1]' -> 1; roman or bracketed roman front-matter labels -> None."""
    if label is None:
        return None
    m = re.fullmatch(r"\[?(\d+)\]?", label)
    return int(m.group(1)) if m else None


def block(kind, text, page):
    return {"type": kind, "text": text, "printed_page": page["number"],
            "printed_page_label": page["label"], "pdf_page": page["pdf"]}


def parse():
    lines = TRANSCRIPTION.read_text(encoding="utf-8").split("\n")
    first = next((i for i, l in enumerate(lines) if PAGE_RE.match(l)), None)
    if first is None:
        die("no page headings found")

    units, page, current = [], None, None
    chapter, topic = None, None
    consumed = []  # every non-blank, non-page-heading line, for the round-trip check

    def start(kind, **fields):
        nonlocal current
        if page is None:
            die(f"{kind} before any page heading")
        current = {"kind": kind, "chapter": chapter, "section_label": None, "section_printed": None,
                   "recipe_number": None, "heading": None, "topic_title": None, "topic_start": False,
                   "page": page, "blocks": []}
        current.update(fields)
        units.append(current)
        return current

    for lineno, line in enumerate(lines[first:], first + 1):
        if not line.strip():
            continue
        if m := PAGE_RE.match(line):
            label = m.group("label")
            page = {"label": label, "number": page_number(label), "pdf": int(m.group("pdf"))}
            continue
        if page["pdf"] in NON_BOOK_PAGES:
            continue  # descriptions of the cover, binding and blank leaves; not part of the book
        consumed.append(line)
        if EDITORIAL_RE.match(line):
            if current is None:
                start("front_matter")
            current["blocks"].append(block("editorial", line, page))
            continue

        if m := CHAPTER_RE.match(line):
            chapter, topic = m.group(1), None
            start("chapter_intro", heading=line[3:])
            current["blocks"].append(block("heading", line, page))
            continue
        if search_text(line) in BACK_MATTER:
            chapter, topic = None, None
            start(BACK_MATTER[search_text(line)], heading=line[3:])
            current["blocks"].append(block("heading", line, page))
            continue
        if m := SECTION_RE.match(line):
            if chapter is None:
                die(f"line {lineno}: § outside a chapter")
            start("section", section_label=line[4:], section_printed=int(m.group(1)), topic_title=topic)
            current["blocks"].append(block("heading", line, page))
            continue
        if current is not None and current["kind"] in ("recipe_list", "recipe") and (m := RECIPE_RE.match(line)):
            start("recipe", recipe_number=int(m.group(1)), heading=line[4:])
            current["blocks"].append(block("heading", line, page))
            continue
        if current is not None and current["kind"] == "index" and (m := INDEX_LETTER_RE.match(line)):
            if current["blocks"] and any(b["type"] != "heading" for b in current["blocks"]):
                start("index", heading=m.group(1))
            else:
                current["heading"] = m.group(1)
            current["blocks"].append(block("heading", line, page))
            continue

        if current is None:
            start("front_matter")
        elif current["kind"] == "front_matter" and line.startswith("## "):
            start("front_matter", heading=line[3:])  # the preface, "Heidrudu landsmenn!"

        if line.startswith("#"):
            kind = "heading"
        elif line.startswith(">"):
            kind = "footnote"
        elif line.startswith("|"):
            kind = "table"
        elif line.startswith("- "):
            kind = "list_item"
        else:
            kind = "paragraph"

        # Chapter title lines right after "## N. Kapítuli."
        if current["kind"] == "chapter_intro" and kind in ("paragraph", "heading") and current["heading"] and "title" not in current:
            current["title"] = re.sub(r"^#+ ", "", line)
            kind = "title"
        # A § whose first block is a short one-sentence line opens a topic.
        elif current["kind"] == "section" and len(current["blocks"]) == 1 and (
                (kind == "heading" and line.startswith("### ")) or (kind == "paragraph" and TOPIC_LINE_RE.match(line))):
            topic = re.sub(r"^#+ ", "", line)
            current["topic_title"], current["topic_start"] = topic, True
            kind = "title"
        current["blocks"].append(block(kind, line, page))

    return units, consumed


# Italic spans in a register line; "\\*" is an escaped asterisk (a footnote marker), not italics.
ITALIC_RE = re.compile(r"(?<!\\)\*")
SEE_RE = re.compile(r"(?:^|,)\s*[sſ]já\s+(?P<target>[^.,]+)\.?\s*$")


def register_plants(units):
    """Split each list item of the plant register into name, Latin and "sjá" parts.

    'Hvønn, Brjósthvønn, Erkihvønn, (*Angelica archangelica*).' ->
    name 'Hvønn', name_text 'Hvønn, Brjósthvønn, Erkihvønn', latin_text '*Angelica archangelica*'.
    Slices are taken from the printed line, so misprints such as 'Alcine' are kept.
    """
    register = [u for u in units if u["kind"] == "plant_register"]
    if len(register) != 1:
        die(f"expected one plant register, found {len(register)}")
    plants = []
    for b in register[0]["blocks"]:
        if b["type"] != "list_item":
            continue
        entry = b["text"][2:]
        stars = [m.start() for m in ITALIC_RE.finditer(entry)]
        if len(stars) % 2:
            die(f"unbalanced italics in register line: {entry}")
        see = SEE_RE.search(entry)
        latin = entry[stars[0]:stars[-1] + 1] if stars else None
        cut = min(x for x in (stars[0] if stars else None, see.start() if see else None) if x is not None) \
            if (stars or see) else die(f"register line has neither Latin nor 'sjá': {entry}")
        name_text = entry[:cut].rstrip(" ,(")
        name = re.split(r",| eda ", name_text)[0].strip()
        if not name:
            die(f"register line without a name: {entry}")
        plants.append({"name": name, "name_text": name_text, "latin_text": latin,
                       "see_target": see.group("target").strip() if see else None,
                       "entry_text": entry, "page": b["printed_page"], "pdf": b["pdf_page"],
                       "id": source_id(f"register_plant:{name}")})
    if len({p["name"] for p in plants}) != len(plants):
        die("duplicate names in the plant register")
    return plants


def sql(value):
    if value is None:
        return "NULL"
    if isinstance(value, bool):
        return "1" if value else "0"
    if isinstance(value, int):
        return str(value)
    return "'" + str(value).replace("'", "''") + "'"


def main():
    annotations = load_annotations(ROOT)
    if not TRANSCRIPTION.is_file():
        die(f"missing source {TRANSCRIPTION}; restore the text parts listed in this book's book.json")
    units, consumed = parse()

    # Round trip: the blocks reproduce every book line, in order, exactly once.
    if [b["text"] for u in units for b in u["blocks"]] != consumed:
        die("blocks do not reproduce the source lines in order")

    # Logical § numbers. The book skips §. 162 and misprints §. 287 as "237";
    # a printed number that does not advance is taken as the next number.
    previous = 0
    for u in units:
        if u["kind"] != "section":
            continue
        n = u["section_printed"]
        if n <= previous:
            warn(f"printed {u['section_label']} after §{previous}: numbered {previous + 1}")
            n = previous + 1
        elif n != previous + 1:
            warn(f"§ numbering jumps from {previous} to {n} (no §{previous + 1} printed)")
        u["section_number"] = previous = n

    for seq, u in enumerate(units, 1):
        u["sequence"] = seq
        if u["kind"] == "section":
            key = f"section:{u['section_number']}"
        elif u["kind"] == "recipe":
            key = f"recipe:{u['recipe_number']}"
        else:
            key = f"{u['kind']}:{u['heading']}:{u['page']['pdf']}"
        u["id"] = source_id(key)
        if not u["blocks"]:
            die(f"empty unit {key}")
    if len({u["id"] for u in units}) != len(units):
        die("duplicate unit ids")
    recipes = [u["recipe_number"] for u in units if u["kind"] == "recipe"]
    if recipes != list(range(1, len(recipes) + 1)):
        die(f"recipe numbers not contiguous: {recipes}")

    plants = register_plants(units)

    out = sys.stdout
    out.write("-- Generated by tools/extract_laekningabok.py from corpus/books/laekningabok/transcription/complete.md.\n")
    out.write("-- Do not edit by hand; fix the transcription and regenerate.\n")
    out.write("-- Editorial IDs refer to corpus/books/laekningabok/reference/transcription-annotations.json; retain that registry with this structural export.\n")
    out.write("BEGIN;\n")
    for u in units:
        annotate_block_list(u['blocks'], annotations, 'laekningabok')
        content = json.dumps({"blocks": u["blocks"]}, ensure_ascii=False)
        values = (u["id"], u["sequence"], u["kind"], u["chapter"], u.get("section_number"), u["section_label"],
                  u["recipe_number"], u["heading"], u.get("title"), u["topic_title"], u["topic_start"],
                  u["page"]["label"], u["page"]["number"], u["page"]["pdf"], content)
        out.write(
            "INSERT INTO laekningabok_sections (id, sequence, kind, chapter, section_number, section_label, "
            "recipe_number, heading, chapter_title, topic_title, topic_start, printed_page_label, "
            "printed_page_number, pdf_page, section_content) VALUES ("
            + ", ".join(sql(v) for v in values) + ");\n")
    for seq, p in enumerate(plants, 1):
        values = (p["id"], seq, p["name"], p["name_text"], p["latin_text"], p["see_target"],
                  p["entry_text"], p["page"], p["pdf"])
        out.write(
            "INSERT INTO laekningabok_plants (id, sequence, name, name_text, latin_text, see_target, "
            "entry_text, printed_page_number, pdf_page) VALUES ("
            + ", ".join(sql(v) for v in values) + ");\n")
    out.write("COMMIT;\n")

    counts = {}
    for u in units:
        counts[u["kind"]] = counts.get(u["kind"], 0) + 1
    topics = sum(1 for u in units if u["topic_start"])
    warn(", ".join(f"{k} {v}" for k, v in counts.items()) + f"; {topics} topics; {len(plants)} register plants")


if __name__ == "__main__":
    main()
