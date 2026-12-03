# Project task list

Recorded 2026-12-02. This file is the durable task list for the depot's transcription, source-backed medical indexing and optional reuse work. The depot is a hobby corpus focused on folk remedies and historical medical understanding; institutional affiliation and formal peer review are not prerequisites. Tasks 1–5 address known editorial follow-up. Tasks 6–10 extend or consolidate the corpus; they are project goals, not claims that scholarly standards mandate every feature. Optional and deferred work is listed last.

## Established foundation

- [x] Establish a shared scholarly methodology, with TEI P5 as the primary framework and explicit assessment of Icelandic editorial practice, Menota and OCR-D.
- [x] Add per-book editorial declarations and classify inherited conventions as supported, justified adaptations/project choices, or unresolved.
- [x] Define scan-review records, uncertainty/supply distinctions, correction workflow and bounded review statuses.
- [x] Record that source evidence, editorial interpretation and project policy are different layers; keep game-specific interpretation elsewhere.
- [x] Prepare six challenging pages for an OCR comparison and record the Transkribus trial as deferred.

Existing transcriptions, source scans, plant/name indexes, symptom evidence, qualified associations and extraction-review records are already present. Build on these rather than restarting extraction or creating duplicate catalogues. The completed methodology does not imply that every existing passage has been reviewed under it.

## 1. Localize uncertain and supplied readings

- [x] Review Lækningabók's index, printed228 / PDF241: `Heybad` and `Hjartarhorns salt`. Initial Hey is now marked unclear; initial Hj in Hjartarhorns is supplied, and following a is unclear. Dated scan-backed decisions and comparisons are in [L-R001](books/laekningabok/reference/glossary-differences.md#l-r001--heybad-initials) and [L-R002](books/laekningabok/reference/glossary-differences.md#l-r002--hjartarhorns-initials), superseding the preliminary L-M003 record. The candidate words are retained with qualifications, not treated as visually resolved.
- [x] Review the tentative r in Grasnytjar's `fruticulosus`, unnumbered Latin register / PDF273. The r after f is now marked unclear in `transcription/indexes.md`; [G-R001](books/grasnytjar/reference/character-glossary.md#g-r001--latin-register-r) records the scan comparison, alternatives and confidence. Other occurrences remain unchanged.

Done when each occurrence has a localized, scan-backed decision, visible qualification where needed, and a dated record with alternatives and confidence. Methodological basis: TEI [`unclear`](https://www.tei-c.org/release/doc/tei-p5-doc/en/html/ref-unclear.html) and [`supplied`](https://www.tei-c.org/release/doc/tei-p5-doc/en/html/ref-supplied.html), baseline T9–T10.

**Completed 2026-12-02 for this bounded task.** The image ambiguities remain open in the records. Task2 below records their subsequent export treatment.

## 2. Preserve uncertainty in reading copies and exports

- [x] Trace the cases above through assembled reading copies, structured indexes, exact-quotation annotations and the SQLite publication. Per-book registries and `editorial_annotations` publish the three review IDs/four spans; page/name fields and affected JSON blocks carry annotation IDs. Structural SQL preserves those links with its companion registry. No existing symptom/ailment quotation record or concept label uses the three affected index readings.
- [x] Check that inline editorial notation is not mistaken for printed wording or accidentally incorporated into normalized concept labels. Annotated blocks separate `transcribed_text` from visible editorial labels; validators reject those labels in indexed names, normalized symptom labels and exact excerpts. Candidate readings retain their qualifications through linked records; no XML migration was needed.

Done when affected outputs preserve the link between the reading and its editorial status, and relevant assembly/index/catalogue/database checks pass. Follow the [correction procedure](METHODOLOGY.md#scan-review-and-correction-procedure).

**Completed 2026-12-02 for the registered task1 cases.** See the [format and limitations](METHODOLOGY.md#machine-readable-editorial-annotations). Empty annotation lists do not certify other readings; remaining legacy uncertainty and review coverage belong to tasks3/5/6.

## 3. Reconcile declarations with existing practice

- [x] Inspect the introductions to all 21 editable transcription parts alongside the root and per-book guides. Reconciled existing editorial introductions; source-only chapter openings remain source text. Declared retained cross-page splits, title/heading typography exceptions, the title's double-stroke-hyphen representation and abbreviation mappings. Bracketed the index's English `Double rule.` description as editorial.
- [x] Assess and document Grasnytjar's printed et-cetera abbreviation → `&c.` convention. Checked afterword items 13/25 at printed235/PDF250 and printed238/PDF253; retained the mapping as a declared project representation, not word expansion or exact glyph reproduction. Also documented Lækningabók's corresponding convention using §139, printed97/PDF110.
- [x] Distinguish historical review claims from present review status. Part introductions now link to current declarations and dated reference records, qualify unverified independence/full-review claims, and identify the retired log and absent OCR files as historical context rather than active instructions.

Done when applicable exceptions are discoverable from each book's declaration and instructions agree. Basis: TEI [`editorialDecl`](https://www.tei-c.org/release/doc/tei-p5-doc/en/html/ref-editorialDecl.html), baseline T2. Do not change historical wording merely to reconcile documentation.

**Completed 2026-12-02 for documentation consistency.** See [G-D001](books/grasnytjar/reference/character-glossary.md#g-d001--declaration-and-introduction-reconciliation) and [L-D001](books/laekningabok/reference/glossary-differences.md#l-d001--declaration-and-introduction-reconciliation). Earlier review history is retained as attributed provenance; individual glyph readings and full-book convention compliance are not thereby certified. Historical wording remains unchanged.

## 4. Assess the apothecary semis representation

- [x] Review the recipe occurrences of the mark currently represented by `ß`. [L-S001](books/laekningabok/reference/glossary-differences.md#l-s001--semis-occurrence-review-and-display-policy) inventories all four, in recipe8 (printed241/PDF254) and recipes9/19 (printed242/PDF255), and records a visual search of the three recipe leaves. It supersedes L-M002’s pending representation decision.
- [x] Separate the abbreviation’s interpreted function from its glyph identity. Compared TCP’s specialist guidance and linked historical examples; retain ß as a declared display proxy, with high confidence in semis function and unresolved historical type identity. No lexical or numeric substitution; the declaration explains applicability and export treatment.

Done when the declaration explains the chosen representation, its supporting evidence and any residual uncertainty. No particular replacement character is predetermined. Basis: baseline C1 and T11.

**Completed 2026-12-03 for the representation decision and four-occurrence review.** Historical glyph identity remains open in L-S001. Transcription text and generated data are unchanged; no XML migration or new registry was needed.

## 5. Improve traceability of difficult inherited decisions

- [x] Review a bounded initial batch prioritizing damaged/ink-filled letters, contextual I/J, joins/compound hyphens and typography. [L-D002](books/laekningabok/reference/glossary-differences.md#l-d002--inherited-reading-review-batch-1) records six rows of occurrence-level decisions on PDF8/16/19, using same-page/typeface comparisons. Broader and disputed cases remain in task6 coverage, not certified by this batch.
- [x] Record each reviewed case with location, visible evidence, before/after or no change, alternatives, confidence, AI involvement and bounded status. Final u in læknisbúdum and first a in inníflanna are now marked unclear (L-R003/L-R004) and registered for exports. Other sampled readings remain unchanged; prior user agreement remains provenance.
- [x] Update the declaration for this batch’s qualified readings and newly checked I/J sample. No new systematic glyph rule was established. Whole-book review status remains unchanged.

Done for each bounded review when its coverage and remaining open cases are explicit. Basis: the [baseline record fields and status vocabulary](METHODOLOGY.md#scan-review-and-correction-procedure).

**Initial batch completed 2026-12-03.** L-D002 enumerates checked occurrences and unreviewed inherited cases; L-R003/L-R004 remain open with visible qualifications. This task establishes traceability in a bounded batch, not completion of the outstanding visual review. Task6 must include the remaining damaged/turned letters, disputed typography and errata listed there.

## 6. Check convention consistency across the books

- [x] Define the bounded batches below, covering body prose, front matter, registers, footnotes, recipes and errata where present. These are visual transcription reviews; medical-content extraction reviews do not establish their completion.
- [x] Complete the named convention samples in batches6B–6D below, reusing earlier I/J/semis checks at their recorded scope. Added L-R005 for the worn k in lykst; documented Grasnytjar’s plain Roman-type and display-heading exceptions. No global replacement or full-page verification claim.
- [x] Check Lækningabók’s PDF15–16 and19–20 call signs, separate continuation/new-note order and retained cross-page ann-/ars. L-C001 confirms that `[framh.]` is editorial. Grasnytjar’s selected leaves contain the recorded body continuations/layout; no unobserved footnote is assumed.
- [x] Compare selected errata entries with their actual body passages: batch6A checks three rows (printed60, lines26–27; printed79, lines10–11 and23). [L-E001](books/laekningabok/reference/glossary-differences.md#l-e001--errata-and-body-comparison) retains the Thymas/Fhymas discrepancy and confirms the two printed79 readings; no silent application. Other errata remain unreviewed.

Done for each review batch when page coverage, findings, corrections/no-change decisions and remaining uncertainty are recorded. A clean software check does not certify visual accuracy.

**Batch plan, 2026-12-03.** Review only the named features/occurrences, recording exact anchors in each book's existing reference file. Prior samples below are reused at their stated scope, not counted as complete page reviews. Enlarge a batch only if an actual finding requires adjacent-page or repeated-type comparison.

| Batch | Pages / features | Status and evidence |
| --- | --- | --- |
| 6A — Lækningabók errata | Unnumbered PDF257, three rows for printed60/79; body PDF73/PDF92. Check literal errors, capital/lowercase differences, Latin line joins and source corrections. | **Completed 2026-12-03 for these three rows**, [L-E001](books/laekningabok/reference/glossary-differences.md#l-e001--errata-and-body-comparison). No text change; rest of errata unreviewed. |
| 6B — Lækningabók notes and inherited exceptions | PDF15–16 and19–20: call signs, continuation order, page-spanning words and editorial labels. PDF75: solid Vínediki versus letterspacing. PDF119/PDF126: lykst/midti; PDF249: incorrect pagination. | **Completed 2026-12-03 for named features**, [L-C001](books/laekningabok/reference/glossary-differences.md#l-c001--notes-typography-pagination-and-inherited-readings). New L-R005 remains open with a registered qualification; other turned-u/n examples remain outside this sample. |
| 6C — Grasnytjar title, preface and body | PDF6: title/hyphen proxy; PDF8–9: page-spanning hag-/inn; PDF108/PDF133: selected ſ/f, accents, headings and Roman type, within-page joins/compound hyphens, bottom forme work where present. | **Completed 2026-12-03 for named features**, [G-C001](books/grasnytjar/reference/character-glossary.md#g-c001--title-preface-and-body-convention-sample). Full leaves were not lexically collated; type representation exceptions are explicit. |
| 6D — Grasnytjar registers and end material | PDF273: register layout and qualified fruticulosus; PDF250: afterword abbreviation/numbering; PDF296: closing address leaf and any notes/typography. Check actual contents rather than presume an errata section exists. | **Completed 2026-12-03 for named features**, [G-C002](books/grasnytjar/reference/character-glossary.md#g-c002--registers-afterword-and-closing-address). G-R001 remains open; only the address leaf, not the subsequent letter, is included. |
| Existing recipe comparison | Lækningabók PDF254–256, four semis marks and a visual search for similar marks. | **Already bounded-reviewed**, L-S001; exact glyph identity remains open. Other quantities and all recipe wording are not certified. |

**Task6’s planned samples completed 2026-12-03.** All four batches now have bounded records; L-R005 is newly qualified, G-R001 and earlier L-R003/L-R004 remain open. Catalogue contexts/association summaries preserve the L-R005 caveat without adding editorial labels to exact quotations. These samples do not certify whole books or settle every inherited reading. Remaining unselected turned-u/n cases, other errata rows and broader coverage can be added as later batches if actual findings or reuse needs warrant them; no automatic full restart or global correction follows.


## 7. Support all source-page labels in medical evidence

- [x] Add `printed_page_label` to CSV/SQLite evidence and lookup views; retain existing Arabic `printed_page` values, now nullable. Roman labels are not converted; unnumbered leaves have no label. Validators match the source heading and require the correct PDF locator; existing IDs are unchanged. See [compatibility details](catalogue/README.md#page-labels-and-compatibility).
- [x] Revisit Haldór’s sight-loss report. [L-P001](books/laekningabok/reference/glossary-differences.md#l-p001--roman-page-sight-loss-evidence) confirms **printedV/PDF10**, correcting the earlier VI note, and admits one citation to existing sight_loss without a cause, diagnosis or ailment link.
- [x] Search all source-review notes for pagination-only holds. Haldór’s report is the sole recorded case; other deferrals concern interpretation or attribution and remain held. Unnumbered support is tested with fixtures without inventing another historical citation or substituting PDF numbers.

Done when supported page-label types survive validation/export and held candidates have explicit admission or deferral decisions. Preserve stable record IDs and compatibility where practical.

**Completed 2026-12-03.** One new citation; 494 concepts, 1,027 evidence records, 792 associations and 605 ledger rows. All existing evidence IDs and numeric values remain unchanged; consumers must handle nullable Arabic pages and display the new label field. Transcription text is unchanged.

## 8. Extend indexing to remedies and preparation

- [x] Inventory existing structures: plant/name indexes and ordered recipe/section blocks preserve identity and wording, but lacked separate materials, operations and remedy claims. The [pilot documentation](catalogue/README.md#remedy-and-preparation-pilot) records the gap and scope.
- [x] Publish four source-linked pilot records in [remedies.json](catalogue/remedies.json): Grasnytjar LXIII topical branch; Lækningabók recipe8, §84 drink preparation and the Blódberg footnote. G-MED001/L-MED001 record scan evidence and scope.
- [x] Define exact-quote fields for materials/quantities, preparation, use, targets, alternatives, qualifications, claims and attribution. Unstated/not-indexed fields stay empty; recipe8 gets no inferred route or schedule. The partial footnote remains a partial recommendation.
- [x] Keep historical claims separate from efficacy, with reviewed discourse tags and editorial notes. The pilot covers instructions, a remedy claim and a signed recommendation; it does not yet encode anecdotes/objections/warnings or classify every remedy as folk medicine.
- [x] Check selected measure forms against scans; retain literal strings, including ʒß and gr. j. Semis glyph identity remains open under L-S001; no unit expansion, modern conversion or guessed dose was added.
- [x] Keep curated cross-book annotations in the shared catalogue, reuse existing source-unit IDs, and publish one remedies table with full JSON records. Avoid duplicate recipe/plant catalogues or premature modern ingredient tables. This pilot is the first bounded batch; subsequent expansion requires explicit coverage and review.

Done for the pilot when each field can be traced to a source span, omissions are honest, and unresolved quantities or identifications remain visible. Broad extraction follows the demonstrated method.

**Pilot completed 2026-12-03.** Four records, with literal quotations, existing unit/page/part links, per-book review records, validation and SQLite export. The recipe’s glyph identity remains open and explicit; modern identifications/efficacy are not supplied. Historical transcription and symptom/ailment evidence are unchanged. Broad remedy extraction is not claimed.

**Batch2, 2026-12-03:**

- [x] Add two scan-checked records using the existing model: Grasnytjar LXIII oral preparation/worm claim (G-MED002), and Lækningabók recipe4 Orma-olía (L-MED002). Keep original spelling/amount alternatives, source-unit IDs and qualifications. Source text and the symptom-extraction ledger remain unchanged.
- [x] Publish six total remedy records, update current coverage, validate source backing and rebuild SQLite. Scope remains these six excerpts, not full remedy extraction or modern medical identification.

Batch2 verification: all8 remedy tests and13 normalization-pilot tests pass; catalogue validation reports0 errors. The rebuilt SQLite contains six remedies and passes `--check`; both new JSON records round-trip unchanged, including the oil's age qualification. Existing symptom/evidence/association/ledger counts remain494/1027/792/605. `git diff --check` passes. Work remains local, uncommitted and unpushed.

## 9. Represent historical medical understanding and attribution

- [x] Add the [historical-claims and attribution guide](catalogue/README.md#historical-claims-and-attribution-guide), with source-checked examples for cited authority, warning/anecdote, historical mechanism, signed objection/recommendation and reported local practice. G-H001/L-H001 document scope and evidence.
- [x] Distinguish body voice, edition-ascribed P./Th. notes, named Zinche and anonymous reporting/advice. Check the printedV/PDF10 edition key; update the existing remedy’s editorial identity note while keeping its literal Th. quote. Unsupported identities remain unknown.
- [x] Define claim/stance/subject/condition/time boundaries. Worked examples keep §166 body mechanism and P.’s objection separate, and preserve the eye anecdote’s near-blindness, cessation and improvement without converting it into an endorsed treatment or permanent blindness.
- [x] Require explicit evidence for provenance labels. Kitchen operations are an editorial household-style description; unnamed advice/local recurrence does not establish folk transmission or lay/professional exclusivity. The §166 note explicitly mentions a professional group of younger physicians.
- [x] Keep historical names/mechanisms distinct from modern equivalents. The guide requires separately cited specialist evidence before any modern identification; this batch adds no modern taxon, diagnosis, causal mechanism or efficacy claim.
- [x] Revisit two semantic holds: Grasnytjar svefn-letta and Lækningabók íþvalt. Both remain deferred, with source context and limits in G-H001/L-H001 and supplements to the existing ledger notes. Other holds are unchanged.

Done for each pilot/batch when the annotation guide explains admission boundaries and each interpretation has an exact source anchor and stated limits. The linguistic MSA corpus may help with language; it does not independently establish medical or botanical equivalence.

**Guide and first worked batch completed 2026-12-03.** Existing counts remain unchanged: four remedy records, 494 concepts, 1,027 citations, 792 relationships and 605 ledger rows. Only one remedy editorial note and two ledger notes change; broader historical-claim types remain prose annotations pending a demonstrated need for richer structured data. No full-book claim review is implied.

## 10. Keep publication and coverage reproducible

- [x] Audit both manifests, title/cover credits, source URLs/filenames, PDF page counts and checksum agreement. Add source-backed publication/credit fields and editorial/licence links while keeping primary author, edition credits and digitizer provenance distinct. Source verification now rejects book.json/checksum disagreements.
- [x] Reconcile current counts and historical milestones; fix the stale future-tense extraction claim and migration/assembly wording. The root [coverage table](README.md#coverage-and-publication) separates binary/assembly checks, visual review, symptom extraction and remedy/claim pilots.
- [x] Document dependency-ordered rebuilds including text assembly and curated JSON. Rebuild/check publication after metadata changes, run the appropriate checks/tests and verify query examples. Add four regression cases for metadata/manifest disagreement, missing source entries and a missing new-book manifest.
- [x] Keep page-label, reading-annotation and remedy fields documented with SQL examples retaining qualifiers/status; distinguish worked historical-claim prose from structured records. Document standard SQLite JSON support and local versus remotely published versions.
- [x] Add the [new-book procedure](README.md#adding-another-book): witness selection, source/credit evidence, licence scope, declaration/samples, explicit parser adaptation, stable IDs and bounded verification before broad work.

Done for each publication change when editable sources, generated outputs, documentation and review records agree. A release does not imply that all interpretive questions are settled.

**Audited/completed locally 2026-12-03**, based on fffa421 plus the task1–10 working-tree changes. PDF metadata/page counts agree (305/261); all33 retained binaries and both metadata/manifest links verify. Primary source checks: Grasnytjar PDF6 (reusing G-C001) and digitizer cover/PDF metadata; Lækningabók title PDF6 freshly rendered at2200px long edge, no enhancement. G-PUB001 records one corrected omission in the modern digitizer-cover description: Jón Eiríksson’s credit; L-PUB001 records the title-credit check. Historical book wording and clinical citation counts are unchanged. Book metadata is retained in SQLite books.metadata_json. Validation environment: Python3.14.4, SQLite3.53.0. This is local verification, not a commit, push, release or independent full-book review. Original migration-snapshot hashes remain provenance; this pass does not newly authenticate those upstream snapshots. Final verification: all46 tests pass, 33 binaries verify, 360 local links/anchors and all documented SQL examples check, and the rebuilt database matches its editable sources.

## 11. Deferred Transkribus comparison

- [ ] Resume only when the service is available and the user chooses to continue. The user deferred the trial after reporting an outage following a security incident. No automatic retry or monitoring is scheduled.
- [ ] Use the six pages and local pack recorded in the [deferred trial](METHODOLOGY.md#deferred-todo-transkribus-comparison). Render them again if the ignored `.cache/` files are unavailable.
- [ ] Select a model appropriate to historical print and record its exact name/ID/version and run settings. Upload page images without our readings; retain first-pass output before corrections.
- [ ] Compare output with both the depot reading and scan. Separate recognition errors, depot errors, reading-order problems, declared representation differences and unresolved cases. Check ingredient names, quantities, signs and negation individually.
- [ ] Report findings per page. Calculate error rates only on appropriately aligned, scan-checked passages with declared comparison normalization. These deliberately difficult pages cannot establish whole-book accuracy.

Done when raw outputs and settings are retained, differences are adjudicated or explicitly unresolved, and any resulting depot corrections follow the normal review procedure. This experiment is not a prerequisite for tasks 1–10.

## 12. Optional linguistic reuse and external contribution

- [x] Define a bounded modern-spelling search pilot before any broad transformation. [NS-0.1](catalogue/README.md#modern-spelling-search-pilot), 2026-12-03, has five aligned excerpts from both books, contextual spelling proposals, an unchanged Latin phrase and retained reading/semantic uncertainty. This completes the pilot scope only, not a full modernized edition or search implementation.
- [x] Record normalization rules, exceptions, versions and reviewer/tool involvement; support one-to-many alignments. NS-0.1 includes `uppí` ↔ `upp í`, exact source locators, scholarly-method citations, rule-specific applicability and Codex review provenance. Provisional pairs have no independent human language review. Normalized symptom labels remain separate from any normalized edition.
- [ ] Before widening NS-0.1, obtain language review of its provisional word pairs, resolve or explicitly retain its open readings/meanings, and add contextual lexical evidence and alignment checks for new transformations. This is conditional on pursuing a larger search layer.
- [x] Consider tokenization, lemmas and grammatical annotation for a concrete use. The [reuse assessment](catalogue/README.md#linguistic-reuse-and-contribution-assessment) concludes that no present consumer needs these; retain editorial alignment segments without claiming linguistic tokenization. Document required provenance/evaluation for any future derived annotations. No tags or lemmas were invented.
- [x] Audit public MSA reuse candidates and their identifiable edition/rights/provenance. On2026-12-03 the public book-title response has20 titles, neither depot title. No matching edition-specific OCR/text/model package with established version/licence was identified in the checked resources. Record the response hash, public scope and negative-result limits in the reuse assessment; no internal-holdings absence or generic licence grant is inferred, and no unidentified package is imported.
- [ ] Establish the maintainers' actual contribution requirements before a possible submission. **External dependency, still unconfirmed:** no public ingestion specification was found in the checked project resources; the exact questions and institutional route are documented. No contact/application/submission or compliance is claimed. This cannot be completed by inventing requirements from the overview's intended TEI availability.
- [x] Prepare a small portable export pilot independently of an external ingestion contract. [normalization-pilot.json](catalogue/normalization-pilot.json), NS-0.2, retains the same five text pairs with source-assisted language evidence, explicit segment alignments and source fingerprints. `tools/normalization_pilot.py` validates/searches them and exports book metadata, declarations, annotation records and licence scope. A future contribution must still adapt/test it against actual maintainer requirements.
- [x] Assess structured-export value and migration costs. Choose JSON for the demonstrated exchange/search use; retain TEI as the methodological standard and record the schema/facsimile/glyph/note/round-trip work an XML consumer would require. No present consumer justifies XML migration.

**Interactive review follow-up, 2026-12-03 — incorporated into NS-0.3.** The user identified omissions in the proposed search layer. The following corrections supersede NS-0.2’s proposed search forms:

- `haulin` → `haulinn`: BÍN, [haull, definite accusative singular](https://bin.arnastofnun.is/leit/haull), gives `haulinn`. The preceding source phrase `qvidslitna menn` supports the contextual interpretation; the user recognized kviðslit. Keep the historical noun in the search text; kviðslit is an explanatory gloss, not a spelling substitution. No specific hernia subtype is established.
- `lykst` → proposed `lýkst`: BÍN, [ljúka, miðmynd, present indicative, third-person singular](https://bin.arnastofnun.is/leit/lj%C3%BAka), gives `lýkst`. In this swelling context, `lýkst aftur` is interpreted as closes/shuts, not opens again; the inherited opening gloss is misleading. Normalizing y to ý is distinct from the unclear source k. Preserve L-R005 and its uncertainty in both layers. This contextual proposal does not visually resolve the letter or claim independent specialist review.
- `uppí lærkyrtilinn` → `upp í lærkirtilinn`: the user explicitly distinguishes garment `kyrtill` from anatomical `kirtill`. BÍN, [kirtill, usage note and definite accusative singular](https://bin.arnastofnun.is/leit/kirtill), confirms that distinction and `kirtilinn`. Applying it within this anatomical compound is a contextual editorial decision; no precise modern anatomical identification is inferred.

BÍN's public HTML responses were consulted through `/php_bin/ajaxleit2.php?q=haull`, `?q=lj%C3%BAka` and `?q=kirtill`. These findings expose incomplete normalization in the pilot; passing its software tests did not establish language accuracy. NS-0.3 revises the finite rules, alignments, readable table and regression expectations together, preserving the historical source strings and registered uncertainty. This exchange is project review, not a claim of independent specialist certification or approval of all five examples.

**NS-0.3 also separates spelling from semantic review:** BÍN [svefnléttur, strong masculine accusative plural](https://bin.arnastofnun.is/leit/svefnl%C3%A9ttur) supports `svefn-letta → svefnlétta`. G-H001 records the user's rousing proposal and the qualified foreign-name/historical comparison; exact sleep meaning remains open. Alignment isolates `ly → lý` from the unchanged unclear k, rather than blocking all spelling changes to its word. This updates the existing five excerpts only; no broader layer or specialist review is claimed.

Full spelling modernization, linguistic annotation, MSA contribution and XML conversion are optional reuse paths, not outstanding requirements for a scholarly transcription.

**NS-0.1 pilot verification, 2026-12-03:** all five source cells match unique literal substrings in the declared editable parts and PDF pages; the one-to-many mapping and L-R005 qualification are present. All78 local links/anchors in the four affected guides and `git diff --check` pass. Documentation only: no transcription, catalogue data, database or search application changed. The pilot remains local and uncommitted; language review and broader implementation are still conditional future work.

**NS-0.2 local follow-up, 2026-12-03:** source-assisted review adds CLARIN-IS's explicit þat→það precedent, BÍN's noun paradigms, Menota ch.11 v3.2's historical marker distinction and Christensen2007's modern að examples. This strengthens the proposals without claiming independent human review. The original five source/search pairs and historical readings are unchanged. Added finite-rule alignment validation, a five-excerpt CLI search and standalone JSON export, with regression tests for wrong pages, stale fingerprints, lost caveats, unregistered changes, changed uncertain letters, foreign-language exclusion and serialization. The two unchecked external items remain open; all local assessment/export work is complete. No broad modernization, tagging, XML migration or submission was performed.

**Verification:** all11 normalization-pilot tests and12 existing reading-annotation tests pass; database `--check` confirms the clinical publication remains current. All84 local links/anchors in the four affected guides and `git diff --check` pass. The five-record portable export was generated and inspected, including the split-word search result and its paragraph qualification. The regenerable copy is `.cache/task12-reuse/depot-normalization-pilot.json`; the durable inputs are the JSON pilot, book files and exporter. Changes remain local, uncommitted and unpushed.

**NS-0.3 verification, 2026-12-03:** all13 pilot tests and12 reading-annotation tests pass. New cases demonstrate modern queries for haulinn/lærkirtilinn/svefnlétta and accent normalization beside an unchanged uncertain k; an attempted k→r change is rejected. The readable table agrees with all five JSON pairs. Historical source strings and fingerprints are unchanged. Portable export regenerated from the revised pilot; this is local, uncommitted work. The conditional review before expansion and maintainer-confirmed contribution requirements remain open.

## Consolidation review before commit

2026-12-03: reviewed the accumulated baseline, declarations, source annotations, page-label support and bounded remedy/search work against base `fffa421`. All59 tests pass; all33 retained source binaries verify; assembled texts, indexes and SQLite pass current-output checks. All387 local links/anchors in changed Markdown resolve. Record-level CSV comparison confirms no existing evidence or association IDs were removed: one sight-loss citation was added, eight source contexts/association summaries retain the L-R005 qualification, and existing evidence gains literal page labels. Plant-name records gain annotation links without changes to their IDs or names. Six remedy records and five NS-0.3 spelling examples remain explicitly bounded. Open readings/meanings, the deferred recognition trial and conditional external review/contribution work remain open. This is a consistency/diff review, not independent visual verification of both books. Earlier statements about local/uncommitted work describe their respective work stages; the Git history records the subsequent consolidation commit.

## Choices to preserve unless evidence warrants a change

- Declared ſ → s conversion, joined line divisions, omitted catchwords and Markdown typography are project choices to verify for consistency, not automatic faults to reverse. See [Menota §4.1](https://www.menota.org/HB3_ch4.xml) and the baseline convention audit.
- Keep source-backed medical data separate from fictional patient manifestations, game behavior and other authored interpretation.
