# Lækningabók source indexes

Structured access to the historical text, separate from interpretation for a game or a modern medical system.

| File | Contents | Editing |
| --- | --- | --- |
| [sections.json](sections.json) | 389 units, including 319 numbered sections, ten chapter introductions, 30 recipes, indexes, plant register and errata | Generated from the assembled transcription |
| [plant_register.csv](plant_register.csv) | 51 printed plant-register entries, retaining Latin and `see` wording | Generated from the register |
| [ailment_attestations.csv](ailment_attestations.csv) | 196 exact historical ailment-name occurrences and their citations | Reviewed source annotations |

The database exposes the first two as `laekningabok_sections` and `laekningabok_plants`; this book's raw ailment names appear in `ailment_attestations`.

## Regeneration and source authority

From the repository root:

```sh
python3 tools/build_transcriptions.py
python3 tools/build_indexes.py
python3 tools/build_indexes.py --check
python3 tools/build_database.py
```

The source parser lives in `tools/extract_laekningabok.py`; downstream game importers delegate to it. Generated index files are projections of the editable text, not another transcription to edit. The ailment CSV is separately curated and must retain direct page-level backing.

Ordered JSON blocks preserve their original wording and page. Stable UUIDs are retained for consumer compatibility. The historical namespace strings used for those IDs do not imply game-specific data.

Qualified blocks retain their annotated `text` and add `transcribed_text` plus `editorial_annotation_ids`. Current cases are the two index entries on PDF241 (L-R001/L-R002) and body paragraphs on PDF16/PDF19/PDF119 (L-R003–L-R005); IDs link to the [annotation registry](../reference/transcription-annotations.json). `transcribed_text` omits the editorial label but retains candidate/supplied letters, so publish it with the linked qualifications. The SQLite `editorial_annotations` table contains the complete records; standalone structural SQL needs its companion registry. Blocks without this metadata have no registered annotation, not a guarantee of certainty. See the [shared format](../../../METHODOLOGY.md#machine-readable-editorial-annotations).

## Decisions and pitfalls

- Preserve both logical section order and the printed section label. §162 is missing; logical §287 is printed as 237. The index records that distinction instead of repairing the transcription.
- Recipes are the `kind = recipe` rows, numbered 1–30. Their ingredient wording and apothecary symbols stay literal. No ingredient substitution, modern dosage or remedy efficacy is inferred.
- Index letters, errata and the plant register are source units, not new ailment concepts. Errata remain a separate section and are not silently applied to body text.
- Topic headings carry forward across following sections until a new heading/topic. That is structural navigation, not an assertion that every nearby complaint belongs to the same modern diagnosis.
- Plant-register rows retain their whole `entry_text`, printed names, literal Latin and unresolved `see_target`. No modern taxonomic equivalence is added.
- An ailment attestation records exactly a printed heading or mention. Keep any Latin spelling as printed. The index does not import modernized game labels, ailment merges, patient manifestations or animations.
- Do not infer a disease profile or treatment efficacy from an incidental name or remedy indication. Whole-term, exact-block and page checks are required for added attestations.

The detailed letter forms, half sign, clean misprints and formatting decisions remain in [transcription/README.md](../transcription/README.md) and the linked [book-specific rulings](../reference/glossary-differences.md).

## Reviewed symptom associations

The shared [association catalogue](../../../catalogue/README.md#reviewed-associations) contains 787 reviewed associations from this book. Heading-based, same-unit and explicit cross-unit connections retain their exact evidence and qualifications. Five additional name occurrences anchor descriptive passages directly, including continued Fransós footnotes and the specific childhood chest-illness passage. Notes continuing alongside a new body topic do not inherit that new topic. Historical subtypes, alternatives, severity and temporal sequence are preserved; a shared section alone does not admit an association.

## First fresh extraction pass

The [source-review ledger](../../../catalogue/source_review.csv) records the 41 chapter-I sections lacking symptom citations at revision `3859cab`, plus a targeted §55 context reread: 65 new descriptive citations and 49 relationships. At that first milestone, other already cited sections had not thereby been exhaustively rereviewed and later chapters remained outside the pass. Subsequent bounded passes below complete indexed-unit extraction coverage; they do not certify exhaustive interpretation or a full visual transcription review.

Reading decisions include preserving the author's disagreement with the popular Adsókn attribution (§19); distinguishing ordinary/newborn material and postmortem coloration from live-patient disease findings (§9, §12); retaining the unrelated adult editorial case spanning §31 and §34; and keeping treatment-induced vomit and venesection specimens explicitly procedural. The §53 mouth eruptions have white/yellow versus darker/pitted descriptions, not an inferred mandatory color sequence. Bólur is retained as spots/eruptions rather than automatically converted to fluid blisters.

The unexplained §31 case, older contested cough classification, and unnormalized terms noted in the ledger remain unresolved where indicated. In §68 the author reports worms appearing after stool has stood for days: that does not establish that they passed from the patient. The new citation preserves the timing, and is not attached to a patient worm diagnosis.

## Chapter II source review

All 38 sections (§70–107) were read in the next pass, including already cited passages. The ledger records 48 new citations, 24 new relationships and the contexts/deferrals of sections with no additions. The current book total is 196 historical name occurrences and 787 qualified relationships.

Important reading decisions: §72 assigns several problems to bloodletting, not simply to the menstrual condition. §75 says a woman spýtti blódi; the index preserves spitting blood without deciding its source. §81 distinguishes slow and weak pulse in a historical humor-based subgroup; these findings are not assigned to a disease by heading proximity alone. §82's body describes irregular discharge despite a stopped-flow heading; its existing clotting citation now has a body-passage anchor. §85's existing weakness citation now has the governing excessive-flow subject.

The §95 stálma-bólga heat/chills occur in an editorial note, distinct from recipe text and from possible non-postpartum breast swellings. §97 distinguishes two white-discharge forms from a third uterine-lesion subject. Negated odor/irritation in the first form stays negative. The exact old anatomical/mental terms held in the ledger are not normalized into modern disorders; in particular grann-leitar (§104) is not silently substituted with græn-leitar or interpreted as wasting. Final menstrual cessation and normal postpartum flow remain physiological context rather than new disease profiles.

## Chapter III, §108–146

The next pass read all 39 sections from §108 through §146, adding 93 citations and 93 qualified links. Seven ledger records retain explicit deferrals. This completes that section range only, not chapter III or all remaining book material.

The urinary-bleeding name Hæmorrhoides vesicæ (§108) is a separate historical occurrence, not rectal bleeding by default. Hemorrhoidal pressure/sensation, blood/mucus and internal/external or stopped/flowing forms are kept distinct. Ordinary historical theories of beneficial bleeding are not endorsed, and the editorial disagreement in §110 remains part of the context.

In §121–122 Óráð is a state word, not evidence of vocalized confused remarks; head heaviness is not silently renamed headache. Different pulse patterns and position restrictions are qualified by their phases. §124 output trends and §128 below-diaphragm warning remain visible. Pulse not felt does not prove absent heartbeat; reported odor has an unspecified route. Brínguteinar and sullahús are retained without a modern bone or parasite identification.

The editorial proposed Flugtak-sótt name (§138) has a wider pain scope than the author's Tak. §143's throbbing pain and suppuration precede instrumental drainage; no spontaneous purulent coughing or vomiting is inferred from that procedure. §145's continued note describes occasional airway obstruction in severe throat disease. Care instructions, intentional blistering, environmental odor and postmortem findings are not silently added to the live-patient profile.

## Chapter III completed extraction range

The §147–216 continuation adds 102 citations and 97 qualified links from 69 main sections (the source has no §162). Together with §108–146, all 108 chapter-III sections have now been read for additional catalogue observations. No transcription wording was changed.

Scope decisions preserve different forms, temporal stages and subject identity. §149–150 author/editor disagreements do not approve modern equivalences among Ama, Ristill, Hettusótt and Svínaþroti. §159 explicitly connects an existing urge observation to several named settings; §160 has a separate rectal-ulcer subject. §170 warning symptoms may resolve spontaneously, and §171's falling limb is observed after lifting rather than voluntarily dropped. §173's mental dulling belongs to the accompanying Slag disorders, not all paralysis. §175 fine-task difficulty does not assert fumbled/dropped objects or sleeplessness.

The jaundice passages retain their diagnostic warning (§201), uncertainty about stones (§202/214), unspecified sweat stain color (§203) and convalescent context (§213). Yellow appearance, a tube-passage sensation, white sediment and disappearance of visible yellow color do not acquire additional diagnoses, routes or recovery flags. Deferred older terms remain as written and their status is recorded in the extraction ledger.

## Extraction pass completed

The shared ledger now covers all 389 indexed units: 319 main sections and 70 front-matter, chapter-title, register, recipe and errata units. The final passes add chapter IV (61 citations/57 links), chapters V–X (76 citations/nine links), and the remaining chapter-I sections (27 citations/25 links). Source transcription text and earlier catalogue rows are unchanged.

Specific observations in the diagnostic question lists (§313–315, and §20) use `question_prompt`: they describe what to ask about, not a positive case. The validator prevents these prompts from establishing an ailment link. General questions about sleep, pulse or appetite supply no specific abnormality.

Treatment-produced effects, conditional contraindications and uncertain historical terms retain their context. New labels are editorial, not quotations or animation specifications. In §37 dreams of falling/swimming do not become actual movements; in §47 gripping something during a cough is a literal observation, with no game asset assigned. Blood from vitum has no invented precise opening. In §62 the hard/nodular abdomen belongs to the preceding comparison subject, not automatically Rachitis.

**Former pagination-only deferral, resolved 2026-12-03:** the preface reports `Haldór misti sjón sína` on **printedV/PDF10** (the earlier note incorrectly said VI). [L-P001](../reference/glossary-differences.md#l-p001--roman-page-sight-loss-evidence) checks the scan and records admission as sight_loss evidence only, ID `1c57f251-1381-5216-905d-ca9e354474a6`. The [page-label format](../../../catalogue/README.md#page-labels-and-compatibility) retains V without inventing an Arabic page. No cause, diagnosis or ailment association is inferred. Other deferrals remain unresolved, not retroactively approved.

The [remedy pilot](../../../catalogue/README.md#remedy-and-preparation-pilot) adds three curated records: recipe8, §84’s preparation paragraph and the signed Blódberg footnote on PDF73. The latter is physically indexed under §82 but answers a call in §81. Source-unit storage alone does not establish therapeutic topic or attribution; see L-MED001. Other recipe/section units are not remedy-reviewed by this pilot.
