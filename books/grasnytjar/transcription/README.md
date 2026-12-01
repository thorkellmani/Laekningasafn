# Grasnytjar transcription: editing guide

This folder is the editable transcription of **Grasnytjar (1783)**. Read this guide before changing a word. The [book overview](../README.md) contains edition, source and license information.

## Editable text and reading copy

| Editable part | Coverage |
| --- | --- |
| [front-matter.md](front-matter.md) | PDF 1–15: library cover, binding, title and preface |
| [plant-entries.md](plant-entries.md) | Printed 1–231 / PDF 16–246: 190 numbered plant entries and source cross-references |
| [eftirmali.md](eftirmali.md) | PDF 247–253: afterword and groups of herbal properties |
| [indexes.md](indexes.md) | Unnumbered PDF 254–295: Icelandic, Latin and subject registers |
| [end-matter.md](end-matter.md) | Unnumbered PDF 296–305: closing letters, blank leaves and binding |

[complete.md](complete.md) is generated from those parts in the order recorded in [book.json](../book.json). Edit the parts, then run `python3 tools/build_transcriptions.py` from the repository root. Do not edit the generated complete text independently. The book has plant entries rather than numbered chapters; no chapter divisions have been invented.

## Decisions to preserve

- Preserve historical spelling, wording, accents, botanical-name variants and clean printed errors. Do not silently modernize, translate or repair them.
- Render long s as ordinary s. Join simple word divisions at line breaks, retaining real compound hyphens.
- Omit catchwords, printer signatures and decorative ornaments. Distinguish printed text from handwriting, damage, show-through and later library material.
- Preserve literal Roman entry numerals, including duplicates and mistakes. A source numeral is not a reliable unique entry identity.
- Cite printed pages first and PDF pages second. The main-text page offset does not apply to unnumbered registers or closing pages.
- Use the scan to decide literal spelling. Registers and Latin references help identify a word but do not authorize replacing its printed form.
- Keep uncertain meaning separate from unreadable lettering. A strange historical term can be legible without its interpretation being established.

## Detailed decisions and evidence

The full [character glossary](../reference/character-glossary.md) records letter forms, comparison crops, layout rules, worked examples and dated user rulings. Its [source images](../reference/glossary-images/) are evidence, not decorative illustrations. The [Latin cross-reference table](../reference/latin-crossreferences.csv) preserves all 306 register rows and separates printed references from analytical identifications.

In particular, preserve the established **B/V heading distinction**, **Yfiar/Ýfiar** readings (modern Ýfjar; f+i, not long-s+l), and source-confirmed distinctions among k, x, f, r, joined ll and historical accents. The glossary records later corrections to earlier readings; compare the actual images instead of treating repeated typed text as independent confirmation.

## Known pitfalls

- Some Roman heading numbers are duplicated or wrong; preserve them rather than renumbering the source.
- The Latin register includes printed spelling differences and wrong cross-references. The cross-reference CSV explains probable intended links without changing historical text. Blank `idem` references inherit an earlier number for analysis only.
- The 69 differences originally found in the Latin-register comparison included both transcription errors and genuine source differences. Do not treat the whole difference list as corrections to apply.
- Provisional lexical interpretations and unverified letter forms remain explicitly provisional in the glossary. Do not convert a possible meaning into a verified transcription decision.
- Earlier editorial text may mention retired review filenames. These describe historical working records, now recoverable through Git history; use the current glossary and source images for active reading decisions.
- A completed review does not prove every word correct. The recorded 2026-11-16 full pass is provenance, not a substitute for checking a disputed reading against the scan.

## Correction workflow

1. Open the [PDF](../source/Grasnytjar.pdf) at the cited printed/PDF location.
2. Compare the glyph with same-typeface examples in the glossary and repeated occurrences. For plant names, also compare the Latin heading and both name registers.
3. Correct the editable part only when the scan supports it. Record a new general rule or resolved difficult reading in the glossary, with source location and evidence.
4. Rebuild and check: `python3 tools/build_transcriptions.py` followed by `python3 tools/build_transcriptions.py --check`.

Modern plant taxonomy, ailment mappings, fictional remedies and game manifestations belong outside this transcription.

Source-backed terms may be indexed separately in [catalogue/](../../../catalogue/README.md), with exact passages and page references. A useful interpretation without direct backing is not eligible for that index.

## Structured source indexes

The [book indexes](../indexes/README.md) expose the reviewed text as searchable entries, names and cited historical occurrences. Generated indexes must be rebuilt after relevant text corrections. Their guide distinguishes literal wording from abbreviation expansion and logical numbering; it also lists the source-only validation rules.
