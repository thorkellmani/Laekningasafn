# Source-backed symptom index

A reusable editorial index of symptoms, complaints and signs explicitly attested in the transcribed books. It can support a historical lookup site or other consumers. It does not contain patient behavior, animations, fallback rules or fictional interpretations.

## Two tables

| File | Meaning |
| --- | --- |
| [symptoms.csv](symptoms.csv) | One stable `symptom_id` and normalized Icelandic `label` per supported concept |
| [symptom_evidence.csv](symptom_evidence.csv) | Exact passages and page-level source references supporting those concepts |

The initial index has **274 concepts and 502 distinct evidence records**. Four repeated source annotations were deduplicated during import. Every included concept has at least one direct source occurrence. The game-authored `redness_after_scratching` entry was excluded because it has no direct source link.

Labels are editorial normalization, **not quotations**. The `exact_excerpt` field preserves the literal evidence, while `source_context` preserves its surrounding source block. Historical wording, printing mistakes and source numbering remain unchanged in the transcription.

## Admission rule

Only add a concept when a passage directly supports it. Every evidence record must identify:

- The book and transcription file.
- The printed page and PDF page.
- The source section or plant-entry locator where available.
- An exact excerpt and its source context.
- The limited kind of evidence: `description` or `named_complaint`.

A `named_complaint` occurrence proves only that the complaint is named there, often in a remedy list. It does not establish a fuller symptom profile, remedy efficacy, or any neighboring complaint as an associated symptom. A description also retains its historical context; it is not automatically a modern diagnosis.

Do not add a symptom solely because it would be medically plausible, useful to a game, implied by a proposed behavior, or adjacent to another term in a list. Do not replace an observable source statement with an inferred internal condition. Broader interpretations need their own explicitly separated work.

## Editing and verification

Edit labels and source evidence here without changing the historical text. Preserve IDs when correcting a label. Add or update citations alongside the concept, then run:

```sh
python3 tools/validate_catalogue.py
```

The validator rejects undefined references, unsupported evidence kinds, missing backing passages and incorrect page locations. It checks that both the exact excerpt and its source context occur on the stated transcribed PDF page, whose heading attests the printed page. It cannot decide whether an interpretation is semantically justified; that still requires reading the passage.

`section_number` and `entry_number` are logical locators. `printed_section_label` and `printed_entry_label` preserve printed labels, including source numbering mistakes. Do not silently substitute a corrected section number for what the page prints.

## Provenance and scope

The initial entries were extracted from the source-cited portion of the St Vincent's Snow Patrol research database. Only source-supported definitions and exact textual evidence were imported. No ailment-to-manifestation relationships, authored responses, material-display simplifications or animation decisions were copied.

The CSV index is maintained independently of the game. The game retains its consumer/import data and its own authored-only concepts. Book-specific reading decisions remain in each `books/<book>/transcription/README.md` and the linked reference files. Source corrections belong in those text parts first; update affected citations afterward.

These editorial annotations are covered by the repository's CC0 dedication. Source editions and digitization credits are documented in the book guides.

## SQLite publication

The same terms and evidence are included with the book text in [data/transcription-depot.sqlite3](../data/transcription-depot.sqlite3). The `symptom_sources` view provides a joined lookup. The CSVs are the editable annotation source; the database is regenerated with `python3 tools/build_database.py`, and checked with `python3 tools/build_database.py --check`.
