# Source-backed symptom index

A reusable editorial index of symptoms, complaints and signs explicitly attested in the transcribed books. It can support a historical lookup site or other consumers. It contains no authored patient responses, animation mappings, fallback rules or fictional interpretations. Directly described movements and sounds are indexed as source observations, not production assets.

## Terms, evidence and reviewed associations

| File | Meaning |
| --- | --- |
| [symptoms.csv](symptoms.csv) | One stable `symptom_id` and normalized Icelandic `label` per supported concept |
| [symptom_evidence.csv](symptom_evidence.csv) | Exact passages and page-level source references supporting those concepts |
| [remedies.json](remedies.json) | Six curated remedy/preparation records with literal fields, source-unit links and bounded review notes |
| [normalization-pilot.json](normalization-pilot.json) | Five proposed orthographic search alignments with rules, citations and qualifications; separate from clinical evidence and SQLite |
| [source_review.csv](source_review.csv) | Bounded fresh-extraction coverage, additions and explicit deferrals by source unit |
| [ailment_symptoms.csv](ailment_symptoms.csv) | Individually reviewed links between a historical ailment occurrence and symptom evidence, retaining exact scope/qualification quotes |

The initial index has **274 concepts and 502 distinct evidence records**. Four repeated source annotations were deduplicated during import. Every included concept has at least one direct source occurrence. The game-authored `redness_after_scratching` entry was excluded because it has no direct source link.

Labels are editorial normalization, **not quotations**. The `exact_excerpt` field preserves the literal evidence, while `source_context` preserves its surrounding source block. Historical wording, printing mistakes and source numbering remain unchanged in the transcription.

Explicit transcription labels such as `[editorial: ...]` belong to editorial context, not normalized labels or exact quotation fields; validators reject that contamination. Source contexts may retain those labels. When using an affected page or indexed name, keep its `editorial_annotation_ids` and consult the SQLite `editorial_annotations` records or the per-book [annotation registries](../METHODOLOGY.md#machine-readable-editorial-annotations). Current registered cases include index and body readings; registering uncertainty does not create new symptom evidence. Stripping a label does not settle its uncertain or supplied letters. L-R005 affects the candidate lykst in an eyelid-swelling excerpt: its CSV source contexts retain the explicit uncertainty label, and affected association summaries identify the caveat. Exact quotation fields retain candidate wording without editorial labels; keep the context and page-linked review when displaying them.

## Modern-spelling search pilot

**NS-0.3, 2026-12-03; five aligned excerpts, revised by Codex following user project review.** NS-0.2 established machine-readable alignments, validation and portable export; interactive review exposed missed spelling changes. NS-0.3 adds `haulin → haulinn`, `lykst → lýkst`, `lærkyrtilinn → lærkirtilinn` and `svefn-letta → svefnlétta`, with BÍN evidence. Historical source text, source fingerprints and reading qualifications are unchanged. User participation is project review, not independent specialist certification or approval of every proposal. This remains a bounded spelling pilot, not a normalized edition, whole-book search index or statement of MSA requirements. Medical labels, exact evidence quotations and SQLite data remain unchanged.

**Method and authority.** TEI P5 4.12.0 (2026-07-28, revision 113e933e2), [`normalization`, definition, `method` and orig/reg example](https://www.tei-c.org/release/doc/tei-p5-doc/en/html/ref-normalization.html), supports declaring regularization and retaining both readings; [`reg`, definition and membership in model.choicePart](https://www.tei-c.org/release/doc/tei-p5-doc/en/html/ref-reg.html), supplies a possible encoding mechanism. We adapt those distinctions to the aligned table below. TEI does not prescribe these Icelandic substitutions. Árnastofnun's [editorial guidance, III §1.3](https://arnastofnun.is/is/leidbeiningar-til-hofunda-og-utgefenda-um-skil-og-fragang-utgafuverka) permits different normalization degrees; its conservative scholarly practice supports keeping the historical layer independently accessible. Menota's distinction between levels is relevant through the [shared baseline](../METHODOLOGY.md#purpose-and-authority), without adopting a medieval normalized spelling system for these later books.

For the proposed search forms, the specialist reference is Íslensk málnefnd's [Ritreglur, §§2.6.1, 10.4.1, 13.1 and 13.3.2](https://ritreglur.arnastofnun.is/), consulted 2026-12-03. These describe modern word division, j before a/u and p/f before t. Their use here is an editorial choice of search spelling, not a legal obligation to modernize historical text. They do not independently prove historical word identity. The scans establish the printed evidence; the modern forms below are editorial proposals.

| Rule | Exact scope in NS-0.3 | Assessment, applicability and limits |
| --- | --- | --- |
| NS-J | `meria` → `merja`; `leggia` → `leggja` | **Justified adaptation/project choice**, informed by Ritreglur §10.4.1. Context identifies these as infinitives; the rule supplies modern j usage, not a universal i → j replacement. |
| NS-D | `þat` → `það`; infinitival `at` → `að`; `augnalokid` → `augnalokið`; `augad` → `augað` | **Source-assisted project interpretations, still proposed.** CLARIN-F explicitly supports þat → það; BIN-L/BIN-A supply the modern noun forms; MEN-IM/CH-IM distinguish historical/modern infinitive markers. Exact citations and applicability are below and in the JSON authorities. Contextual identification remains editorial: historical at is not globally replaced. Independent language review remains outstanding before wider reuse. |
| NS-F | `opt` → `oft`; `aptur` → `aftur` | **Justified adaptation/project choice**, informed by Ritreglur §§13.1, 13.3.2. Apply only these contextual word pairs; p before t is retained in many modern words. The modern rules alone do not identify every historical pt word. |
| NS-W | `uppí` → `upp í` | **Justified adaptation/project choice**, following Ritreglur §2.6.1 for this adverb/preposition construction. One source token maps to two search tokens; no general splitting of compounds. |
| NS-N | `haulin` → `haulinn`; `lærkyrtilinn` → `lærkirtilinn`; `svefn-letta` → `svefnlétta` | **Contextual spelling proposals**, supported by BIN-H/BIN-K/BIN-S below. Preserve historical vocabulary; no medical synonym or precise anatomical identity is inserted. Modernizing spelling does not require settling every semantic question. |
| NS-A | Initial `ly` → `lý` only within NS-L001 `lykst` → `lýkst` | **Contextual proposal**, supported by BIN-J. Alignment isolates the unchanged unclear k; the registered uncertainty survives. No general y/ý replacement. |
| NS-HOLD | Retain uncertain k in `lýkst`, unresolved exact meaning of `svefnlétta`, and the Latin phrase | **Unresolved or excluded** under the uncertainty/language policy. A normalized spelling does not confirm the damaged letter, settle the sleep claim or modernize Latin taxonomy. |

Each row ID is stable. Its two text cells are aligned **spans**, not a requirement for one-to-one word alignment; NS-L002 demonstrates one-to-many correspondence. Unchanged characters, punctuation, order and clause boundaries remain as transcribed. These are short excerpts, not standalone quotations of complete claims; follow the source part and review links for context. `Source` cells are literal substrings of the current editable parts, with editorial labels kept in the separate qualification column.

| ID; source locator and editable part | Source | Proposed search form | Rules and mandatory qualification |
| --- | --- | --- | --- |
| NS-G001; Grasnytjar LXIII, [printed93/PDF108](../books/grasnytjar/source/Grasnytjar.pdf#page=108), [plant-entries.md](../books/grasnytjar/transcription/plant-entries.md) | `líka þat, at meria urtina, og leggia yfir haulin;` | `líka það, að merja urtina, og leggja yfir haulinn;` | NS-J, NS-D, NS-N. Proposed spelling `haulinn` retains the historical noun; kviðslit is an explanatory gloss, not an inserted synonym. No hernia subtype inferred. Compare G-MED001/G-C001 in the [book review](../books/grasnytjar/reference/character-glossary.md). |
| NS-L001; Lækningabók §151, [printed106/PDF119](../books/laekningabok/source/Laekningabok_fyrir.pdf#page=119), [03.md](../books/laekningabok/transcription/chapters/03.md) | `augnalokid bólgnar, svo augad lykst opt aptur` | `augnalokið bólgnar, svo augað lýkst oft aftur` | NS-D, NS-F, NS-A, NS-HOLD. **Reviewed—open: k after ly in source lykst is unclear, L-R005.** The accent is normalized separately; k stays unchanged and qualified. Context suggests closes/shuts, not opens again. [Reading evidence](../books/laekningabok/reference/glossary-differences.md#l-r005--lykst-k). |
| NS-L002; same §151/page/part as NS-L001 | `uppí lærkyrtilinn` | `upp í lærkirtilinn` | NS-W, NS-N. `uppí` ↔ `upp í`; `lærkyrtilinn` ↔ `lærkirtilinn`. Anatomical kirtill is distinguished from garment kyrtill; no precise modern anatomical identity inferred. The surrounding paragraph still carries L-R005. |
| NS-G002; same LXIII/page/part as NS-G001 | `svefn-letta menn, þá sem hana eta` | `svefnlétta menn, þá sem hana eta` | NS-N, NS-HOLD. **Reviewed—open for exact meaning**, [G-H001](../books/grasnytjar/reference/character-glossary.md#g-h001--reported-authority-warning-and-semantic-deferral). Joined/accented spelling is independent of semantic resolution. Wakefulness/rousing is a supported candidate, not a settled medical classification; no sleep-related synonym added. |
| NS-G003; same LXIII/page/part as NS-G001, Latin heading | `Nasturtium aqvaticum` | `Nasturtium aqvaticum` | NS-HOLD. Latin excluded from Icelandic modernization. Do not apply Icelandic qv/kv rules, silently correct the Latin spelling or substitute a current taxon. Existing heading typography remains in the source part. |

**Evidence and review status.** Source PDFs and their checksums are identified by the linked per-book manifests. This pilot uses the working tree based on `fffa42155f3f238589d8a00aae6f78d1865139f7` with tasks1–10 edits. For NS-0.1, Codex visually rechecked the selected Grasnytjar PDF108 spans in the existing 2300px rendering and Lækningabók PDF119 in a fresh 2400px rendering, without enhancement; the retained PDFs are the durable evidence. Existing G-C001/G-H001 and L-R005 supply the earlier comparison/uncertainty records. NS-0.2 added lexical/grammatical evidence; NS-0.3 incorporates the subsequent interactive review and BÍN evidence without changing the historical readings. Review covers only these excerpts and proposed transformations, not either page in full. NS-D and the two existing open issues remain provisional; AI review is provenance, not independent scholarly evidence.

**Additional language evidence, consulted 2026-12-03:**

- **CLARIN-F:** CLARIN-IS, [Fornritin, “Hverju var breytt?”](https://clarin.is/gogn/fornritin/), explicitly lists þat → það. This is a specialist modernization precedent for medieval texts, adapted only to this identified form in the 1783 clause. Its other changes, including inflection modernization, are not adopted wholesale.
- **BIN-L:** Árnastofnun, BÍN, [augnalok, singular nominative/accusative with article](https://bin.arnastofnun.is/leit/augnalok), gives augnalokið. **BIN-A:** BÍN, [auga, noun entry4315, corresponding forms](https://bin.arnastofnun.is/beyging/4315), gives augað; the homonymous verb is irrelevant. The public application’s HTML responses were retrieved through `/php_bin/ajaxleit2.php?q=augnalok` and `?id=4315`. Exact retrieval URLs and response hashes are retained in the JSON authority records. Paradigm evidence supports the proposed modern forms; it does not prove historical letters or a modern diagnosis. Retain augnalok rather than substitute its synonym augnlok.
- **MEN-IM:** Odd Einar Haugen, [Menota ch.11, §11.5.13, compared with §11.5.10](https://menota.bgo1.prod.rail.uib.no/HB3_ch11.xml), chapter version3.2 (2025-12-30), distinguishes infinitive-marker at from prepositional at. This chapter/version is separate from the baseline's Menota ch.4 v3.0 citation. **CH-IM:** Ken Ramshøj Christensen, [“The Infinitive Marker across Scandinavian,” Nordlyd34 (2007),145–163, §4 pp.151–152, examples19–21](https://pure.au.dk/ws/files/41629815/Christensen_2007_Infinitive_Nordlyd34.pdf), supplies modern Icelandic að usage. Identifying at before meria as the infinitive marker is our contextual interpretation. Neither source prescribes modernization of these printed books or certifies this particular clause.

**NS-0.3 language evidence, consulted 2026-12-03:** BÍN, [haull, definite accusative singular](https://bin.arnastofnun.is/leit/haull), gives `haulinn` (**BIN-H**); [ljúka, miðmynd, present indicative, third-person singular](https://bin.arnastofnun.is/leit/lj%C3%BAka), gives `lýkst` (**BIN-J**); [kirtill, usage note and definite accusative singular](https://bin.arnastofnun.is/leit/kirtill), distinguishes gland kirtill from garment kyrtill and gives `kirtilinn` (**BIN-K**); [svefnléttur, strong masculine accusative plural](https://bin.arnastofnun.is/leit/svefnl%C3%A9ttur), gives `svefnlétta` (**BIN-S**). Exact HTML retrieval URLs are in the JSON authority records. Applying these forms to the historical clauses/compound remains contextual editorial interpretation. BÍN supports spelling/inflection, not every historical meaning. The qualified foreign-name and rousing comparison is recorded in [G-H001](../books/grasnytjar/reference/character-glossary.md#g-h001--reported-authority-warning-and-semantic-deferral); it does not establish an exact ingestion parallel or a unique modern species.

**Portable export and small search demonstration.** [normalization-pilot.json](normalization-pilot.json) is the editable machine-readable pilot. It records policy/reviewer/version, exact citations, permitted alignment pairs, source-part fingerprints, page labels, language, qualified status and segment alignments. Concatenating every segment's source/search value reconstructs the two text layers, including punctuation and spaces; segment boundaries are editorial alignment, not grammatical tokenization. The table above is a readable presentation of the same five pairs.

```sh
python3 tools/normalization_pilot.py
python3 tools/normalization_pilot.py --query 'augnalokið'
python3 tools/normalization_pilot.py --query 'upp í'
python3 tools/normalization_pilot.py --export /private/tmp/depot-normalization-pilot.json
python3 tools/test_normalization_pilot.py
```

Run from the repository root. Search is case-insensitive literal substring matching across **only these five excerpts**, in either layer; it performs no stemming, accent folding, inferred synonym expansion or whole-book search. Results retain historical words, page, row ID, qualifications and proposed/open status. For example, augnalokið returns NS-L001's augnalokid and the lykst caveat. The standalone JSON export additionally embeds current book metadata/source URLs and scan checksums, book editorial declarations, applicable full reading-annotation records and the depot licence with its scope. Third-party scans are not bundled or relicensed. Round-trip tests verify that alignment, metadata and uncertainty survive serialization. This is a depot export contract, not an MSA ingestion contract.

The validator rejects stale part fingerprints, wrong page/label assignments, undeclared changes, changed foreign text, lost paragraph-level reading qualifications and changed uncertain letters. NS-0.3 splits the `ly` / `k` / `st` alignment so the supported accent change can coexist with an unchanged, qualified k. It does not authenticate a modern interpretation or prove whole-book completeness. After a historical source edit, review the affected alignment before updating its fingerprint; do not refresh hashes to silence a failure.

**Use and revision.** Preserve row IDs and record a new policy version/date, exact before/after mapping, rationale, supporting citation and reviewer whenever a proposal changes. Before extending beyond this sample, obtain independent language review of the provisional pairs, check every new pair against its source/context, add specific lexical evidence where identity is uncertain, and test boundary-changing mappings. Keep corrections of printing errors, expansions, modern word substitutions and foreign-language normalization separate. Five selected examples do not justify broad transformation.

## Linguistic reuse and contribution assessment

**Assessed 2026-12-03; local decisions complete, external dependencies explicit.** The useful immediate outcome is a portable, qualified spelling pilot. Full text modernization and external contribution have not been performed.

| Option | Practical outcome and reopening condition |
| --- | --- |
| Tokenization | Alignment segments already support the selected search examples, including one-to-many division. Do not call them linguistic tokens. A corpus tokenizer would need tested treatment of abbreviations, historical compounds, Latin recipes and editorial notation. Add it only for a consumer that needs token counts or linguistic queries. |
| Lemmas and grammatical tags | No present consumer needs these for the five excerpts or existing source-backed medical indexes. Do not generate them now. If later needed, keep them in a separate derived layer with exact input/policy/tool/model versions, tagset, language, confidence where available, and bounded manual-review status. Compare against reviewed examples; successful modern spelling does not guarantee correct historical syntax or lemma. CLARIN-F's “Mörkunartilraunir” documents separate evaluation on its medieval material; its accuracy figures are not estimates for these books. |
| Structured export | JSON provides immediate practical value: validated citation/alignment/uncertainty exchange with no new dependency, schema migration or duplicate historical master. The small exporter and round-trip tests implement this decision. It stays outside the clinical SQLite catalogue because proposed orthographic strings are not clinical evidence. |
| TEI XML | TEI remains the methodological standard and a plausible later consumer format. Migration would require a declared customization/schema, precise facsimile mapping, tested representation of orig/reg, uncertain/supplied text, nonstandard signs, notes and IDs, and validation/round-trip maintenance. No current consumer requires that cost; retain Markdown/JSON and the existing TEI mappings. MSA's stated intention to provide TEI does not establish a required submission schema. |

**MSA availability and provenance audit.** Checked the [institutional overview](https://msa.arnastofnun.is/), especially “Versions,” “Licencing,” “Using the Corpus” and “People,” and retrieved the [public book-title inventory](https://malheildir.arnastofnun.is/korp-api/struct_values?corpus=MSA_BOOKS_ORIG&struct=text_title) on 2026-12-03. The response contains20 titles; neither Grasnytjar nor Lækningabók appears, including searches for their distinctive Gras-/Lækning-/Lækníng- stems. Response SHA-256: `46e64d1828491b37cc2dbe32e4b07fb44a0d82744ec7e5b4e84b1caeb529554a`. This confirms only that public inventory at retrieval. It does not establish absence from internal holdings, source libraries or other versions.

No matching edition-specific OCR/text package or model with identifiable version/provenance was established from those public project resources and targeted CLARIN/GitHub searches. The overview's generic recognition-tool descriptions do not identify a reusable model for either retained PDF. Accordingly no external OCR/text/model was imported, no alternate edition was substituted, and no rights were inferred for an unidentified resource. The overview describes broad access intentions and case-dependent rights, not a resource-specific licence grant for an absent matching package. Any later candidate must match edition, title credits and witness/page identity; record provider, exact file/model version, preprocessing, licence/attribution and any redistribution limits before reuse.

**Contribution requirements: unresolved external dependency.** No public contribution/ingestion specification was identified in the checked project pages. The overview links “download” back to its Versions section and describes future TEI availability; it does not specify contributor review thresholds, schemas or acceptance. The local JSON pilot is ready for inspection, but has not been checked against maintainer-confirmed requirements. No contact, application, upload, submission or acceptance is claimed.

Before an actual contribution, obtain answers from the maintainers on: whether these exact editions are wanted/already held; required schema/customization and metadata; original/normalized alignment and word division; accepted uncertainty, glyph and errata conventions; required language/visual review; who supplies tokenization/tagging/lemmas; scan/text rights and attribution; and the transport, validation and acceptance procedure. Compare their answers against the portable five-record export before preparing a full package. These are questions to resolve, not invented MSA requirements. The named management/licensing roles on the overview identify the appropriate institutional route; none has been contacted in this task.

## Remedy and preparation pilot

The existing plant/name indexes expose source identity and full entry blocks; Lækningabók’s section index exposes all30 recipe headings and their ordered paragraphs. Neither previously separated materials, quantities, operations, administration or attributed remedy claims. [remedies.json](remedies.json) adds **six curated records in two bounded batches**, reusing those units rather than duplicating recipes/plant entries or expanding the symptom index. It is an editable annotation file, published unchanged inside SQLite `remedies.record_json` with searchable citation/status columns.

| Selected passage | Scope / review |
| --- | --- |
| Grasnytjar LXIII, printed93/PDF108 | Topical branch only; [G-MED001](../books/grasnytjar/reference/character-glossary.md#g-med001--remedy-pilot-topical-branch). Keep it separate from the preceding oral preparation. |
| Grasnytjar LXIII, printed93/PDF108, batch2 | Oral preparation associated with the worm claim, separate from the topical branch; [G-MED002](../books/grasnytjar/reference/character-glossary.md#g-med002--remedy-batch-2-oral-preparation). No amount or schedule stated. |
| Lækningabók recipe4, printed241/PDF254, batch2 | Orma-olía, literal administration alternatives with age qualification; [L-MED002](../books/laekningabok/reference/glossary-differences.md#l-med002--remedy-batch-2-recipe-4). No inferred age bands or daily frequency. |
| Lækningabók recipe8, printed241/PDF254 | Compound prescription and dusting instruction; literal semis proxy remains open as to historical glyph identity. |
| Lækningabók §84, printed62/PDF75 | Household-style drink preparation paragraph only; no serving instructions borrowed from adjoining text. |
| Lækningabók footnote, printed60/PDF73 | Signed Th., proposed substitute and accompanying bath alternatives. Physically stored in §82’s indexed unit, but the ** call is in §81. The three Lækningabók records are reviewed in [L-MED001](../books/laekningabok/reference/glossary-differences.md#l-med001--remedy-pilot-three-passages). |

The pilot’s data model is a **project choice**, not a TEI-prescribed recipe schema. Source quotations support each annotation; category assignment and grouping remain editorial interpretation:

- `id` is a stable record UUID. `book`, `source_unit_id`, editable `source_file`, `pdf_page` and `printed_page_label` identify the passage. Resolve the unit against `plants` or `laekningabok_sections` according to the book. The unit containing a page-bottom footnote does not automatically govern that note’s topic.
- `source_excerpt` is the exact selected Markdown passage. The validator checks its presence on the source page, within the cited editable part and within the indexed unit. Page spans come from the assembly, so a milestone in a preceding part does not lose its continuation.
- `materials` pairs a literal `quote` with a literal `quantity_quote` or null. Grouping a quantity with a material is reviewed interpretation. Subsequent operations and per-pill weight can remain in preparation quotes; the model does not flatten every sign into an ingredient dose.
- `name_quotes`, `target_quotes`, `preparation_quotes`, `administration_quotes`, `frequency_duration_quotes`, `alternative_quotes`, `qualification_quotes`, `claim_quotes` and `attribution_quotes` contain exact substrings of that excerpt. They retain the depot’s Markdown/glyph conventions. Empty arrays mean unstated **or not indexed within the selected scope**, never an assertion about the whole book. Do not fill absent plant parts, routes or schedules from expectation.
- `discourse` distinguishes the pilot’s `instruction`, `remedy_claim` and `attributed_recommendation`. These tags describe historical discourse, not efficacy. No modern taxon/diagnosis, inferred folk transmission, accepted pharmacological effect or modern dose is supplied. The qualitative yduglega remains literal without conversion into a frequency. Anecdotes, objections and warnings need explicit treatment in future batches rather than reuse of an unsuitable tag.
- `editorial_notes` explain scope, attribution and unresolved interpretations. `review_date`, `reviewer`, `review_status`, `review_file` and `review_anchor` preserve bounded review evidence; Codex inspection is not independent human review. Publish the notes, quotations and open status together.

Batch2 adds a qualitative Latin quantity, `qvantum sat.`, and keeps the oil recipe’s full amount alternatives and age qualification in its administration quote. `í einu` does not become a daily frequency, and `sídan` in the herb preparation records sequence rather than duration. Neither record requires a new field or unit conversion.

Literal quantities such as `ʒß`, `gr. x`, `hálfmørk` and `2ur pottum` are preserved as strings. No unit expansion or numerical conversion is offered. ß follows the declared semis display policy; exact historical glyph identity is still unresolved. A pill instruction does not by itself become a source quotation specifying an oral route. Source blood-related claims remain attributed historical claims.

The validator rejects invented/converted quote fields, incorrect unit/page/part links and missing review anchors. It cannot prove semantic grouping, completeness of a recipe or efficacy; those require passage-level editorial review. Only these six excerpts have remedy coverage. The existing `source_review.csv` remains the **symptom-extraction** ledger and is unchanged by this pilot; its whole-unit coverage must not be repurposed as remedy coverage. Add future remedy records in declared batches, retaining stable source IDs and explicit scope. Six records do not justify broad automatic extraction or a new modern ingredient taxonomy.

Example query, retaining qualifications and review context:

```sql
SELECT book, source_unit_id, printed_page_label, pdf_page,
       json_extract(record_json, '$.materials') AS materials,
       json_extract(record_json, '$.preparation_quotes') AS preparation,
       json_extract(record_json, '$.qualification_quotes') AS qualifications,
       json_extract(record_json, '$.editorial_notes') AS editorial_notes,
       source_excerpt, review_status
FROM remedies;
```

To edit: update `remedies.json` and the appropriate existing book review record, run `python3 tools/validate_catalogue.py`, then `python3 tools/build_database.py` and its `--check`. `python3 tools/test_remedies.py` checks citation boundaries, literal quantities and SQLite retention. No transcription/index regeneration is needed when only annotations change.

## Historical claims and attribution guide

Established 2026-12-03 for this pilot. The following are **project annotation rules**, supported by the shared baseline’s separation of source, interpretation and policy. TEI P5 4.12.0 provides ascription mechanisms ([att.ascribed, `who`](https://www.tei-c.org/release/doc/tei-p5-doc/en/html/ref-att.ascribed.html)) and distinguishes direct/indirect reporting ([`said`, definition and `direct`](https://www.tei-c.org/release/doc/tei-p5-doc/en/html/ref-said.html)); its [responsibility attributes](https://www.tei-c.org/release/doc/tei-p5-doc/en/html/ref-att.global.responsibility.html) can identify responsibility/certainty for markup. These mechanisms do not choose our medical categories or establish who actually composed a historical passage. No XML migration or new claim table is required for the worked examples below.

Annotate the **smallest claim whose voice and scope can be supported**, preserving its exact words and the surrounding qualification. One paragraph may contain a remedy recommendation, a proposed explanation, an attributed popular report and an objection; those are distinct claims, not one accepted proposition.

| What to record | Boundary rule |
| --- | --- |
| Source and exact span | Book/edition, existing source-unit ID, editable part, literal printed label and PDF page; keep separate fragments/locators across pages. A heading/physical block location alone does not establish a claim’s speaker or therapeutic topic. |
| Voice and attribution evidence | Distinguish the body’s narrating voice, signed historical note, named cited authority and anonymous reported speaker/group. Quote the attribution clause or signature and cite any edition key used to resolve it. If unresolved, say unknown; do not turn an unnamed adviser into the author or a named expert. The transcriber/reviewer is a separate modern responsibility. |
| Kind and stance | Distinguish instruction/recommendation, therapeutic property or claimed outcome, proposed cause/mechanism, anecdote, reported practice, warning and objection. Retain negation and modal/conditional language. A warning or a practice being criticized is not an endorsed remedy; a rejected explanation is not the writer’s position. |
| Subject, conditions and time | Preserve human/animal subject when explicit, named versus anonymous case, alternatives, treatment exposure, sequence, severity and recovery. Do not turn a conditional observation into a universal disease profile or a single anecdote into frequency/efficacy evidence. |
| Interpretation and confidence | Exact historical labels remain separate from editorial English/Icelandic summaries and any proposed modern equivalent. A clear printed word can have unresolved meaning. Record what is secure, what is inferred and what remains open; material damage and semantic ambiguity are different issues. |
| Cultural/professional classification | Use a source quotation for who practises/recommends the remedy or how knowledge is transmitted. Kitchen operations justify an editorial description of household-style preparation, not proven domestic transmission. Readership, old age of a book, an anonymous patient or a named plant do not by themselves prove folk medicine. |

The edition’s own attribution key on [Lækningabók printedV/PDF10](../books/laekningabok/source/Laekningabok_fyrir.pdf#page=10) ascribes P. notes to `Handlækni S. Pálssyni` and Th. notes to `Landlæknisins`; the same paragraph names `Landlæknir Thorsteinsen`. This supports **edition-ascribed** identities for the sampled notes. It does not independently authenticate authorship of every note, resolve every unsigned passage or identify a person named in an unrelated edition. [L-H001](../books/laekningabok/reference/glossary-differences.md#l-h001--voices-explanations-and-semantic-deferral) records this comparison.

Worked examples, checked only at the stated scope:

| Exact anchor and source | Annotation / limit |
| --- | --- |
| Grasnytjar IV, [printed9/PDF24](../books/grasnytjar/source/Grasnytjar.pdf#page=24), `Zinche kallar þessa urt, þá allra bestu augna lækning` | Named cited authority **Zinche**, reported by the body voice. Preserve the attribution rather than recast it as our medical judgement or silently identify a modern biographical person. The separate `hallda menn hollt` passage on that leaf is an anonymous collective report, not necessarily Zinche’s claim. |
| Grasnytjar XCVI, [printed132–133/PDF147–148](../books/grasnytjar/source/Grasnytjar.pdf#page=147), `Løgr hennar er augum skadlegr`; `eptir rádum einhvers síns líka`; `var þar af nærri blindr nockra` / `stund þar eptir, enn hønum batnadi` | Separate the body’s warning, an unnamed adviser’s recommendation and a reported human case. Near-blindness is followed by improvement after stopping; permanent total blindness, prevalence and a modern causal diagnosis are not established. Neither adviser nor patient is shown to represent an entire folk tradition. See [G-H001](../books/grasnytjar/reference/character-glossary.md#g-h001--reported-authority-warning-and-semantic-deferral). |
| Lækningabók §166, [printed118/PDF131](../books/laekningabok/source/Laekningabok_fyrir.pdf#page=131), body `í heilanum verda stýfladar, hvaraf heilinn pressast` | A **proposed historical mechanism** in the body voice, associated with the printed blood/slime classification. Do not replace Slagflód with one modern disease or publish the explanation as established anatomy/pathology. |
| Same page, * note, `Adgreiníng þessi er þarflítil og ecki brúkud af ýngri læknum` … `P.` | P.’s **objection to the distinction**, with the edition-ascribed identity above. Keep the body and note positions separate. The note also proposes historical causes; disagreement with the classification is not a rejection of every treatment or a modern scientific verdict. The reference to younger physicians explicitly concerns a professional group, not folk provenance. |
| Lækningabók ** footnote, [printed60/PDF73](../books/laekningabok/source/Laekningabok_fyrir.pdf#page=73), `mætti vel brúka fyrir **Einirberja-seydi**` … `Th.` | Signed, edition-ascribed recommendation of a substitute, retaining baths/alternatives and source blood-related claims. The physically indexed §82 block answers a call in §81; a new heading does not transfer its subject. The [existing remedy record](remedies.json) retains the literal signature and now links its identity note to L-H001. |
| Lækningabók §183, [printed131/PDF144](../books/laekningabok/source/Laekningabok_fyrir.pdf#page=144), `sem margur hér á landi á vanda til ad géfa í øllum hættum tilfellum` | A report of recurrent local administration within the body’s account. It supports an attributed description of practice, not an inference that practitioners were exclusively lay or professional, that the preparation is recommended here, or that the practice caused the condition. Retain the preceding page/context before interpreting the sentence as approval or criticism. |

The two semantic deferrals revisited in this batch remain **deferred**: Grasnytjar `svefn-letta` (printed93/PDF108) is not assigned a modern sleep-disorder concept; Lækningabók `íþvalt` (printed131/PDF144) is not assigned a precise modern urine-consistency concept. Their source contexts do not settle the relevant meanings. Existing descriptive evidence remains; no new diagnosis or physiological mechanism was admitted. G-H001/L-H001 and the existing ledger notes record the continued holds. A later interpretation needs appropriate linguistic/historical specialist evidence; MSA normalization or AI suggestions alone are insufficient.

For the six remedy records, existing `attribution_quotes`, `claim_quotes`, `qualification_quotes` and `editorial_notes` implement the distinctions they need. Their current machine-readable discourse tags remain the three pilot values documented above. The broader kinds in this guide are **worked prose annotations**, not a claim that every causal relation, objection or anecdote has been exported as structured data. Preserve multiple voices and relation scope in the per-book review records until a concrete consumer justifies a richer model. Do not add unsupported tags or flatten disagreement merely to fit the pilot schema. No new symptom/ailment relationships or remedy records are created by these examples.

## Page labels and compatibility

`printed_page_label` is the display/source-label field in [symptom_evidence.csv](symptom_evidence.csv) and SQLite evidence/lookups. It is appended to the existing columns. Use it together with `book` and the **1-based `pdf_page`**; the PDF locator remains required and uniquely identifies a leaf even when printed labels repeat or are wrong.

| Field / case | Representation |
| --- | --- |
| Arabic label | `printed_page_label=60`, legacy `printed_page=60` |
| Roman label | `printed_page_label=V`, legacy `printed_page` empty in CSV / NULL in SQLite; never substitute5 |
| Editorially inferred label | Preserve brackets, e.g. `[III]` or `[1]`. These are inherited editorial labels, not claims that a numeral is visible. Legacy numeric1 for `[1]` is retained for compatibility. |
| No page label | Both fields empty in CSV / NULL in SQLite; cite book and PDF page as an unnumbered leaf |

The validator matches labels to the actual transcription page heading and checks the excerpt on that PDF leaf. Blanks are accepted only for a heading with no label; they are not a fallback for an unknown page. Trailing editorial explanations such as `[sic; expected236]` stay in the page heading/`pages.printed_page_label`; evidence uses the source label232. This does not silently replace it with236. Current labels are single tokens, with brackets retained for inferred labels; a future multiword label format would need explicit parser support.

Existing evidence IDs, numeric values and numeric field types are preserved. `printed_page` is now nullable; consumers that assumed every citation has an integer must display `printed_page_label` instead. Both `symptom_sources` and `ailment_symptom_sources` append the label field without reordering their existing columns. The schema change affects symptom evidence; existing ailment-attestation extraction and association admission rules are unchanged. It does not create ailment relationships for incidental front-matter reports.

## Admission rule

Only add a concept when a passage directly supports it. Every evidence record must identify:

- The book and transcription file.
- The source page label (or explicit absence of one) and the unique PDF page.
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

The current catalogue contains **494 concepts, 1,027 evidence records and 792 qualified associations**. The completed inherited-candidate review above is a historical milestone, not the current total.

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

All **319 numbered sections** and **70 other indexed units** now have extraction-ledger records. Titles, registers and recipe lists generally add no descriptive findings. An incidental preface report of sight loss was initially deferred solely by the numeric-page limitation. Task7 now admits it at **printedV/PDF10**, correcting the earlier note’s erroneous VI after checking the scan: `Haldór misti sjón sína`, evidence `1c57f251-1381-5216-905d-ca9e354474a6`. It uses the existing sight_loss concept without a cause, diagnosis or ailment association; [L-P001](../books/laekningabok/reference/glossary-differences.md#l-p001--roman-page-sight-loss-evidence) records the bounded review. No fabricated Arabic page number was substituted. The review is complete as a bounded extraction pass, with unresolved readings/relationships retained in the ledger; it does not settle all historical meanings or promise that every future useful distinction has been found.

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

The same terms and evidence are included with the book text in [data/transcription-depot.sqlite3](../data/transcription-depot.sqlite3). The `symptom_sources` view provides a joined term lookup; `ailment_symptom_sources` includes the reviewed relationships and their qualifications. The CSVs and remedy JSON are the editable annotation sources; the database is regenerated with `python3 tools/build_database.py`, and checked with `python3 tools/build_database.py --check`.
