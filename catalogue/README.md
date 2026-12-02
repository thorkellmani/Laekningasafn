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
- The limited kind of evidence: `description`, `named_complaint` or `question_prompt`.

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

The current catalogue contains **494 concepts, 1,026 evidence records and 792 qualified associations**. The completed inherited-candidate review above is a historical milestone, not the current total.

The first fresh pass read all **41 previously uncited sections in Lækningabók chapter I**, measured against revision `3859cab`, plus a targeted reread of §55 to resolve §56's gland reference. It added **20 concepts, 65 citations and 49 associations**. This is a bounded gap pass, not a complete rereview of every childhood section or either entire book. Existing citations do not imply exhaustive extraction of their sections. That first pass did not cover later chapters or Grasnytjar; the chapter-II continuation is recorded below.

At the first milestone, the source-review ledger recorded 42 units: 20 with no additions, 16 with additions and six with explicit deferrals. Absence from the ledger makes no fresh-review claim. The `review_scope` identifies the bounded pass; `review_status` is not user approval or a medical confidence score. `reviewed_with_deferrals` means the source was read but a meaning or subject link remains held back, as described in `notes`. The JSON arrays in `evidence_ids` and `association_ids` list the evidence referenced and relationships added by that pass for the unit. Evidence IDs may be reused from an earlier extraction; they are not necessarily new citations. The same records appear in the database's `source_reviews` table.

Sixteen new citations have **no ailment association**. Examples include the unexplained adult fainting case in the §31 editorial note, sour-milk/stomach observations without an invented modern diagnosis, and curdled milk in induced vomit. Likewise, worms seen only after stool stood for days are not relabeled as worms observed passing from a patient. The latter has its own literal observation concept, separate from `visible_worms`, whose existing label denotes worms passing up or down.

The additional source concepts also distinguish inability to rise from inability both to stand and walk; loud sounds from specifically vocal sounds; difficulty taking milk from inability to take all nourishment; spots, coating and crust in the mouth; and procedure-specific blood observations from spontaneous external findings. These distinctions follow the passages, not requirements of the game. A symptom label alone is insufficient for display: retain the evidence context and any relationship qualifications.

Deferrals include the unnormalized names *mænusótt/opistothonus*, *galinskapur* and *bruna-tennur/átu*, the disputed older *Køfnunar-hósti* grouping, and cases without a safely identified ailment subject. Nothing in this pass resolves those terms to modern diagnoses or substitutes an inferred manifestation for the source wording.

### Chapter II continuation

The next pass read **all 38 chapter-II sections (§70–107)**, including sections with inherited citations. It added **14 concepts, 48 citations and 24 relationships**, with 38 additional source-review records. Of these records, 16 have no additions, 15 have additions, and seven retain explicit deferrals. That milestone brought fresh extraction to 80 reviewed source units: the earlier 42 plus these 38. At that milestone, Grasnytjar and the remaining chapter-I sections were outside the fresh-review claim; later passes below complete them.

Two new relationships reuse existing descriptive citations that were excluded under their former candidate subjects. In §82 the clotting description is now attached to the body passage's irregular-discharge subject, rather than its stopped-flow heading. In §85 severe weakness after bleeding is attached to the governing excessive-flow complaint, rather than a self-link from “weakness after blood loss.” The original 506-candidate audit remains a historical migration record; these new, differently anchored pairs do not retrospectively approve the rejected pairs.

New distinctions include menstrual-associated pain without assuming current bleeding; blood-spitting without assuming a respiratory or vomit origin; slow versus weak versus irregular pulse; possible postpartum swelling as a proposed cause rather than a consequence of stopped flow; and suppuration without claiming visibly expelled pus. The §97 comparison has a third subject—uterine lesions—which does not inherit either historical white-discharge subtype. Negative descriptions of odor/corrosiveness in the benign form are not turned into positive signs.

Bloodletting-attributed weakness and poor digestion (§72), the symptomatic-period observations (§75), humor-classified complexion/pulse descriptions (§81), and generic fainting advice (§86) remain contextual evidence without a newly invented disease label. Ordinary first/final menstruation and normal postpartum flow are not automatically treated as disease. The literal **grann-leitar** alternative in §104 and the mental/anatomical terms identified in the ledger remain unresolved where noted; they were not silently translated into green coloration, thinness, depression or modern diagnoses.

### Chapter III, §108–146

This pass read **all 39 sections from §108 through §146**, covering the rectal/nasal bleeding, Qvefsótt, lung/chest, Tak and throat topics. It added **46 concepts, 93 citations and 93 qualified relationships**. The ledger adds 18 records with additions, 14 with no additions, and seven with explicit deferrals. That pass brought the fresh-review ledger to 119 distinct source units. That pass ends at §146; the continuation below completes chapter III.

The index contains both broad concepts and finer directly supported observations; these are not mutually exclusive groups or a finished taxonomy. A new dry-cough entry can coexist with an inherited general cough citation. This pass does not normalize the game's manifestation or animation tables.

New distinctions include a **felt** hard object in the rectum rather than an actual object; mucus-admixed rectal blood rather than necessarily blood mixed with stool; head heaviness rather than assumed headache; and the historical **Óráð** state rather than a claim that the patient spoke confused remarks. Pulse strength, wavering feel, differences between arms and inability to feel a pulse are qualitative or palpated observations, not measured blood pressure, inferred rate irregularity or proof of cardiac arrest.

Back-only and affected-side-only lying tolerance belong to different described contexts; neither becomes a universal posture or an animation instruction. Increasing urine/output and changing expectoration remain trends, not necessarily excessive volumes. The lung/chest-collection descriptions retain the §128 editorial warning that the origin may be below the diaphragm. Reported odor has no invented breath/skin route; facial heat has no invented redness; unspecified facial color change has no chosen hue. Pus color alternatives and differences between thin and thick output preserve their stages and conditions.

The §138 editorial proposal **Flugtak-sótt** is kept separate from the author's narrower Tak discussion. Instrumental throat drainage, prescribed shouting/riding/steam inhalation, intentional plaster blistering and postmortem coloration are not made spontaneous live-patient manifestations. In §145 the airway-obstruction note belongs to the preceding severe throat discussion, not to the adjacent gold-ring treatment story.

Deferrals include older **sina-teygjur**, **qvidar**, **sóttarsnertur/kølda**, **hvøss** eyes, anatomical **brínguteinar**, and the diagnostic meaning of historical labels such as **sullahús** and **Flugtak-sótt**. The literal observations are preserved where justified, without filling those gaps with modern diagnoses, a parasite species, a particular bone or production artwork.

### Chapter III, §147–216

The continuation read **69 sections (§147–216; no §162 is printed)** and adds **46 concepts, 102 citations and 97 qualified relationships**. All 108 main sections of chapter III have now been read for this extraction pass; this is extraction from the existing transcription, not a new transcription or an approval of every interpretation. At that milestone the ledger covered 188 main sections across chapters I–III; the subsequent passes below complete the indexed coverage.

Direct additions include hard-only wound edges, difficulty evacuating stool and hand assistance, rectal pressure and blood/pus admixture, transient warning symptoms, passive limb drop on lifting, source-defined distributions of paralysis, difficulty using fingers for small tasks, and changing stool/pulse/awareness findings. These are observations explicitly in the text; they do not create gameplay animations, examination mechanics or a modern diagnosis.

Material and scope distinctions remain explicit: yellow nails (§201) are evidence-only because the source warns that yellow appearance alone does not establish Gula. White urine sediment is not whiteness of the entire urine sample. Staining sweat has an unspecified stain color. Complete disappearance of yellow color is not automatically recovery. Eye soreness does not assert intraocular pain; felt coldness does not establish cold skin on touch. A perceived narrow-tube passage does not establish a stone passing. The late soft-center/hard-rim swelling remains a conditional finding, not a proved stone or abscess.

Some observations have no new ailment link, including a separate calf-ulcer example, thin/weak hospital patients of unspecified diagnosis, nonspecific stomach contractions/upward fluid, ear pain without a redundant self-profile, and convalescent weak limbs. Existing entries and transcribed wording are preserved. Older words and causal claims noted as deferred remain in context rather than being silently mapped to speech, a temperature measurement, a modern stroke subtype or a new anatomy model.

### Remaining Lækningabók extraction completed

Chapter IV (§217–272) adds **36 concepts, 61 citations and 57 qualified links** across all 56 sections. Chapters V–X (§273–320) add **26 concepts, 76 citations and nine links** across 48 sections. The remaining 27 chapter-I sections add **15 concepts, 27 citations and 25 links**. These are additions to the existing transcription-based index; no source text or earlier catalogue record was rewritten.

All **319 numbered sections** and **70 other indexed units** now have extraction-ledger records. Titles, registers and recipe lists generally add no descriptive findings. One incidental preface report of sight loss (PDF 10, printed VI) is explicitly deferred because the current symptom-evidence schema requires numeric printed pages. No fabricated Arabic page number was substituted. The review is complete as a bounded extraction pass, with unresolved readings/relationships retained in the ledger; it does not settle all historical meanings or promise that every future useful distinction has been found.

Procedural observations stay procedural: bloodletting-incision blueness, boggy extremity swelling in a contraindication list, emetic-induced nausea/vomiting, cutting urinary pain attributed to Spansflugur, and pain/dryness of deliberately maintained wounds do not become invented disease profiles. Bitter mouth taste, bad-tasting food, unspecified bad-tasting output and alternating stool consistency retain their different contexts. Historical watnsspýtingur is preserved literally without deciding the fluid's origin or route.

**Diagnostic questions are `question_prompt` evidence.** They document an observation the author asks about, not a positive finding in an actual patient. Examples include an infant arching backward, placing fingers in the mouth, marked chest movement, nasal mucus, and a yellow film on cooled blood. They may support a catalogue concept, but are rejected as evidence for an ailment association. Neutral questions about pulse, appetite or sleep do not establish a particular abnormality.

### Grasnytjar extraction completed

All **216 indexed units** (190 numbered entries, unnumbered Sína and 25 printed cross-references) were inspected for additional patient observations. This pass adds **11 concepts, 46 citations and one qualified relationship**. Named remedy indications remain name-only evidence. Plant odor, dye colors, food taste and descriptions of soil or healthy livestock are not reassigned to patients.

New observations include reported tannkul and dimmer vision after berries, wounds that do not heal, contact cuts/bleeding, induced blisters, near-blindness after an eye application, dietary bowel effects, and animal-specific cough, jaw swelling and inability to rise. Moldy-feed-associated rattling is qualified as a historical livestock claim. Existing holds-veiki and trøll-ridinn relationships are preserved, without endorsing historical causes, supernatural explanations or remedy efficacy.

The afterword (PDF 247–253) adds **six concepts and six citations**, with no new ailment associations: black/clotted blood from a venesection description, salty liquid above the sample, named memory loss and excessive sleep, and mouth warmth/production of hráki and mucus attributed to chewing certain herbs. The blood description crosses PDF 251–252, printed 136–137 [sic]; sample properties are not spontaneous bleeding or general skin findings. Afterword citations have blank entry locators because that text is outside the plant-entry index; no fictional entry was created. Supplementary coverage and pitfalls are documented in the book's index guide.

The final ledger contains **605 distinct indexed units**, with explicit no-addition and deferred records. These are extraction decisions, not user approval of a modern taxonomy. The afterword's page-level citations are additional to that indexed-unit total.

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
