# Source-backed symptom index

A reusable editorial index of symptoms, complaints and signs explicitly attested in the transcribed books. It can support a historical lookup site or other consumers. It does not contain patient behavior, animations, fallback rules or fictional interpretations.

## Terms, evidence and reviewed associations

| File | Meaning |
| --- | --- |
| [symptoms.csv](symptoms.csv) | One stable `symptom_id` and normalized Icelandic `label` per supported concept |
| [symptom_evidence.csv](symptom_evidence.csv) | Exact passages and page-level source references supporting those concepts |
| [ailment_symptoms.csv](ailment_symptoms.csv) | Individually reviewed links between a historical ailment heading and symptom evidence, retaining exact scope/qualification quotes |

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

## Reviewed associations

The initial set contains **five reviewed associations** from Lækningabók: four under the historical *Qvefsótt* topic and one conditional ear-discharge passage under *Hlustarverk*. This is an initial reviewed subset, not a complete disease profile or a completed review of the source-linked candidates.

The *Qvefsótt* heading is in **§117**; the symptom descriptions are in **§118–119**. The earache entry is in **§185**, and the discharge passage belongs to its editorial footnote discussing creatures entering the ear. These distinctions are retained rather than flattening the entries into universal findings.

Each row references an existing historical-name attestation and an existing descriptive symptom-evidence record. `qualification_summary` is an editorial English summary; `qualification_excerpt` is an exact source span. Preserve both when displaying or exporting a relationship. A named complaint in a remedy list does not qualify as descriptive association evidence.

The current admission checks require a source-backed governing heading, matching book/topic/chapter, no intervening topic heading, an actual cited source block in the stated section, and a qualification quote within that block. These checks cannot prove the semantic relationship by themselves. Each added association still requires reading the full passage, its conditions, alternatives and footnotes; proximity to a heading alone is insufficient.

Ambiguous candidates remain outside the published association table. Shared source text does not justify merging modern ailment concepts, manufacturing a complete clinical profile or assigning gameplay manifestations.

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

The same terms and evidence are included with the book text in [data/transcription-depot.sqlite3](../data/transcription-depot.sqlite3). The `symptom_sources` view provides a joined term lookup; `ailment_symptom_sources` includes the reviewed relationships and their qualifications. The CSVs are the editable annotation source; the database is regenerated with `python3 tools/build_database.py`, and checked with `python3 tools/build_database.py --check`.
