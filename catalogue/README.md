# Source-backed symptom index

A reusable editorial index of symptoms, complaints and signs explicitly attested in the transcribed books. It can support a historical lookup site or other consumers. It contains no authored patient responses, animation mappings, fallback rules or fictional interpretations. Directly described movements and sounds are indexed as source observations, not production assets.

## Terms, evidence and reviewed associations

| File | Meaning |
| --- | --- |
| [symptoms.csv](symptoms.csv) | One stable `symptom_id` and normalized Icelandic `label` per supported concept |
| [symptom_evidence.csv](symptom_evidence.csv) | Exact passages and page-level source references supporting those concepts |
| [source_review.csv](source_review.csv) | Bounded fresh-extraction coverage, additions and explicit deferrals by source unit |
| [ailment_symptoms.csv](ailment_symptoms.csv) | Individually reviewed links between a historical ailment occurrence and symptom evidence, retaining exact scope/qualification quotes |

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

The review of the **506 inherited association candidates** is complete for that candidate set. This is not a claim that every possible relationship in either book has been extracted.

| Disposition | Count |
| --- | ---: |
| Supported descriptive associations published | 437 |
| Named-complaint occurrences retained as term evidence only | 62 |
| Additional candidates excluded after contextual review | 7 |

The 437 associations include the five previously published entries; **432 were added**. There are 433 from Lækningabók and four from Grasnytjar. Six additional historical-name occurrences were cited at the actual descriptive passages, rather than pointing to a distant register or unrelated occurrence of the same name.

Each row references a historical-name attestation and a descriptive symptom-evidence record. `qualification_summary` is an editorial English summary; `qualification_excerpt` is an exact source span. Preserve both, together with the evidence's `source_context`, when displaying a relationship. The longer quotes intentionally retain alternatives, conditional treatment settings, severity, timing and historical uncertainty. A finding is not automatically present in every patient with the named complaint.

`review_basis` describes the citation structure, not a medical confidence score:

| Basis | Meaning |
| --- | --- |
| `heading_context` | Source heading governs the passage, within the same book, chapter and uninterrupted topic |
| `same_unit` | Named condition and finding are explicitly connected within one indexed source unit |
| `explicit_context` | A nearby cross-unit connection was reviewed, such as an editorial continuation, explicit comparison or subtype reference |

`context_unit_ids` is a JSON array of source-unit IDs. It includes the ailment occurrence and symptom unit, plus intermediate context where needed. Resolve Lækningabók IDs against `laekningabok_sections`, Grasnytjar IDs against `plants`; their `section_content.blocks` retain the full text, block kinds and individual page locations. Read these units before shortening a relationship for display. The SQL view exposes the basis and context IDs as well as both citations. Its compatibility column `ailment_heading` contains the cited ailment passage, which may be a mention rather than a heading; `ailment_basis` distinguishes them.

The checks verify page evidence, references and context structure. They do not establish meaning by co-occurrence: semantic admission requires reading the actual passage. Editorial notes are kept separate from the body topic. For example, Barka-hósti's tentative editorial identification begins in §45 and continues in §46; the Fransós note begins in §103 and continues in §105, alongside an unrelated Júngfrúr-gulu body passage. Those findings were not assigned to the intervening headings. The §128 editorial warning that purulent expectoration may originate below the diaphragm also remains available in the context unit.

The additional exclusions were:

| Passage | Candidate | Reason |
| --- | --- | --- |
| Lækningabók §77 | Irregular menses → irregular menses | Names the complaint without a separate descriptive finding |
| §78 | Tíðateppa → absent menses | Names tídateppa without separately describing absent flow |
| §82 | Tíðateppa → clotted menses | Passage describes irregular discharge; attaching it to stopped flow obscures the subject |
| §85 | Weakness after blood loss → weakness | Repeats the named complaint without a separate descriptive relationship |
| §187 | Kláði → itching | Names the complaint and proposed causes without separately describing itching |
| §195 | Flatlús → pubic lice | Remedy instruction naming the target, without a separate descriptive relationship |
| Grasnytjar, holds-veiki passage | Ill melting → poor digestion | The observation belongs to people with holds-veiki, not a separate poor-digestion disease profile |

The source evidence remains searchable even where a relationship was excluded. Historical physiological explanations and treatment claims remain attributed source text, not established modern causes or efficacy claims. No modern ailment grouping or gameplay manifestation has been imported.

## Fresh extraction beyond the inherited candidates

The current catalogue contains **294 concepts, 567 evidence records and 486 qualified associations**. The completed inherited-candidate review above is a historical milestone, not the current total.

The first fresh pass read all **41 previously uncited sections in Lækningabók chapter I**, measured against revision `3859cab`, plus a targeted reread of §55 to resolve §56's gland reference. It added **20 concepts, 65 citations and 49 associations**. This is a bounded gap pass, not a complete rereview of every childhood section or either entire book. Existing citations do not imply exhaustive extraction of their sections. Later chapters and Grasnytjar remain outside this fresh pass.

The source-review ledger records 42 units: 20 with no additions, 16 with additions and six with explicit deferrals. Absence from the ledger makes no fresh-review claim. The `review_scope` identifies the bounded pass; `review_status` is not user approval or a medical confidence score. `reviewed_with_deferrals` means the source was read but a meaning or subject link remains held back, as described in `notes`. The JSON arrays in `evidence_ids` and `association_ids` list this pass's additions for that unit. The same records appear in the database's `source_reviews` table.

Sixteen new citations have **no ailment association**. Examples include the unexplained adult fainting case in the §31 editorial note, sour-milk/stomach observations without an invented modern diagnosis, and curdled milk in induced vomit. Likewise, worms seen only after stool stood for days are not relabeled as worms observed passing from a patient. The latter has its own literal observation concept, separate from `visible_worms`, whose existing label denotes worms passing up or down.

The additional source concepts also distinguish inability to rise from inability both to stand and walk; loud sounds from specifically vocal sounds; difficulty taking milk from inability to take all nourishment; spots, coating and crust in the mouth; and procedure-specific blood observations from spontaneous external findings. These distinctions follow the passages, not requirements of the game. A symptom label alone is insufficient for display: retain the evidence context and any relationship qualifications.

Deferrals include the unnormalized names *mænusótt/opistothonus*, *galinskapur* and *bruna-tennur/átu*, the disputed older *Køfnunar-hósti* grouping, and cases without a safely identified ailment subject. Nothing in this pass resolves those terms to modern diagnoses or substitutes an inferred manifestation for the source wording.

## Editing and verification

Edit labels and source evidence here without changing the historical text. Preserve IDs when correcting a label. Add or update citations alongside the concept, then run:

```sh
python3 tools/validate_catalogue.py
python3 tools/test_catalogue.py
```

The validator rejects undefined references, unsupported evidence kinds, missing backing passages and incorrect page locations. It checks that both the exact excerpt and its source context occur on the stated transcribed PDF page, whose heading attests the printed page. It cannot decide whether an interpretation is semantically justified; that still requires reading the passage.

`section_number` and `entry_number` are logical locators. `printed_section_label` and `printed_entry_label` preserve printed labels, including source numbering mistakes. Do not silently substitute a corrected section number for what the page prints.

## Provenance and scope

The initial entries were extracted from the source-cited portion of the St Vincent's Snow Patrol research database. Only source-supported definitions and exact textual evidence were imported. No ailment-to-manifestation relationships, authored responses, material-display simplifications or animation decisions were copied.

The CSV index is maintained independently of the game. The game retains its consumer/import data and its own authored-only concepts. Book-specific reading decisions remain in each `books/<book>/transcription/README.md` and the linked reference files. Source corrections belong in those text parts first; update affected citations afterward.

These editorial annotations are covered by the repository's CC0 dedication. Source editions and digitization credits are documented in the book guides.

## SQLite publication

The same terms and evidence are included with the book text in [data/transcription-depot.sqlite3](../data/transcription-depot.sqlite3). The `symptom_sources` view provides a joined term lookup; `ailment_symptom_sources` includes the reviewed relationships and their qualifications. The CSVs are the editable annotation source; the database is regenerated with `python3 tools/build_database.py`, and checked with `python3 tools/build_database.py --check`.
