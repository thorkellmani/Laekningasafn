# Grasnytjar review records

Dated source checks and attributed earlier decisions. Each record covers only its named passages or features and retains unresolved findings. These records do not establish independent review of the complete book.

## S-form review coverage

As recorded on 2026-12-09, Codex completed an AI-assisted occurrence-level comparison of ſ and s across PDF1–305: 5,781 substitutions and three separately recorded inserted ſ. The bounded findings are recorded in G-S001–G-S051 below. Earlier statements that restoration remained incomplete describe the scope at those dates. The separate non-s reading question on PDF287 remains in G-S046. This pass does not establish independent human review or fresh collation of other characters.

## Review context

The dated Codex records are AI-assisted checks without an independent human reviewer. They concern the 1783 scan identified in [book.json](../book.json), SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`. The recorded starting revision is `fffa42155f3f238589d8a00aae6f78d1865139f7`; subsequent local changes were not identified by commit. The PDF is retained; rendering sizes and crop coordinates below describe the inspected regions. No image enhancement was reported.

## Review history

The prior review records report a second visual review, a full rereview of all 305 scan pages, a dedicated glossary-image audit, and reconciliation of all 306 Latin-register rows. A further pass completed on **2026-11-16** recorded 24 local source-text corrections and no unresolved readings from that pass. This is review provenance, not a guarantee that the text contains no errors. Provisional interpretations remain labeled in the glossary.

Earlier working logs and review crops were removed from the current tree. The relevant reading decisions and supporting images remain in `reference/`; the old records are recoverable from Git history.

## Dated records
### G-M001 — representative spelling and glyph sample

- **Date/reviewer:** 2026-12-02, Codex.
- **Before → after:** no transcription edits.
- **Locator/anchor:** [printed116 / PDF131](../source/Grasnytjar.pdf#page=131), Korn-súra remedy paragraphs beginning `Þessi urt`; [retained crop](glossary-images/korn-sura-remedy.png). Editable part: `plant-entries.md`, same paragraph anchor.
- **Scope/evidence:** inspected this crop for representative historical spelling, ſ/f forms and line divisions. Visible `dupt`, `druckid`, long-s forms and the split `samandragandi` show why glyph regularization and joining must be distinguished from spelling modernization. This is not a word-by-word certification of the paragraphs or page.
- **Action/interpretation:** no text change; retain spelling and declared ſ → s representation. High confidence in the presence of these features; no conclusion about all other occurrences.
- **Status:** reviewed—no open findings in this feature sample. Existing ambiguous forms elsewhere, especially the worn r at PDF273, remain outside this sample. Whole-book status remains not reviewed under this baseline.
- **Change reference:** Shared methodology and G-M001 record.

### G-R001 — Latin register r

- **Date/reviewer/scope:** 2026-12-02, Codex. One letter in the first Latin-register row of unnumbered PDF273, plus the comparison heading on printed95/PDF110. This does not review either full page.
- **Editing anchor:** `transcription/indexes.md`, `Lichen fruticulosus perforatus`, reference65.
- **Scan evidence:** [PDF273](../source/Grasnytjar.pdf#page=273), first row. [Retained crop](glossary-images/register-273-fruticulosus.png): rendered with `pdftoppm`, long edge4000px, crop x150/y250, width1800/height600; no enhancement. Its checksum is in `../checksums.sha256`. A 6000px rendering was also inspected for enlargement, not additional source detail. The position between clear f and u contains faint, incomplete material; it lacks a securely distinguishable r stem/shoulder. Compare the clearly printed r in `perforatus` on the same line. No particular physical cause is established.
- **Interpretation/alternatives/confidence:** r is a plausible candidate, supported by the intact italic body heading `Lichen fruticulosus, perforatus, ramosissimus` at [printed95/PDF110](../source/Grasnytjar.pdf#page=110). This is another occurrence in a different typeface. The unclear position could also reflect an omitted/misprinted letter or nonletter marks; the scan does not decide. Confidence is moderate in the candidate word and low in visual identification of this r. Do not assert the absent-r spelling as certain or supply a confidently identified r.
- **Before → after:** lexical candidate retained; the register row now appends `[editorial: “r” after “f” unclear; G-R001]`. No other occurrence of `fruticulosus` is changed. The Latin cross-reference CSV retains the candidate name with an explicit uncertainty assessment; generated name evidence retains the annotated row as context.
- **Status/next action:** reviewed—open. Localization and qualification are complete; the r remains unresolved. Revisit only if better source evidence or an independent reading becomes available. **Change reference:** Register annotation, retained crop and Latin cross-reference assessment.

### G-D001 — declaration and introduction reconciliation

- **Date/reviewer/scope:** 2026-12-02, Codex. Inspected the editorial introductions of all five editable Grasnytjar parts, its book/transcription guides, shared methodology and relevant glossary instructions. This is a documentation audit, not a fresh collation of the book.
- **Visual sample:** afterword item 13, last line, [printed235/PDF250](../source/Grasnytjar.pdf#page=250), and item 25, last line, [printed238/PDF253](../source/Grasnytjar.pdf#page=253), rendered at long edge2400px without enhancement.
- **Printed evidence/choice:** both samples show a special first sign followed by c and a full stop, rather than a literal modern `&` glyph. Retain the inherited `&c.` as a declared readable representation of that abbreviation. Confidence is high that the sampled signs/contexts match this convention; no other symbol is covered by analogy alone.
- **Representation:** `&c.` records the abbreviation without expanding it into words. The separate `ɔ:` example at PDF183 remains unchanged. The double-stroke hyphen → `-` convention relies on the inherited PDF6 reference card, not a fresh title-page comparison in this record.
- **Documentation findings/action:** all five part introductions now point to the current declaration and distinguish earlier review reports from baseline status. Legacy `[?]`/`[ólesanlegt]` descriptions no longer imply complete uncertainty coverage. The declaration explicitly retains cross-page word splits found in the text (preface PDF8–9 `hag-`/`inn`; body PDF64–65 `hán-`/continuation; afterword PDF247–248 `blód-`/continuation); this inventory is not a visual check of every split.
- **Before → after/status:** editorial introductions and declarations reconciled; historical wording and `&c.` readings unchanged. Reviewed—no open documentation findings in this scope. Individual glyph readings, all remaining line joins and full-book typography remain outside the completion claim. **Change reference:** Edition conventions and part introductions.

### G-C001 — title, preface and body convention sample

- **Date/reviewer/scope:** 2026-12-03, Codex. The features below on PDF6/8/9/108/133 only, not a word-by-word collation of those leaves. All leaves rendered at 2300px long edge without enhancement; PDF133 Latin heading additionally at 4400px, crop x880/y2970/w1150/h260.

| Source / editing anchor | Scan evidence | Decision and confidence |
| --- | --- | --- |
| [Title/PDF6](../source/Grasnytjar.pdf#page=6), `front-matter.md`, `Gras-nytiar` | Two short strokes divide the title compound. Subtitle has a retained compound division in `grid-`/`mønnum` across lines. Decorative woodcut and rules are separate from lexical print; purple library handwriting is distinct. | Retain the declared `-` proxy and subtitle compound hyphen; omit ornament from the reading stream and retain the bracketed description of later handwriting as editorial. High confidence in these features. This does not adjudicate every title letter. |
| [Preface/PDF8–9](../source/Grasnytjar.pdf#page=8), `front-matter.md`, `hag-` / `inn` | Body ends hag- and resumes inn on PDF9. PDF8 separately prints inn at lower right as catchword, with a2 at the bottom as signature; top ornament is nonlexical. | Retain the body split at the page marker, exclude the extra catchword/signature/ornament. High confidence in these features; the hyphen at this boundary is not asserted to be a lexical compound hyphen. |
| [Printed93/PDF108](../source/Grasnytjar.pdf#page=108), `plant-entries.md`, LXIII / Hrafna-klucka | Roman numeral LXIII, blackletter heading with compound division; contrasting slanted Latin heading. Body has clear f in hefir and long-s forms in hreinsar/svefn, and visible accents in krínglótt. Source qvid-/slitna divides within a word; holds-veiki has a compound division within the line. | Retain numeral, heading hyphen, italic Latin heading, regularized s, krínglótt, joined qvidslitna and compound holds-veiki. High confidence in these selected forms. Other spelling on the leaf is not certified. |
| Same leaf, last body line and bottom catchword | Body ends nockra, then a separately positioned stund catchword. Current next-page transcription begins stund. | Preserve body nockra and next-page continuation; omit the anticipatory catchword. High confidence in the layout distinction; the next leaf's text was checked in the transcription inventory, not freshly visually collated here. |
| [Printed118/PDF133](../source/Grasnytjar.pdf#page=133), LXXXIV / LXXXV | Heading numerals LXXXIV/LXXXV, Króka-mari/Kross-madra, distinctly slanted Latin headings, and Roman-type Galium boreale within the latter's blackletter body. The enlarged heading clearly has Trifidium, including i after d. Compare the i's dot/stem with the earlier i in Trifidium and the u immediately following it. | Retain entry numerals, accented heading Króka-mari, italic heading and literal Trifidium. The Latin cross-reference CSV's existing printed-spelling assessment is supported; no harmonization with register trifidum. Plain Galium boreale is an inherited formatting exception recorded in G-C002, not evidence of blackletter. |

- **Action:** no text change. The declaration now records the typography exception.
- **Status/next action:** **reviewed—no open findings in the named readings/layout distinctions**; representation limitations are explicit in G-C002. This sample does not review all accents, letter forms or joins in the book. **Change reference:** Edition conventions and G-C001 comparison table.

### G-C002 — registers, afterword and closing address

- **Date/reviewer/rendering:** 2026-12-03, Codex. PDF273/250/296 rendered at 2300px long edge without enhancement. Earlier G-R001/G-D001 are reused only for their stated findings, not promoted to whole-page review.

| Source / anchor | Visible evidence and representation | Action/status |
| --- | --- | --- |
| [Unnumbered PDF273](../source/Grasnytjar.pdf#page=273), `indexes.md`, first Lichen rows and Pag. | Source is a list with name, leader space and right-hand reference numbers; repeated genus is replaced by a dash. Only Pag. is a printed column heading. Top ornament and bottom catchword are outside the list body. | Retain table/dashes/literal numbers, including first-row65. Markdown Nafn is an editorial column label, not a printed word; leader spacing is not reproduced. Omit ornament/catchword. G-R001's qualified r remains open; other damaged letters are outside this layout review. **Reviewed—open**, G-R001 retained. |
| [Printed235/PDF250](../source/Grasnytjar.pdf#page=250), `eftirmali.md`, items9–14 and bottom15) | Numerals9–14 precede text. Latin parentheticals, e.g. refrigerantes, are in contrasting Roman type; the item13 abbreviation is the G-D001 sign. Bottom15) previews the following item and is separate from body14. | Retain literal item numbers, inherited &c. display mapping, and omission of the preview numeral. Roman-type parentheticals remain plain in the current afterword. That is a declared loss of graphic distinction, not a claim of blackletter or source italics. **Reviewed—no open findings in these layout/representation features**; other words were not fully collated. |
| [Unnumbered PDF296](../source/Grasnytjar.pdf#page=296), `end-matter.md`, `Til Herr Conferentzraad Erichsen.` | An address leaf, not the letter's body. Herr is widely spaced, with a separate large display line below. There is no footnote or errata table on this leaf. | Retain plain running representation as a declared display-heading exception, without encoding spacing or lineation as bold. Do not mistake this check for review of the subsequent closing letter. **Reviewed—no open findings in these layout features**. No absence claim is made for errata elsewhere in the book. |

- **Representation:** Slanted Latin headings (PDF108/133) and upright Roman material (PDF250 parentheticals, PDF133 Galium boreale) are distinct source features. Current Markdown loses some of that distinction: the sampled plain phrases and address heading remain unchanged. This sample does not justify a general formatting substitution.
- **Before → after/status:** no transcription text change; declaration and audit updated. **Reviewed—open**, G-R001; its difficult r was not readjudicated without new evidence. The named layout checks are complete, with documented typographic loss. Whole-book typography, lexical readings elsewhere on these leaves and unselected end matter remain unreviewed. **Change reference:** Edition conventions and G-C002 comparison table.

### G-MED001 — remedy pilot topical branch

- **Date/reviewer/source/scope:** 2026-12-03, Codex. [Printed93/PDF108](../source/Grasnytjar.pdf#page=108), LXIII Hrafna-klucka, topical branch beginning `líka þat, at meria urtina`. 2300px full-page rendering from G-C001, plus 3200px crop x200/y1500/w1650/h550, no enhancement. The crop emphasizes the branch; the full page supplies its ending. This is a passage/field review, not full entry collation.
- **Visible evidence:** the text instructs crushing `urtina` and placing it `yfir haulin`, followed by a historical application to `allann þrota` and aim `til at eyda hønum og dreifa`. Those forms remain literal; their presence does not supply a modern diagnosis. The earlier oral preparation in mísu is a different branch and is not included in this record's materials or operations. The plant identity is reached through the existing indexed entry; no plant part or modern accepted taxon is supplied by the selected branch.
- **Editorial model/action:** add remedy `1b66bd87-53ba-5dac-a285-29d11bd34742` to [the remedy catalogue](../../../../catalogue/remedies.json), linked to source unit `f7199ee0-8acf-58cb-91bb-ef6825144597`. Materials, preparation, use, target and claimed aim each retain exact substring quotations. No quantity, schedule or attributed personal speaker is stated in the excerpt; leave those fields empty. Classification as a remedy claim and selection of a topical branch are project annotations, not source words or evidence of efficacy/folk transmission.
- **Method/status:** remedy fields are editorial groupings of literal quotations. **Reviewed—no open findings in the selected literal fields.** Transcription unchanged. **Change reference:** Remedy catalogue, record `1b66bd87-53ba-5dac-a285-29d11bd34742`.

### G-MED002 — remedy batch 2 oral preparation

- **Date/reviewer/source/scope:** 2026-12-03, Codex. [Printed93/PDF108](../source/Grasnytjar.pdf#page=108), LXIII. Reinspected the 1472×2300px full-page rendering, without enhancement. Coverage is the oral clause from `drepr orma i mønnum` through `dreka sídan;`, not the whole entry or page.
- **Visible evidence:** the first body paragraph has `drepr orma i mønnum, og er þá best ad seyda urtina i mísu, og dreka sídan;`. The page's line breaks are joined under the declared convention, and long ſ is represented by s. `urtina` and `mísu`, the preparation `seyda urtina i mísu`, and drinking `dreka sídan` are visible. The inherited literal dreka is retained, not silently rewritten. No damaged-letter finding in these selected spans.
- **Interpretation/policy:** remedy `d1cd141b-12e1-54cb-a2e7-f8aab77b88ee`, source unit `f7199ee0-8acf-58cb-91bb-ef6825144597`. The historical worm claim and adjacent oral preparation form one branch, separate from G-MED001 and the following qvidslitna menn report. Materials, target and operations group exact quotations. The text supplies no modern taxon, worm species, plant part, dose or timing. sídan indicates sequence.
- **Before → after/status:** historical text unchanged; one remedy annotation added in batch2. **Reviewed—no open findings in selected literal fields**; clinical efficacy, exact modern identification and folk transmission are outside the established evidence. Quantities and treatment schedule are unstated. Remaining entry branches and full-book coverage are not certified. **Change reference:** Remedy catalogue, record `d1cd141b-12e1-54cb-a2e7-f8aab77b88ee`.

### G-H001 — reported authority, warning and semantic deferral

- **Date/reviewer/rendering:** 2026-12-03, Codex. PDF24/147/148 rendered at 2400px long edge. PDF108’s 2300px full-page rendering from G-C001 is reused for the sleep phrase. Selected clauses only, not full collation of these leaves.
- **Named and anonymous reporting:** [IV, printed9/PDF24](../source/Grasnytjar.pdf#page=24), source unit `e9cd96bb-ad83-5c30-9c6f-fd54b118beaa`, `plant-entries.md`: `Zinche kallar þessa urt, þá allra bestu augna lækning` explicitly attributes that assessment to Zinche, conveyed by the body voice. The scan supports the name/attribution; no modern identification of Zinche is made. A separate paragraph says `hallda menn hollt`, an anonymous collective report; do not transfer either speaker to every neighbouring claim. High confidence in this limited discourse distinction.
- **Warning, adviser and case sequence:** [XCVI, printed132/PDF147](../source/Grasnytjar.pdf#page=147) and [printed133/PDF148](../source/Grasnytjar.pdf#page=148), source unit `31da678f-3e32-58e1-bb04-e5499fffad97`. Body warning `Løgr hennar er augum skadlegr`; human case follows advice `eptir rádum einhvers síns líka`, becomes `nærri blindr nockra` / `stund þar eptir`, then improves after stopping and applying nothing to the eyes. Preserve both leaves and temporal clauses. The text supports an attributed harmful-exposure anecdote, not an editorial endorsement or a finding of permanent complete blindness. A specific anonymous adviser is not sufficient evidence of widespread folk transmission. High confidence in warning/advice/sequence; exact duration, medical diagnosis, prevalence and modern causal mechanism are unstated.
- **Continued semantic deferral:** [LXIII, printed93/PDF108](../source/Grasnytjar.pdf#page=108), unit `f7199ee0-8acf-58cb-91bb-ef6825144597`, `Hún giørir svefn-letta menn, þá sem hana eta`. The phrase is visibly legible and describes a claimed ingestion-related effect; the selected context does not determine a precise modern sleep concept. Keep the existing deferral, rather than normalize to insomnia, excessive sleep or a treatment direction on that wording alone. No new symptom evidence/association is added. Specialist lexical/comparative evidence would be required before revisiting meaning.
- **Method/action/status:** applies the [historical-claims guide](../../../../catalogue/docs/attribution.md). The scan establishes what the edition reports, not clinical efficacy or the historical truth of the anecdote. Transcription and medical evidence unchanged; existing sleep-deferral ledger note supplemented with this bounded revisit. **Reviewed—open** for the sleep-term interpretation; the named reporting and anecdote distinctions are recorded without a new modern equivalence. **Change reference:** Attribution guide and existing sleep-term deferral.

**Comparative follow-up, 2026-12-03 (Codex; prompted by the project maintainer's proposed rousing interpretation).** These foreign-language names are plant-name equivalents printed in the entry, not translations of its sleep sentence. Det Danske Sprog- og Litteraturselskab, *Ordbog over det danske Sprog*, vol.26 (1952), [Vandkarse, senses1–2](https://ny.ordnet.dk/ods/ordbog/Vandkarse), records both Cardamine amara and Nasturtium officinale. This is directly relevant to the entry's mixed historical nomenclature, but cannot establish a unique modern taxon or the sleep meaning. Modern Norwegian [NAOB, brønnkarse, senses1–2 and etymology](https://naob.no/ordbok/br%C3%B8nnkarse), further warns against simple name matching: it distinguishes Rorippa palustris from a usage for engelskkarse and links the word to German Brunnenkresse/Danish brøndkarse. This modern comparison does not independently authenticate the book's 1783 Norwegian Vand-Karse usage.

Adam Lonicerus (Lonitzer), *Naturalis historiae opus novum*, book1, **Sisymbrium, printed114 recto–verso**, [CAMENA/MATEO institutional transcription](https://mateo.uni-mannheim.de/camenaref/lonitzer/loni1/books/lonitzer1_1.html), identifies its second kind as Nasturtium aquaticum, German Brunnkressen/Wasserkressen. Under **Extrinsecus** on114verso it ends: `Infusum capiti cum aceto, dormientes excitat.` Editorial translation: applied/poured onto the head with vinegar, it rouses sleepers. The paragraph treats two Sisymbrium kinds, the first associated with water mint; attribution of every final claim specifically to the second kind is not fully explicit. This is a historical rousing parallel, not an exact ingestion parallel, a verified source for Björn's wording, or evidence of efficacy. Consulted institutional transcription; its own notice reports no spell check, and the linked scan was not accessible in this pass. The online front matter also includes an explicitly identified later-edition title page; no edition year is inferred from that inserted image here.

**Assessment:** the project maintainer's wakefulness/rousing interpretation has comparative support and should be retained as a candidate. Exact lexical force (lighter sleep, reduced sleepiness or another closely related sense) remains open without a direct lexical or closer textual parallel. Do not classify this as a sedative claim, certify a modern species from the vernacular names, or replace the source phrase with a medical diagnosis. Historical transcription and catalogue classifications remain unchanged; spelling normalization and semantic interpretation must be decided separately.

### G-PUB001 — metadata audit and digitizer-cover credit

- **Date/reviewer/scope/source:** 2026-12-03, Codex. [modern digital cover/PDF1](../source/Grasnytjar.pdf#page=1), rendered at1600px long edge without enhancement; PDF metadata independently lists the same two credited names. Title-page publication fields reuse G-C001's PDF6 check. Only the library credit/publication metadata are in scope.
- **Visible evidence/before → after:** the cover's Höfundur block has Björn Halldórsson 1724–1794 and Jón Eiríksson 1728–1787. `transcription/front-matter.md` previously summarized only Björn under Höfundur. Append Jón's name/dates to that existing descriptive line, separated by an editorial semicolon (the cover uses a new line). This corrects an omitted library credit; it does not turn the modern cover into original1783 print or establish a sole editor's role for Jón.
- **Method/action:** source evidence supports the missing name; the methodology's paratext distinctions keep digitizer and historical publication credits separate. `book.json` gains source-backed title/publication fields and the separately identified digitizer credit, plus editorial/licence references.
- **Status:** **reviewed—no open findings in this credit/publication-field scope**; no full cover/title or book review claim. **Change reference:** Book metadata and digitizer-cover description.

### G-S001 — long s in the preface opening

- **Date/reviewer:** 2026-12-06, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`, with local documentation and publication changes.
- **Location/scope:** [unnumbered preface, PDF8](../source/Grasnytjar.pdf#page=8), `transcription/front-matter.md`: heading and opening clause through `at so komnu,`. Other occurrences on the page were not reviewed for s-form restoration.
- **Evidence:** the original PDF was rendered at 2400px long edge without enhancement. The heading’s medial s and the body initials/medial forms below have the tall ſ form, unlike the short final s in Lesarans, alldingards and lands-lag. The f in hefir has a distinct cross stroke.
- **Before → after:** `Lesarans` → `Leſarans`; `vestra` → `veſtra`; `sió-síduna` → `ſió-ſíduna`; `so` → `ſo`. Five glyph substitutions; wording, accents, word divisions and remaining characters unchanged. High confidence in these five forms; no competing reading identified in this scope.
- **Modern forms:** four occurrence records in [modern-spelling.csv](../../../modern-spelling.csv) give `Leſarans` → `Lesarans`, `her` → `hér`, `vid` → `við` and `ſo` → `svo`. These are editorial modern forms, kept separate from the transcription; they do not modernize the whole clause.
- **Policy/status:** the shared methodology now retains ſ where checked. Earlier records describe the s-only convention used at their dates. **Reviewed—no open findings in the five selected glyph readings.** Restoration elsewhere remains incomplete.
- **Change reference:** the front-matter heading/opening clause, occurrence table and separate SQLite modernization/search outputs.

### G-S002 — preface s-form review

- **Date/reviewer:** 2026-12-07, Codex; AI-assisted visual comparison, without an independent human reviewer.
- **Source/revision:** 1783 scan and SHA-256 in [book.json](../book.json), unchanged from G-S001; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26` with the source/modern-spelling separation added locally.
- **Scope:** [preface PDF8–15](../source/Grasnytjar.pdf#page=8), heading and body in `transcription/front-matter.md`. Catchwords, signatures and ornaments remain excluded under the shared methodology. This is an s-form comparison, not a new collation of every other character.
- **Evidence:** all eight pages rendered at 3000px long edge without enhancement; selected double-s groups and Roman/blackletter comparisons enlarged at 5000px. The original PDF is retained evidence. The tall forms are compared with short s and crossed f on the same leaves.

| PDF page | Additional s → ſ | Selected comparison |
| --- | ---: | --- |
| 8 | 13 | `þeſsum`, `íſlendſk`; short s retained in `lands-lag`. |
| 9 | 28 | `ómisſandi`, `þeſsum`; short s retained in `ørløgs-menn`. |
| 10 | 34 | `hrosſa`, `Þeſsara`; blackletter `Iſland` versus Roman `Islandicam`. |
| 11 | 31 | `Olafsſon`, `Íſlenſk`; Roman `Obſervatorum` also has a tall s. |
| 12 | 25 | `viſsu`, `Biſkups`; final short s retained in `Johanns`. |
| 13 | 27 | `Steindorsſon`, `ſídaſt`; final short s retained in `læknis`. |
| 14 | 24 | `bæklingſins`, `graſi`; short s retained in `gras-nyt` and Roman `lichenes`. |
| 15 | 9 | `leſarinn`, `grøſin`; short s retained in `heilshugar`. |

- **Before → after:** 191 additional s → ſ substitutions; 196 ſ forms in the preface including G-S001. All other characters, spelling, accents, punctuation and page-boundary divisions remain unchanged. The `ſs` and `sſ` groups follow the individual printed forms rather than a positional replacement rule.
- **Confidence/status:** high confidence in the selected allographs after enlargement; no unresolved s-form reading identified in this scope. **Reviewed—no open s-form findings in PDF8–15.** Other parts of the book remain outside this review.
- **Change reference:** front-matter preface, matching source contexts in the four modern-spelling records, generated reading copy and SQLite page/search output. The modern forms, occurrence IDs and character offsets are unchanged.

### G-S003 — body s-form review

- **Date/reviewer:** 2026-12-07, Codex; AI-assisted visual comparison, without an independent human reviewer.
- **Source/revision:** 1783 PDF and SHA-256 in [book.json](../book.json); working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Scope/evidence:** [PDF16–95, printed1–80](../source/Grasnytjar.pdf#page=16), body and headings in `transcription/plant-entries.md`, rendered at 2600px long edge without enhancement. The double-s heading on PDF22 was enlarged at 5000px. Catchwords and signatures remain excluded.
- **Before → after:** 1684 s → ſ substitutions; all other characters unchanged. Italic Latin includes `uliginoſum`, `Alſine`, `Euphraſia` and `criſpi`. PDF22 has `hroſsa`, contrasting with PDF10’s `hrosſa`; PDF34 has `meſſu`. PDF72 retains short s in `bú-smala`, contrasting with PDF30’s `ſmala`; PDF66 retains Roman `Islandicus` alongside blackletter `Iſlandſk`. PDF88 has `Olafsſonar`. These differences rule out a global positional replacement. Short final s remains, including Latin `fluviatilis` and `Anthemis`. Each checked occurrence follows its printed form.
- **Assessment:** high confidence in these substitutions after comparison with same-page s/f forms; no alternative glyph reading retained for the edited positions. No claim of checking every other character. Remaining pages are outside this scope. See the [shared methodology](../../../METHODOLOGY.md) for s forms and excluded page furniture.
- **Change reference:** body text, exact linked catalogue/ailment quotations, generated indexes and SQLite publication. IDs, interpretations and annotation spans are preserved.

### G-S004 — body s-form review, PDF96–100

- **Date/reviewer:** 2026-12-07, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF96–100, printed81–85](../source/Grasnytjar.pdf#page=96), headings and body in `transcription/plant-entries.md`, from the continuation `vid kølldu-ſyki` through `ſá ſem`. Each page rendered at 2600px long edge without enhancement; PDF98’s `allskyns` enlarged at 5200px. Catchwords, signatures and ornaments remain excluded.
- **Before → after:** 87 s → ſ substitutions: PDF96:10, PDF97:13, PDF98:23, PDF99:30, PDF100:11. Examples include `sifiar` → `ſifiar`, Latin `sempervivum` → `ſempervivum` and `Bursa pastoris` → `Burſa paſtoris`, and `hausti` → `hauſti`. Short s remains in `grøs`, `miøls`, `minus`, `Borrichius`, `allskyns`, `innvortis`, `Himis`, `Heimilis` and `Spids`. Same-page tall ſ, short s and f supply the glyph comparisons; enlargement confirms both short forms in `allskyns`. No positional substitution rule was applied.
- **Assessment/alternatives:** high confidence in the edited forms; no unresolved s-form alternative retained within this batch. All other characters and folded text are unchanged. This comparison does not establish a fresh collation of other characters; the earlier PDF10 `húsgángs` question remains outside this scope. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF96–100 body text and matching literal catalogue/ailment quotations, rebuilt indexes and SQLite. Source identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S005 — body s-form review, PDF101–105

- **Date/reviewer:** 2026-12-07, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF101–105, printed86–90](../source/Grasnytjar.pdf#page=101), headings and body in `transcription/plant-entries.md`, from `hefir vond fúa-ſár` through `líka verdr tilbúid braud af þeim.` Each page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after:** 110 s → ſ substitutions: PDF101:31, PDF102:27, PDF103:18, PDF104:17, PDF105:17. Examples include `velreynst` → `velreynſt`, `smyrsl` → `ſmyrſl`, Latin `palustris` → `paluſtris`, `Wiesen` → `Wieſen`, and `sarpurinn` → `ſarpurinn`. Short s remains in `steins` → `ſteins` (final s), `svíns` → `ſvíns` (final s), `fiós`, `hús`, `Tremelks`, `Dryas`, `munns`, `Cucubalus`, `græs` and `Hermans`. Tall and short forms were compared with f on each page; no positional substitution rule was applied.
- **Assessment/alternatives:** high confidence in these edited forms; no unresolved s-form alternative retained within this batch. All other characters and folded text are unchanged. Other character readings were not freshly collated; the PDF10 `húsgángs` question remains outside this scope. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF101–105 body text and matching literal catalogue/ailment quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S006 — body s-form review, PDF106–110

- **Date/reviewer:** 2026-12-07, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF106–110, printed91–95](../source/Grasnytjar.pdf#page=106), headings and body in `transcription/plant-entries.md`, LXII Hor-blaka through the opening of LXV Hreina. Every page rendered at 2600px long edge without enhancement; PDF109’s `Kreſſe` enlarged at 5200px. Catchwords, signatures and ornaments remain excluded.
- **Before → after:** 115 s → ſ substitutions: PDF106:18, PDF107:20, PDF108:20, PDF109:29, PDF110:28. Examples include `pressadr` → `preſsadr`, `siest` → `ſieſt`, `mísu` → `míſu`, `Kresse` → `Kreſſe`, and Latin `ramosissimus` → `ramoſiſſimus`. The enlarged double-s group has two tall forms. Short s remains in `Menianthes`, `Scharbocks`, `hallæris`, italic `Islandicum`, `blódslát`, `Vats`, `innvortis`, `Reens`, `Rensdyrs` and `Mus`. Printed s forms were compared with f on each page; no positional replacement rule was applied.
- **Assessment/alternatives:** high confidence in edited forms; no unresolved s-form alternative retained within this batch. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF106–110 body text, matching literal catalogue/ailment quotations and the two PDF108 remedy records in [remedies.json](../../../../catalogue/remedies.json), rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved. Earlier G-MED001/002 retain their dated readings as provenance.

### G-S007 — body s-form review, PDF111–115

- **Date/reviewer:** 2026-12-07, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF111–115, printed96–100](../source/Grasnytjar.pdf#page=111), headings and body in `transcription/plant-entries.md`, from the continuation `eda flókin birki-krecla` through `og i`. Every page rendered at 2600px long edge without enhancement; Roman `ſanguinis` on PDF114 enlarged at 5200px. Catchwords, signatures and ornaments remain excluded.
- **Before → after:** 107 s → ſ substitutions: PDF111:26, PDF112:22, PDF113:20, PDF114:23, PDF115:16. Examples include `afqvistud` → `afqviſtud`, `pallescens` → `palleſcens`, `vissi` → `viſsi`, `húdlaust` → `húdlauſt`, `Hrossa` → `Hroſsa`, `hrossa` → `hroſsa`, and Roman `sanguinis` → `ſanguinis`. PDF114–115’s first s in hrossa is tall and the second short, as on PDF22; PDF10’s contrasting `hrosſa` remains distinct. Latin `compresso` → `compreſſo` has two tall forms on PDF115. Short s remains in `grøs`, `pendulis`, `dags`, `græs`, `Ros`, `innvortis`, `Gunnerus`, `Hrís`, `hús`, `blóds`, `Fucus` and `liós`. Each form was compared with same-page s/f glyphs; no positional substitution rule was applied.
- **Assessment/alternatives:** high confidence in edited forms; no unresolved s-form alternative retained within this batch. Text length, folded text and all other characters are unchanged. This is not a fresh collation of other characters or medical interpretations. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF111–115 body text and matching literal catalogue/ailment quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S008 — body s-form review, PDF116–120

- **Date/reviewer:** 2026-12-07, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF116–120, printed101–105](../source/Grasnytjar.pdf#page=116), headings and body in `transcription/plant-entries.md`. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 105 s → ſ substitutions (PDF116:14, PDF117:26, PDF118:22, PDF119:20, PDF120:23). Examples include `saxatilis` → `ſaxatilis`, `muss` → `muſſ` (both forms tall, including the last letter, PDF117), `forsælu` → `forſælu`, `meinsemdir` → `meinſemdir` and `messu` → `meſſu`. Short s remains in `Rubus`, `Backs`, `mennils`, `martis`, `Skogs`, `manns`, `innvortis`, `þumlúngs` and `Jóns`. No positional substitution rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no unresolved s-form alternative retained within this batch. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF116–120 body text and matching literal catalogue/ailment quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S009 — body s-form review, PDF121–125

- **Date/reviewer:** 2026-12-07, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF121–125, printed106–110](../source/Grasnytjar.pdf#page=121), headings and body in `transcription/plant-entries.md`. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 104 s → ſ substitutions (PDF121:16, PDF122:22, PDF123:24, PDF124:21, PDF125:21). Examples include `húss` → `húſs` in the PDF121 body, `hlustar` → `hluſtar`, `ursinus` → `urſinus`, `mosar` → `moſar`, and `vesca` → `veſca`. Short s remains in `Hyrdis`, `ríkis`, `Utvortis`, `Jacobs`, `útvortis`, `nidrfalls`, `blóds` and `Gunnerus`. **Open transcription finding:** the PDF121 heading has an apparent extra tall s: scan `Húſs-laukr`, current `Hús-laukr`. A 5200px crop (`gras-121-hus.png` in the local review cache) distinguishes the tall and short forms. The heading is unchanged pending a separate length-changing correction with linked heading data; it is not an established source variant. This exception remains open. No positional substitution rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF121–125 body text and matching literal catalogue/ailment quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S010 — body s-form review, PDF126–130

- **Date/reviewer:** 2026-12-07, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF126–130, printed111–115](../source/Grasnytjar.pdf#page=126), headings and body in `transcription/plant-entries.md`. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 120 s → ſ substitutions (PDF126:21, PDF127:32, PDF128:23, PDF129:24, PDF130:20). Examples include `Olafsson` → `Olafsſon`, `Ketilsson` → `Ketilsſon`, `Islendsku` → `Iſlendſku`, `vesslis` → `veſſlis`, italic `Brassica` → `Braſſica`, and `crassissimo` → `craſſiſſimo`. Roman `est` → `eſt` contrasts with retained short s in `bis` and `mors` on PDF130. Short s also remains in `Magnús`, `tóbaks`, `einungis`, `canalicularis`, `olus`, `káls`, `Fucus`, `lichenoides` and `foliis`. No positional replacement rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF126–130 body text and matching literal catalogue/ailment quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S011 — body s-form review, PDF131–135

- **Date/reviewer:** 2026-12-07, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF131–135, printed116–120](../source/Grasnytjar.pdf#page=131), headings and body in `transcription/plant-entries.md`. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 112 s → ſ substitutions (PDF131:23, PDF132:25, PDF133:16, PDF134:19, PDF135:29). Examples include `Bistorta` → `Biſtorta`, `lausar` → `lauſar`, `leysiz` → `leyſiz`, `Kross` → `Kroſs` (both PDF133 headings), `selst` → `ſelſt`, `tenuissimus` → `tenuiſſimus`, and `hrossa` → `hroſsa`. Short s remains in `blódrás`, `Perles`, `hanns`, `Kotúns`, `Velants`, `qvaternis`, `Coralloides`, `nigricans`, `procumbens`, `lyngs`, `fódurs`, `Hrapps`, `ellds`, `neytis`, `tróds` and `hús`. PDF133’s plain Roman Galium boreale is unchanged. No positional replacement rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF131–135 body text and matching literal catalogue/ailment quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S012 — body s-form review, PDF136–140

- **Date/reviewer:** 2026-12-07, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF136–140, printed121–125](../source/Grasnytjar.pdf#page=136), headings and body in `transcription/plant-entries.md`. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 102 s → ſ substitutions (PDF136:17, PDF137:16, PDF138:16, PDF139:36, PDF140:17). Examples include `frosti` → `froſti`, `spons` → `ſpons`, `hemisphærico` → `hemiſphærico`, `Weisen` → `Weiſen`, `oss` → `oſs`, `margslags` → `margſlags`, `allslags` → `allſlags`, and `halsi` → `halſi`. Short s remains in `Gunnerus`, `lagarinns`, `Boletus`, `bovinus`, `Bülts`, `hanns`, `gras`, `Kúmens` and `mennils`; the second s of `spons` remains short. No positional replacement rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF136–140 body text and matching literal catalogue/ailment quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S013 — body s-form review, PDF141–145

- **Date/reviewer:** 2026-12-07, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF141–145, printed126–130](../source/Grasnytjar.pdf#page=141), headings and body in `transcription/plant-entries.md`. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 97 s → ſ substitutions (PDF141:21, PDF142:12, PDF143:23, PDF144:13, PDF145:28). Examples include `kemst` → `kemſt`, `Scorodoprasum` → `Scorodopraſum`, `Leysíngar` → `Leyſíngar`, `Byssus` → `Byſſus`, `Lysia` → `Lyſia`, `Græss` → `Græſs`, `mýsu` → `mýſu` and `feitasta` → `feitaſta`. Short s remains in `magans`, `rás`, `Cucubalus`, `acaulis`, `annars`, `hanns`, `Roalds`, `manns`, `mys`, `vulgaris`, `lys` and `gras`. The Yfiar reference and existing interpretation records are unchanged. No positional replacement rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF141–145 body text and matching literal catalogue/ailment quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S014 — body s-form review, PDF146–150

- **Date/reviewer:** 2026-12-07, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF146–150, printed131–135](../source/Grasnytjar.pdf#page=146), headings and body in `transcription/plant-entries.md`. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 107 s → ſ substitutions (PDF146:19, PDF147:22, PDF148:19, PDF149:24, PDF150:23). Examples include `þiádst` → `þiádſt`, `Parnassia` → `Parnaſſia`, `Høst` → `Høſt`, `skadlegr` → `ſkadlegr`, `leprosus` → `leproſus`, `crustaceus` → `cruſtaceus` and `flavescentibus` → `flaveſcentibus`. Short s remains in `dags`, `milltis`, `útvortis`, `fávís`, `einhvers`, `Lións`, `Leontopus`, `annars`, `Olavius`, `Saxatilis`, `imbricatus`, `referens` and Roman `Geographicus`. PDF147–148’s warning and anecdote retain their wording and interpretation. No positional replacement rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF146–150 body text and matching literal catalogue/ailment quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S015 — body s-form review, PDF151–155

- **Date/reviewer:** 2026-12-07, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF151–155, printed136–140](../source/Grasnytjar.pdf#page=151), headings and body in `transcription/plant-entries.md`. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 102 s → ſ substitutions (PDF151:25, PDF152:15, PDF153:23, PDF154:22, PDF155:17). Examples include `Crista` → `Criſta`, `Rassel` → `Raſſel`, `muss` → `muſſ` (PDF151), `Bartsia` → `Bartſia`, `Mýsa` → `Mýſa`, `Tusind` → `Tuſind`, `Tausendschön` → `Tauſendſchön`, `Zeitlosen` → `Zeitloſen` and `Unser` → `Unſer`. Short s remains in `Rhinanthus`, `Alectorolophus`, `sióds` → `ſióds` (final s), `pulmonarius`, `foliaceus`, `Pedicularis`, `Laus`, `vats`, `þessháttar`, `Lykills`, `Bellis`, `perennis`, `Lius`, `lykills`, `ølldúngis`, `útvortis` and `rás`. No positional replacement rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF151–155 body text and matching literal catalogue/ailment quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S016 — body s-form review, PDF156–160

- **Date/reviewer:** 2026-12-07, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF156–160, printed141–145](../source/Grasnytjar.pdf#page=156), headings and body in `transcription/plant-entries.md`. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 91 s → ſ substitutions (PDF156:27, PDF157:12, PDF158:14, PDF159:23, PDF160:15). Examples include hreinsaz → hreinſaz, skygna → ſkygna, Zostera → Zoſtera, sand → ſand, finnst → finnſt, Costa → Coſta, meyrastr → meyraſtr and sinubus → ſinubus. Short s remains in Gunnerus, hanns, Fucus, penniformis, kiarnans, nivalis, dædaleis and liós. No positional replacement rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF156–160 body text and matching literal catalogue/ailment quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S017 — body s-form review, PDF161–165

- **Date/reviewer:** 2026-12-07, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF161–165, printed146–150](../source/Grasnytjar.pdf#page=161), headings and body in `transcription/plant-entries.md`. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 93 s → ſ substitutions (PDF161:23, PDF162:14, PDF163:19, PDF164:19, PDF165:18). Examples include friósemi → frióſemi, qvidslitnum → qvidſlitnum, campestris → campeſtris, sendnu → ſendnu, Meistara → Meiſtara, spicatum → ſpicatum, Testiculos → Teſticulos and granulosos → granuloſos. Short s remains in vulgaris, Græs, eins, lións, Gunnerus, gagns, autumnalis, nivalis, Marmennills, Moos, Maris, Fucus, filiformis, annars, árs, Elymus, arenarius, gras and hanns. No positional replacement rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF161–165 body text and matching literal catalogue/ailment quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S018 — body s-form review, PDF166–170

- **Date/reviewer:** 2026-12-07, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF166–170, printed151–155](../source/Grasnytjar.pdf#page=166), headings and body in `transcription/plant-entries.md`. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 105 s → ſ substitutions (PDF166:28, PDF167:18, PDF168:19, PDF169:28, PDF170:12). Examples include afstada → afſtada, tólfstúng → tólfſtúng, utihúsum → utihúſum, geymslu → geymſlu, hausts → hauſts, Margslags → Margſlags, reisum → reiſum, útseydd → útſeydd and Anserina → Anſerina. Short s remains in hús, Kors, Græs, Hans, eins, þils, rás, græs, coacervatus, edulis, gras, reptans and Fingers. The existing sllagi spelling is retained as ſllagi; only its initial glyph was compared for this pass. No positional replacement rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF166–170 body text and matching literal catalogue/ailment quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S019 — body s-form review, PDF171–175

- **Date/reviewer:** 2026-12-07, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF171–175, printed156–160](../source/Grasnytjar.pdf#page=171), headings and body in `transcription/plant-entries.md`. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 107 s → ſ substitutions (PDF171:24, PDF172:23, PDF173:18, PDF174:23, PDF175:19). Examples include seyddar → ſeyddar, reistu → reiſtu, rásina → ráſina, Músar → Múſar, Pilosella → Piloſella, ásetz → áſetz, lystugasta → lyſtugaſta, askefarvede → aſkefarvede and cæspitosus → cæſpitoſus. PDF174 muss has two tall forms, muſſ. Short s remains in brauds, elldis, innvortis, Gunnerus, alls, penings, muris, Muus, Maus, oxycoccos, Myrtillus, repens, hollds, acaulis and Scirpus. No positional replacement rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF171–175 body text and matching literal catalogue/ailment quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S020 — body s-form review, PDF176–180

- **Date/reviewer:** 2026-12-07, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF176–180, printed161–165](../source/Grasnytjar.pdf#page=176), headings and body in `transcription/plant-entries.md`. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 88 s → ſ substitutions (PDF176:23, PDF177:13, PDF178:11, PDF179:23, PDF180:18). Examples include sefi → ſefi, svardlaus → ſvardlaus, Nesseln → Neſſeln, grosse → groſſe, hraustr → hrauſtr, tvisvar → tviſvar, sessum → ſeſsum, sængum → ſængum and Acetosa → Acetoſa. Short s remains in hús, pláts, lands, Steingríms, høns, Jóns, annars, eins, penings, officinalis, Napus, fædis, Olafs and didymus. No positional replacement rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF176–180 body text and matching literal catalogue/ailment quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S021 — body s-form review, PDF181–185

- **Date/reviewer:** 2026-12-07, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF181–185, printed166–170](../source/Grasnytjar.pdf#page=181), headings and body in `transcription/plant-entries.md`. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 106 s → ſ substitutions (PDF181:22, PDF182:20, PDF183:15, PDF184:17, PDF185:32). Examples include rusticanus → ruſticanus, skynsamlega → ſkynſamlega, mustardr → muſtardr, Qveisu → Qveiſu, suillus → ſuillus, skársta → ſkárſta and súrsa → ſúrſa. An enlarged 5200px crop of PDF182 confirms hrossa → hrosſa: first s short, second tall, unlike hroſsa on PDF114–115. Short s remains in gras, Raphanus, áláts, kiøts, hollds, magans, vats, miøls, brauds, Fucus, loreus, Boletus, luteus, Agaricus, Aphelens, Fungus, Pils and eins. No positional replacement rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF181–185 body text and matching literal catalogue/ailment quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S022 — body s-form review, PDF186–190

- **Date/reviewer:** 2026-12-07, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF186–190, printed171–175](../source/Grasnytjar.pdf#page=186), headings and body in `transcription/plant-entries.md`. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 106 s → ſ substitutions (PDF186:20, PDF187:27, PDF188:19, PDF189:15, PDF190:25). Examples include Qvitsch → Qvitſch, matsleifa → matſleifa, heimskum → heimſkum, grunsamar → grunſamar, Borussorum → Boruſſorum, hørundsins → hørundſins, Sandstær → Sandſtær, europæisk → europæiſk and Sarsaparil → Sarſaparil. Short s remains in Sorbus, alls, eins, kyns, vats, Guds, dæmis, annars, nockurs, Holcus, odoratus, Gras, Græs, gras, manns, hrís, procumbens and fódurs. No positional replacement rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF186–190 body text and matching literal catalogue/ailment quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S023 — body s-form review, PDF191–195

- **Date/reviewer:** 2026-12-07, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF191–195, printed176–180](../source/Grasnytjar.pdf#page=191), headings and body in `transcription/plant-entries.md`. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 117 s → ſ substitutions (PDF191:23, PDF192:23, PDF193:18, PDF194:29, PDF195:24). Examples include Sarsaparils → Sarſaparils, sandstør → ſandſtør, sælendska → ſælendſka, hulstr → hulſtr, spiøll → ſpiøll, Burstar → Burſtar, Kiærsælting → Kiærſælting and ofseltu → ofſeltu. Short s remains in Gunnerus, milltis, eingis, ábylis, hanns, tytlings, vidis, Napellus, invortis, útvortis, lús, manns, lands, alls, gras and repens. No positional replacement rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF191–195 body text and matching literal catalogue/ailment quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S024 — PDF121 heading correction

- **Date/reviewer:** 2026-12-07, Codex; AI visual comparison, without independent human checking.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF121, printed106](../source/Grasnytjar.pdf#page=121), `transcription/plant-entries.md`, heading LXXIII; four linked `body_plant` fields in [Latin cross-references](latin-crossreferences.csv).
- **Before → after/evidence:** `Hús-laukr.` → `Húſs-laukr.`. The 5200px heading crop shows a tall ſ between ú and short s; the body on the same page reads `húſs-lauki`. This corrects a missing transcription letter and resolves G-S009’s open heading finding. The register transcription’s separate `Hús-laukr` form on PDF258 remains unchanged pending its own scan review.
- **Assessment/alternatives:** high confidence; a single short s omits the visible tall glyph. This one-character insertion is separate from the length-preserving s-form batches. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** corrected heading, four literal body labels, generated plant names/indexes and SQLite; numbered entry73 retains plant ID `35133040-aff4-55a3-9bbb-12056d313d2d`. No annotation span intersects the heading. Historical assessments and register references retain their wording.

### G-S025 — body s-form review, PDF196–200

- **Date/reviewer:** 2026-12-07, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF196–200, printed181–185](../source/Grasnytjar.pdf#page=196), headings and body in `transcription/plant-entries.md`. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 109 s → ſ substitutions (PDF196:16, PDF197:22, PDF198:26, PDF199:14, PDF200:31). Examples include qvistar → qviſtar, Wasser → Waſſer, lacustris → lacuſtris (Roman type), angustifolia → anguſtifolia, exsuccum → exſuccum, exsucca → exſucca, Englismanna → Engliſmanna and vissan → viſsan. Short s remains in Juncus, Schænus, Græs, Gras, Scirpus, Gunnerus, hús, árs, brauds, coronopus, innvortis, gras, eins, Erichs, Skiørbugs, græs, káls and líkamans. No positional replacement rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF196–200 body text and matching literal catalogue/ailment quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S026 — body s-form review, PDF201–205

- **Date/reviewer:** 2026-12-07, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF201–205, printed186–190](../source/Grasnytjar.pdf#page=201), headings and body in `transcription/plant-entries.md`. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 112 s → ſ substitutions (PDF201:19, PDF202:40, PDF203:18, PDF204:16, PDF205:19). Examples include Nostoc → Noſtoc, hættalaust → hættalauſt, sást → ſáſt, destillerad → deſtillerad, lanuginosa → lanuginoſa, Vass → Vaſs, Fisk → Fiſk, Vask → Vaſk, kostadi → koſtadi and Gersck → Gerſck. Short s remains in gelidus, Flos, gras, innvortis, útvortis, vats, raks, dags, Herres, elldis, lands, Ranunculus and acris. No positional replacement rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF201–205 body text and matching literal catalogue/ailment quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S027 — body s-form review, PDF206–210

- **Date/reviewer:** 2026-12-07, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF206–210, printed191–195](../source/Grasnytjar.pdf#page=206), headings and body in `transcription/plant-entries.md`. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 132 s → ſ substitutions (PDF206:23, PDF207:28, PDF208:30, PDF209:21, PDF210:30). Examples include Sólsequia → Sólſequia, ursi → urſi, hreinsadr → hreinſadr, seydslu → ſeydſlu, saccharifera → ſaccharifera, líkhamsins → líkhamſins, Landphysicus → Landphyſicus and Pálsson → Pálsſon (5200px crop confirms first s short, second tall). Short s remains in manns, eins, Arbutus, caulibus, procumbentibus, foliis, integerrimis, lyngs, tóbaks, ríkis, Jackas, annars, Fucus, rás, hrós, blóds, ciliatus and reticularis. No positional replacement rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF206–210 body text and matching literal catalogue/ailment quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S028 — body s-form review, PDF211–215

- **Date/reviewer:** 2026-12-07, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF211–215, printed196–200](../source/Grasnytjar.pdf#page=211), headings and body in `transcription/plant-entries.md`. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 111 s → ſ substitutions (PDF211:28, PDF212:21, PDF213:22, PDF214:15, PDF215:25). Examples include løgfesti → løgfeſti, sølvamædur → ſølvamædur, skøpud → ſkøpud, briøskleg → briøſkleg, leysing → leyſing, løkustu → løkuſtu and forsión → forſión. Short s remains in ís, Coralloides, Patreks, Krans, Græs, eins, rás, útvortis, gras, hans, flís, manns, árs and tróds. PDF215 missir is miſsir, with second s short. No positional replacement rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF211–215 body text and matching literal catalogue/ailment quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S029 — body s-form review, PDF216–220

- **Date/reviewer:** 2026-12-07, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF216–220, printed201–205](../source/Grasnytjar.pdf#page=216), headings and body in `transcription/plant-entries.md`. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 137 s → ſ substitutions (PDF216:21, PDF217:28, PDF218:23, PDF219:41, PDF220:24). Examples include Scabiosa → Scabioſa, Reisu → Reiſu, spækiur → ſpækiur, ødruvísi → ødruvíſi, gallsins → gallſins, hressandi → hreſsandi, Astrantia → Aſtrantia, Magistrantia → Magiſtrantia and misst → miſſt. Short s remains in Diævels, Abbis, Teufels, annars, dags, vulgaris, fædis, blóds, miøls, innanlands, erlendis, falls and gagns. PDF219 Olafsson has Olafsſon, with first s short. No positional replacement rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF216–220 body text and matching literal catalogue/ailment quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S030 — body s-form review, PDF221–225

- **Date/reviewer:** 2026-12-07, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF221–225, printed206–210](../source/Grasnytjar.pdf#page=221), headings and body in `transcription/plant-entries.md`. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 106 s → ſ substitutions (PDF221:24, PDF222:22, PDF223:23, PDF224:12, PDF225:25). Examples include skadsømu → ſkadſømu, Bursnell → Burſnell, limosa → limoſa, ymsum → ymſum, hestr → heſtr, grasid → graſid, Osmunda → Oſmunda and afrásir → afráſir. Short s remains in magans, vats, rás, manns, græs, Ledgræs, annars, penings, bragds, miøls, eins, Græs, Tís, gras, mas, frondibus, bipennatis, hanns, alls, Gunnerus, malts, grøs, albus, perforatus, maximus, líkamans, útvortis, Ranunculus, aqvaticus, capillaceus and Vas. No positional replacement rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF221–225 body text and matching literal catalogue/ailment quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S031 — body s-form review, PDF226–230

- **Date/reviewer:** 2026-12-07, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF226–230, printed211–215](../source/Grasnytjar.pdf#page=226), headings and body in `transcription/plant-entries.md`. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 115 s → ſ substitutions (PDF226:20, PDF227:29, PDF228:20, PDF229:26, PDF230:20). Examples include sneidir → ſneidir, síki → ſíki, Tausendblad → Tauſendblad, minsta → minſta, kosti → koſti, Flest → Fleſt, ásaudar → áſaudar, eqviseti → eqviſeti, serlegu → ſerlegu, sky → ſky, ásvik → áſvik, Cerastium → Ceraſtium and arvensis → arvenſis. Short s remains in Veneris, læknis, innvortis, útvortis, Utvortis, humalls, Vargs, Scirpus, rumpes, annars, Vats, Anagallis, Theodorus, miøls, eins, falls and Innvortis. No positional replacement rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF226–230 body text and matching literal catalogue/ailment quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S032 — body s-form review, PDF231–235

- **Date/reviewer:** 2026-12-07, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF231–235, printed216–220](../source/Grasnytjar.pdf#page=231), headings and body in `transcription/plant-entries.md`. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 92 s → ſ substitutions (PDF231:17, PDF232:23, PDF233:20, PDF234:17, PDF235:15). Examples include sannara → ſannara, Hønse → Hønſe, segaz → ſegaz, kynsins → kynſins, himneskr → himneſkr, spaurr → ſpaurr, Talistrum → Taliſtrum, sagnir → ſagnir, skerpa → ſkerpa, sligadar → ſligadar, Bustleik → Buſtleik, norsk → norſk, Islendskt → Iſlendſkt, Dønskunni → Dønſkunni, Danskir → Danſkir, smalans → ſmalans, spicata → ſpicata, oppositifolia → oppoſitifolia and Dusk → Duſk. Short s remains in innvortis, útvortis, Græs, Gras, eins, Hæns, framfæris, Velants, officinalis, Vendings, Nardus, Welangs, velants, Flesme, Ehrenpreis, Ærenpriis, prís, vats and lendis. No positional replacement rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF231–235 body text and matching literal catalogue/ailment quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S033 — body s-form review, PDF236–240

- **Date/reviewer:** 2026-12-07, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF236–240, printed221–225](../source/Grasnytjar.pdf#page=236), headings and body in `transcription/plant-entries.md`. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 91 s → ſ substitutions (PDF236:24, PDF237:24, PDF238:14, PDF239:13, PDF240:16). Examples include racemosis → racemoſis, audfengnast → audfengnaſt, lesa → leſa, skygnir → ſkygnir, smáum → ſmáum, skaraz → ſkaraz, hrósad → hróſad, geitaskóf → geitaſkóf, serpens → ſerpens, præmorsum → præmorſum, sialft → ſialft, synir → ſynir and Leysinga → Leyſinga. PDF237 Mossa has two tall forms, Moſſa. Short s remains in floribus, læknis, liós, parietinus, imbricatus, Huus, Muus, brynis, lyngs, gras, Mus, græs, æqvalis, Fucus, dichotomus and einhvørslags. No positional replacement rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF236–240 body text and matching literal catalogue/ailment quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S034 — body s-form review, PDF241–245

- **Date/reviewer:** 2026-12-07, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF241–245, printed226–230](../source/Grasnytjar.pdf#page=241), headings and body in `transcription/plant-entries.md`. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 117 s → ſ substitutions (PDF241:29, PDF242:19, PDF243:25, PDF244:22, PDF245:22). Examples include froste → froſte, allvídast → allvídaſt, ósmeck → óſmeck, Þursa → Þurſa, egestitii → egeſtitii, nafnsins → nafnſins, annarsstadar → annarsſtadar, bregst → bregſt, selaginoides → ſelaginoides, Busk → Buſk, incisis → inciſis, Synegenesia → Synegeneſia, Freisam → Freiſam, vulgatissimus → vulgatiſſimus, vesiculis → veſiculis and angustis → anguſtis. PDF245 hrossa is hrosſa, first s short and second tall. Short s remains in kyns, Elldsneytis, árs, utanlands, hanns, hagans, Fucus, abies, ellds, neytis, eins, vidis, gras, foliis, oblongis, flos, Trinitatis, Stifmoders, Stifmoers, Dreifaltigkeits, innvortis, barbatus, ramentaceus, Ros, Fungus, agaricus, liós, dichotomus, coriaceis and fimbriatis. No positional replacement rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF241–245 body text and matching literal catalogue/ailment quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S035 — body s-form review, PDF246–246

- **Date/reviewer:** 2026-12-07, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF246–246, printed231–231](../source/Grasnytjar.pdf#page=246), headings and body in `transcription/plant-entries.md`. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 14 s → ſ substitutions (PDF246:14). The final plant-entry page restores matskapan → matſkapan and telst → telſt alongside the other visually confirmed forms. Short s remains in fulls, marikiarnans, eins, elldis, manns and húngurs. This completes the body s-form pass through printed231; the afterword and registers remain separate review scopes. No positional replacement rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF246–246 body text and matching literal catalogue/ailment quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S036 — afterword s-form review, PDF247–250

- **Date/reviewer:** 2026-12-07, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF247–250](../source/Grasnytjar.pdf#page=247), headings and text in `transcription/eftirmali.md`. Printed locators: PDF247: printed page 132 [sic]; PDF248: printed page 133 [sic]; PDF249: printed page 234; PDF250: printed page 235. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 84 s → ſ substitutions (PDF247:22, PDF248:22, PDF249:24, PDF250:16). The afterword begins with printed132 and133 on PDF247–248, followed by printed234–235 on PDF249–250. Restorations include adstringentes → adſtringentes, skirbiúgr → ſkirbiúgr, brióstveiki → brióſtveiki, kraftaleysi → kraftaleyſi, aromatiska → aromatiſka, rensli → renſli, vessar → veſsar, sangviniskir → ſangviniſkir, vessunum → veſsunum, skarpor → ſkarpor and antiverminosæ → antiverminoſæ. Short s remains in holdsveiki, hlandrás, vats, reynis, lichenes, pectorales, expectorantes, Cordiales, líkamans, eins, aperientes, manns, magans, útvortis, refrigerantes, blóds, milltis, anis and kúmens. Existing editorial page-boundary note remains unchanged. No positional replacement rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF247–250 source text and matching literal linked quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S037 — afterword s-form review, PDF251–253

- **Date/reviewer:** 2026-12-07, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF251–253](../source/Grasnytjar.pdf#page=251), headings and text in `transcription/eftirmali.md`. Printed locators: PDF251: printed page 136 [sic]; PDF252: printed page 137 [sic]; PDF253: printed page 238. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 85 s → ſ substitutions (PDF251:28, PDF252:29, PDF253:28). The remaining afterword pages carry printed136,137 and238. Restorations include fóstran → fóſtran, strandkál → ſtrandkál, lísia → líſia, hellstar → hellſtar, hrædslu → hrædſlu, antiscorbuticæ → antiſcorbuticæ, blódsins → blódſins, mastigatoriæ → maſtigatoriæ, mustards → muſtards, Vesicatoriæ → Veſicatoriæ, sóleyg → ſóleyg, Historia → Hiſtoria, qvadst → qvadſt, forsøgnum → forſøgnum and Jussieu → Juſſieu. Short s remains in gras, útvortis, innvortis, holdsveikum, falls, apophlegmatizantes, minnis, vats, anis, Aphelens, Bernards, urtagards and Kóngs. The afterword s-form pass is complete; historical medical classifications and quantities retain their wording. No positional replacement rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF251–253 source text and matching literal linked quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S038 — register s-form review, PDF254–258

- **Date/reviewer:** 2026-12-07, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF254–258](../source/Grasnytjar.pdf#page=254), headings and text in `transcription/indexes.md`. PDF254–258 are unnumbered register pages. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 55 s → ſ substitutions (PDF254:9, PDF255:4, PDF256:11, PDF257:20, PDF258:11). The opening Icelandic register pages restore Registr → Regiſtr, framanskrifud → framanſkrifud, íslendsk → íſlendſk, soleyg → ſoleyg, Fysi → Fyſi, sifar → ſifar, lokasiódr → lokaſiódr and steppa → ſteppa. PDF258 distinguishes Hroſſa-puntr (two tall forms) from Hrosſa-þang (first short, second tall); a 5200px crop confirms both. Short s remains in Argrióts, Balldurs, grøs, gras, Eireks, rós, Velandsurt, Brønugrøs, Gras, Hyrdis and Jakobs. The same crop shows a missing tall letter in the earlier Hús-laukr register transcription; that insertion is reserved for a separate correction record, following body-heading correction G-S024. No positional replacement rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF254–258 source text and matching literal linked quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S039 — missing letter in the PDF258 register entry

- **Date/reviewer:** 2026-12-07, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF258](../source/Grasnytjar.pdf#page=258), unnumbered Icelandic register, entry73 in `transcription/indexes.md`.
- **Before → after/evidence:** `Hús-laukr` → `Húſs-laukr`, one inserted letter. The scan rendered at 2600px and a 5200px crop (`gras-258-detail.png` in the local review cache) show a tall ſ before short s. The body heading independently reads `Húſs-laukr` on PDF121, corrected in G-S024. This resolves G-S038’s missing-letter finding; the earlier single-s transcription was an omission, not a source variant.
- **Assessment/alternatives:** high confidence; retaining the single short s would omit a visible stem. The inserted letter changes this page’s text length by one. No localized annotation overlaps the register entry; no curated quotation or Latin cross-reference row cites this Icelandic register entry. All existing entry identifiers remain unchanged. See the [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF258 register entry73 and rebuilt reading copy, indexes and SQLite. Separate from s → ſ substitution totals; G-S024’s earlier register deferral remains provenance.

### G-S040 — register s-form review, PDF259–263

- **Date/reviewer:** 2026-12-07, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF259–263](../source/Grasnytjar.pdf#page=259), headings and text in `transcription/indexes.md`. Printed locators: PDF259: unnumbered; PDF260: unnumbered; PDF261: unnumbered; PDF262: unnumbered; PDF263: unnumbered. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 71 s → ſ substitutions (PDF259:18, PDF260:14, PDF261:10, PDF262:13, PDF263:16). Icelandic register restorations include veslis → veſlis, balsam → balſam, sura → ſura, Lisia → Liſia, most → moſt, soley → ſoley, blomstr → blomſtr and Solseqvia → Solſeqvia. PDF259 prints Kroſſ in both Kroſſ-madra and Kroſſ-urt, with both s forms tall, unlike the body heading Kroſs on PDF133. PDF262 prints Hrosſa-puntr, first s short and second tall, distinct from PDF258 Hroſſa-puntr. Short s remains in gras, Kotuns, Velantsurt, Lións, Lykils, grøs, mennils, mennills, Olafs and Rifhrís. Source cross-reference numbers are preserved. No positional replacement rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF259–263 source text and matching literal linked quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S041 — register s-form review, PDF264–265

- **Date/reviewer:** 2026-12-08, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF264–265](../source/Grasnytjar.pdf#page=264), headings and text in `transcription/indexes.md`. Printed locators: PDF264: unnumbered; PDF265: unnumbered. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 32 s → ſ substitutions (PDF264:16, PDF265:16). The final Icelandic register pages restore Tiss → Tiſſ and skyafall → ſkyafall alongside the visually confirmed forms of siá, stør, súra, sóleyg, sef, mosi, Leysinga, sly, þursa, skegg and sveppr. Short s remains in gras, grøs, Vargs, Vats, Velants and Umfedmings. The Icelandic register s-form pass is complete. Yfiar and its existing reading evidence are retained without reinterpretation. No positional replacement rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF264–265 source text and matching literal linked quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S042 — register s-form review, PDF266–270

- **Date/reviewer:** 2026-12-08, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF266–270](../source/Grasnytjar.pdf#page=266), headings and text in `transcription/indexes.md`. Printed locators: PDF266: unnumbered; PDF267: unnumbered; PDF268: unnumbered; PDF269: unnumbered; PDF270: unnumbered. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 43 s → ſ substitutions (PDF266:7, PDF267:10, PDF268:13, PDF269:5, PDF270:8). The Latin register begins here. Restorations include látínsk → látínſk, Acetosa → Acetoſa, salutiferum → ſalutiferum, arvestris → arveſtris, sylvestris → ſylveſtris, Brassica → Braſſica, Byssus → Byſſus, pallescens → palleſcens, Cerastium → Ceraſtium, Eqvisetum → Eqviſetum, Evphrasia → Evphraſia and vesicularis → veſicularis. Short s remains in Abies, vulgaris, Agaricus, Alectorolophus, Anagallis, Anthemis, peploides, Arbutus, muris, Bellis, procumbens, Boletus, luteus, pallidus, bovinus, Caryophyllus, marinus, fluviatilis, canolicularis, Coralloides, Coronopus, Crepitus, Cucubalus, acaulis, Dens, leonis, Dryas, Elymus, arenarius, mas, Flos and Fucus. Matching printed-name and literal expanded-name spans in the Latin cross-reference table are transported; analytical expansions absent from the printed span are retained. No positional replacement rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF266–270 source text and matching literal linked quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S043 — register s-form review, PDF271–275

- **Date/reviewer:** 2026-12-08, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF271–275](../source/Grasnytjar.pdf#page=271), headings and text in `transcription/indexes.md`. Printed locators: PDF271: unnumbered; PDF272: unnumbered; PDF273: unnumbered; PDF274: unnumbered; PDF275: unnumbered. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 49 s → ſ substitutions (PDF271:11, PDF272:4, PDF273:10, PDF274:12, PDF275:12). Latin register restorations include latissimo → latiſſimo, Borussorum → Boruſſorum, esculenti → eſculenti, esulentus → eſulentus, Islandicus → Iſlandicus, saxalitis → ſaxalitis, Linagrostis → Linagroſtis, siliqvosa → ſiliqvoſa, sempervirens → ſempervirens, odoratissima → odoratiſſima, persicaria → perſicaria and racemosa → racemoſa. PDF272 Roman Iſlandicus has a tall form, unlike body PDF66 Islandicus. G-R001’s candidate text is transported as fruticuloſus with its uncertainty and Unicode reading offsets retained; the two existing annotation-export test lookups now use that literal form. Short s remains in Fucus, penniformis, filiformis, ciliatus, dichotomus, barbatus, Fungus, campanulatus, autumnalis, Flos, Trinitatis, Paris, Holcus, odoratus, Iuncus, Iuniperus, Leontopus, foliaceus, imbricatus, perforatus, foliis, maris, Menianthes, rangiferinus, catharticus, clavatus, Scorpioides, Myrtillus, repens, Napus, Nardus, Olus, Orchis, Pes, Pedicularis, vulgaris, reptans, Pteris, Ranunculus and nivalis. Matching Latin cross-reference literal spans are transported; analytical expansions and printed reference numbers remain separate. No positional replacement rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF271–275 source text and matching literal linked quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S044 — register s-form review, PDF276–279

- **Date/reviewer:** 2026-12-08, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF276–279](../source/Grasnytjar.pdf#page=276), headings and text in `transcription/indexes.md`. Printed locators: PDF276: unnumbered; PDF277: unnumbered; PDF278: unnumbered; PDF279: unnumbered. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 26 s → ſ substitutions (PDF276:11, PDF277:7, PDF278:5, PDF279:3). The Latin register concludes with restorations including Rosa → Roſa, crispus → criſpus, succisa → ſucciſa, Sisimbrium → Siſimbrium, Nostoch → Noſtoch and Zostera → Zoſtera. PDF278 Thlaspi retains short s, unlike body Thlaſpi; PDF277 islandicum also retains short s. Short s remains in Ranunculus, acris, aqvaticus, Raphanus, Rhinantus, Ros, Rubus, acutus, foliis, orbiculatis, vulgaris, repens, Schoenus, Scirpus, majus, acaulis, Sorbus, Suillus, veneris, Thymus, urens, oxycoccos, officinalis, anagallis, acalis and Vitis. The literal register forms and corresponding Latin cross-reference spans are updated without revising analytical expansions or source reference numbers. No positional replacement rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF276–279 source text and matching literal linked quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S045 — register s-form review, PDF280–284

- **Date/reviewer:** 2026-12-08, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF280–284](../source/Grasnytjar.pdf#page=280), headings and text in `transcription/indexes.md`. Printed locators: PDF280: unnumbered; PDF281: unnumbered; PDF282: unnumbered; PDF283: unnumbered; PDF284: unnumbered. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 49 s → ſ substitutions (PDF280:9, PDF281:4, PDF282:15, PDF283:11, PDF284:10). The subject register opens with restorations including smyrsl → ſmyrſl, Friósemi → Frióſemi, Blódskerpu → Blódſkerpu, Blódspyu → Blódſpyu, Briósta → Brióſta, Dreysandi → Dreyſandi, Eymstr → Eymſtr, Fóstri → Fóſtri, Frosti → Froſti, asár → aſár, sendingar → ſendingar and Geldsauda → Geldſauda. Short s remains in Blódrás, Blóds, Brauds, hús and Flís. Modern table header Tilvísun is outside printed wording and unchanged. Source register locators and complaint descriptions are preserved. No positional replacement rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF280–284 source text and matching literal linked quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S046 — register s-form review, PDF285–289

- **Date/reviewer:** 2026-12-08, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF285–289](../source/Grasnytjar.pdf#page=285), headings and text in `transcription/indexes.md`. Printed locators: PDF285: unnumbered; PDF286: unnumbered; PDF287: unnumbered; PDF288: unnumbered; PDF289: unnumbered. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 55 s → ſ substitutions (PDF285:10, PDF286:15, PDF287:8, PDF288:9, PDF289:13). Subject register restorations include lífsyki → lífſyki, Herdsluvatn → Herdſluvatn, Hósta → Hóſta, Hreinsandi → Hreinſandi, Húdlaust → Húdlauſt, Hæsi → Hæſi, Hænsa → Hænſa, Klyster → Klyſter, Lífsyki → Lífſyki, Losta → Loſta and Lúsum → Lúſum. Short s remains in Holds, Hæns, penings and falls. Open transcription finding on PDF287: current tøssingar in Juck til tøssingar differs from the enlarged scan, which appears to read iðyſingar. Because the letter sequence requires separate collation rather than two aligned s-form substitutions, that word remains unchanged; the 5200px crop gras-287-tossingar-wide.png records the evidence. The edited positions are otherwise unambiguous. Modern table labels and source reference numbers remain unchanged. No positional replacement rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF285–289 source text and matching literal linked quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S047 — register s-form review, PDF290–294

- **Date/reviewer:** 2026-12-08, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF290–294](../source/Grasnytjar.pdf#page=290), headings and text in `transcription/indexes.md`. Printed locators: PDF290: unnumbered; PDF291: unnumbered; PDF292: unnumbered; PDF293: unnumbered; PDF294: unnumbered. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 58 s → ſ substitutions (PDF290:22, PDF291:6, PDF292:9, PDF293:10, PDF294:11). Subject register restorations include Meidsl → Meidſl, Mosa → Moſa, Músa → Múſa, Must → Muſt, Nasa → Naſa, Osta → Oſta, Ølsyki → Ølſyki, Ristil → Riſtil, Sidusting → Siduſting, Skinnsprettur → Skinnſprettur, Slensyki → Slenſyki, Svefnleysi → Svefnleyſi and Sídustíng → Síduſtíng. Short s remains in Miltis, tóbaks, falls, Ofáts, blóds, liós, Skilnings, hollds, manns, Tóbaks, hús and Vats. Modern table labels and printed reference numbers remain unchanged. No positional replacement rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF290–294 source text and matching literal linked quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S048 — register and end-matter s-form review, PDF295–299

- **Date/reviewer:** 2026-12-08, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF295–299](../source/Grasnytjar.pdf#page=295), headings and text in `transcription/indexes.md`, `transcription/end-matter.md`. Printed locators: PDF295: unnumbered; PDF296: unnumbered; PDF297: unnumbered; PDF298: unnumbered; PDF299: unnumbered. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 50 s → ſ substitutions (PDF295:14, PDF296:1, PDF297:0, PDF298:18, PDF299:17). PDF295 concludes the subject register; PDF296–299 begin the dedication. Restorations include Vidſmiør, Viſkur, Viſnun, Þorſta, þverſkorna, Erichſen, opkomſt, hugſa, ſýna, ſkipan, vidſtødulauſrar, vanſt, ſtarfſemi, yfirſkodan, trauſti and Halldórsſon. Enlarged PDF299 crops confirm þeſsi with second s short, and Halldórsſon with first s short. Saudlauksdal and Patriksfiørd retain short s, as do hans, eins, pennans, verdugs and Þess. PDF297 has no printed text; its editorial description is unchanged. Modern labels and source reference numbers are retained.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF295–299 source text and matching literal linked quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S049 — end-matter s-form review, PDF300–305

- **Date/reviewer:** 2026-12-08, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF300–305](../source/Grasnytjar.pdf#page=300), headings and text in `transcription/end-matter.md`. Printed locators: PDF300: unnumbered; PDF301: unnumbered; PDF302: unnumbered; PDF303: unnumbered; PDF304: unnumbered; PDF305: unnumbered. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 21 s → ſ substitutions (PDF300:10, PDF301:11, PDF302:0, PDF303:0, PDF304:0, PDF305:0). The end-matter letter restores Profaſtrinn, mannkoſtum, Iſlandi, ſudr, veſtr, þeſsum, ſkylldan, alúdligaſt, vinſamligt, elſka, landſins, óſka, ſva, nytſamlegt, næſta, naudſynlegt and Eiríksſon. Short s remains in einungis, hans and lofs. PDF302–305 contain blank leaves and covers with no printed text; their editorial descriptions are unchanged. The second s in þeſsum and first s in Eiríksſon remain short. No positional replacement rule was applied.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF300–305 source text and matching literal linked quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S050 — front-matter s-form review, PDF1–7

- **Date/reviewer:** 2026-12-08, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF1–7](../source/Grasnytjar.pdf#page=1), headings and text in `transcription/front-matter.md`. Printed locators: PDF1: modern library cover sheet; PDF2: unnumbered; PDF3: unnumbered; PDF4: unnumbered; PDF5: later handwritten markings; PDF6: title page; PDF7: title-page verso. Every page rendered at 2600px long edge without enhancement. Catchwords, signatures and ornaments remain excluded.
- **Before → after/evidence:** 6 s → ſ substitutions (PDF1:0, PDF2:0, PDF3:0, PDF4:0, PDF5:0, PDF6:6, PDF7:0). The historical title page PDF6 restores ſem, óſánum, Iſlandi, ſkrifat and Auguſt (six substitutions, including two occurrences of ſem). Gras and hanns retain short s. PDF1 is modern digitizer metadata; PDF5 has later handwritten library markings with short-s Halldórsson. Both remain unchanged. PDF2–4 are covers or blank leaves; PDF7 is the title-page verso with show-through, without new printed wording. All seven scans were inspected; modern metadata and editorial descriptions were excluded from historical spelling restoration.
- **Assessment/alternatives:** high confidence in edited forms after comparison with same-page s/f glyphs; no competing glyph reading retained for the edited positions. Text length, folded text and all other characters are unchanged. Other character readings and medical interpretations were not freshly collated. See the [shared methodology](../../../METHODOLOGY.md) and [character comparisons](character-glossary.md#long-s-short-s-f-and-double-s).
- **Change reference:** PDF1–7 source text and matching literal linked quotations, rebuilt indexes and SQLite. Identifiers, interpretations and Unicode annotation offsets are preserved.

### G-S051 — preface omitted long s, PDF10

- **Date/reviewer:** 2026-12-08, Codex; AI-assisted visual comparison without an independent human reviewer.
- **Source/revision:** 1783 PDF, SHA-256 `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`; working tree based on `cb8b544acca53742dc13d90696e335502a0d5f26`.
- **Location/scope:** [PDF10](../source/Grasnytjar.pdf#page=10), unnumbered preface, `transcription/front-matter.md`, phrase before `bóndbiørg`; one omitted letter.
- **Before → after/evidence:** `húsgángs` → `húſsgángs`, inserting one ſ before the existing first s. A 5200px crop (`gras-010-husgangs.png`, local review cache) shows separate tall and short forms after ú, matching the ſs pair in the [PDF121 heading](../source/Grasnytjar.pdf#page=121) reviewed in G-S024. The final s remains short.
- **Assessment/alternatives:** high confidence after direct same-edition comparison. A single short s omits the tall stroke; a single ſ omits the adjacent short form. The pair is retained as ſs under the current [character convention](character-glossary.md#long-s-short-s-f-and-double-s); no convention from another book is applied. This resolves the earlier PDF10 question. No fresh collation of other letters is claimed.
- **Change reference:** source phrase and regenerated reading copy/database. No curated quotation or annotation registry entry cites this passage; no qualification span or identifier changes. This insertion is separate from the s→ſ substitution counts.

### G-MS001 — contextual modern forms for *viðar*, *víðar* and *viðarmosi*

- **Date/reviewer/source:** 2026-12-10, Project maintainer; AI-assisted occurrence search and record preparation. Source readings are the current editable transcriptions; no new glyph collation is claimed.
- **Scope:** exact occurrences of `vidar` and `Vidar-moſi` identified in both books, plus the spaced plant phrase in Grasnytjar. Grasnytjar PDF149, 169, 187, 237 and index PDF264; Lækningabók index PDF243 and 251.
- **Evidence and decisions:** Grasnytjar's PDF149 phrase `vidar moſa` and the PDF237 heading `Vidar-moſi` identify the plant name *viðarmosi*. The heading gives *Lichen parietinus, imbricatus* and describes growth on trees; the [Ritmálssafn example for viðarmosi](https://ritmalssafn.arnastofnun.is/daemi/542935) provides a lexical cross-check. The matching index heading on PDF264 receives the same modern form. In `Vidar pløntur` (PDF169) and `vidar kyns` (PDF187), the reading is *viðar*. In the Lækningabók index, `og vidar` follows lists of page references and means “and elsewhere”; both occurrences modernize to *víðar*.
- **Before → after:** seven occurrence-level forms: `vidar moſa` → `viðarmosa`; `Vidar-moſi` → `Viðarmosi` (PDF237 and PDF264); `Vidar` → `Viðar` (PDF169); `vidar` → `viðar` (PDF187); and `vidar` → `víðar` (Lækningabók PDF243 and PDF251). Historical transcription remains unchanged.
- **Assessment/status:** decisions are contextual and limited to the cited occurrences. The modernized compound is joined only for this attested plant name; no general compound-joining rule is implied. **Reviewed—no open findings in these seven modern-form decisions.**
- **Change reference:** seven occurrence rows in [modern-spelling.csv](../../../modern-spelling.csv); the conservative text, source locators and reading qualifications are unchanged.

### G-MS002 — plant-context spelling *pløntur*

- **Date/reviewer:** 2026-12-10, Project maintainer; AI-assisted occurrence search and record preparation.
- **Scope/evidence:** [PDF169](../source/Grasnytjar.pdf#page=169), `transcription/plant-entries.md`, the single occurrence in `Vidar pløntur geymaz ...`. The surrounding passage is about the named plant and its growth/keeping in winter.
- **Before → after:** `pløntur` → `plöntur`, applying the reviewed `ø → ö` spelling to this Icelandic occurrence. The source line is unchanged.
- **Status/change reference:** **Approved.** One occurrence row in [modern-spelling.csv](../../../modern-spelling.csv); this decision does not change foreign-language plant names elsewhere.

### G-MS003 — contextual forms in the three-occurrence spelling review

- **Date/reviewer:** 2026-12-10, Project maintainer; AI-assisted candidate comparison and record preparation.
- **Scope:** Grasnytjar PDF6, 26, 28, 83, 110, 121, 142 and 180; occurrences of `arid`, `Borgarfirdi`, `midi` and `vøtnum` in the editable transcription.
- **Context and decisions:** the three `Arid` occurrences give calendar years and modernize to `árið`. `Borgarfirdi` names Borgarfjörður and modernizes to `borgarfirði`. The three `i midi eda víni` contexts refer to mead; modernize the dative as `mjöði`. `vøtnum` refers to lakes and modernizes to `vötnum`.
- **Before → after/status:** `arid` → `árið` (3); `Borgarfirdi` → `Borgarfirði` (3); `midi` → `mjöði` (3); `vøtnum` → `vötnum` (1). The historical transcription is unchanged. **Approved.**
- **Change reference:** exact-word entries in [contextual-spelling.csv](../../../contextual-spelling.csv); the derived preview applies them to the reading copy.

### G-MS004 — fífu-seed and joint-pain forms

- **Date/reviewer:** 2026-12-10, Project maintainer; AI-assisted lexical research and occurrence preparation.
- **Scope:** PDF46, 72, 94, 106 and 122, `transcription/plant-entries.md`; three occurrences of `barid` and three phrases using `lida verk`.
- **Context and decisions:** `barid` is the seed of fífa, distinct from the cotton-like pappus; Blöndal’s *Íslensk-dönsk orðabók* glosses *bar* as fífa seed ([Eiríkur Rögnvaldsson’s discussion](https://uni.hi.is/eirikur/page/16/?hid=A912CFA59C73A59381B0ABA3C10392CB&wordfence_lh=1)). Modernize the definite form as `barið`. The three `lida verk` phrases occur in lists of joint and limb pains and modernize as the single compound `liðaverk`, with the source inflections retained: `liðaverki`, `liðaverkjum`, `liðaverk` ([Jón Ólafsson úr Grunnavík’s wordlist, liðaverkur](https://www.arnastofnun.is/sites/default/files/2019-04/Or%C3%B0askr%C3%A1%20%C3%BAr%20or%C3%B0ab%C3%B3karhandriti%20J%C3%B3ns%20%C3%93lafssonar%20%C3%BAr%20Grunnav%C3%ADk.pdf#page=86)).
- **Before → after/status:** `barid` → `barið` (3); `lida verki` → `liðaverki` (1); `lida verkium` → `liðaverkjum` (1); `lida verk` → `liðaverk` (1). **Approved.** Historical transcription is unchanged.
- **Change reference:** `barid` in [contextual-spelling.csv](../../../contextual-spelling.csv); three exact spans in [modern-spelling.csv](../../../modern-spelling.csv).

### G-MS005 — approved exact-word candidates from the three-occurrence review

- **Date/reviewer:** 2026-12-10, Project maintainer; AI-assisted candidate comparison and occurrence counting.
- **Scope:** 78 exact-word candidates with 181 applied occurrences in Grasnytjar, selected from the three-occurrence review batch. All unannotated candidates were approved as submitted; commented items were handled separately.
- **Decision/status:** approved forms are recorded as exact-word mappings in [contextual-spelling.csv](../../../contextual-spelling.csv). They affect only the modernized reading copy; the historical transcription is unchanged.

### G-MS006 — approved exact-word candidates from the follow-up review

- **Date/reviewer:** 2026-12-10, Project maintainer; AI-assisted candidate comparison and occurrence counting.
- **Scope:** 62 approved exact-word mappings applied 198 times in Grasnytjar. The reviewed batch also included Latin *Viola* and Norwegian/Danish plant-name forms `mour` and `stor`; these retain their source spelling under the foreign-name rule.
- **Decision/status:** the workbook’s revised `mykia` form is `mýkja`. The other approved forms are recorded in [contextual-spelling.csv](../../../contextual-spelling.csv). Historical transcription is unchanged.
- **Change reference:** approved mappings and candidate dispositions in the follow-up review CSVs under `dist/`.

### G-MS007 — December spelling review

2026-12-10, project maintainer with AI-assisted context comparison. The names Björn, Daðason and Daði retain capitals. The two Latin titles beginning with Flora retain their spelling. The shared starting letters of `flat brauda` and `Flat ey` require no accent.

### G-MS008 — Judgment workbook

2026-12-10, project maintainer with AI-assisted context comparison. The 321-row review supplies exact forms in [contextual-spelling.csv](../../../contextual-spelling.csv). Latin Fuga and the title Historia retain their spelling.

### G-MS009 — Source readings

2026-12-10, project maintainer approval after AI-assisted scan comparison at revision 42ee34f. In the 1783 edition (scan SHA-256 in book.json), [printed 134 / PDF149](../source/Grasnytjar.pdf#page=149) reads `opin ſár og fleydur`. The initial fl and descending y support correcting the earlier transcription `ſkeidur` to `fleydur` with high confidence. The register has `Fleydr hreinſar og grædir`. The modern reading is `fleiður`. See [occurrence records](../../../modern-spelling.csv).

### G-MS010 — Final candidate batch

2026-12-10, project maintainer approval with AI-assisted comparison against both transcriptions. The batch includes 1,277 exact Icelandic mappings in [contextual-spelling.csv](../../../contextual-spelling.csv) and 25 decisions to preserve foreign forms. The Icelandic label Hófbladka precedes the Latin name Caltha palustris. The [Ýfjar reading](reading-comparisons.md#yfiar--ýfiar-modern-ýfjar) supplies the accent.

### G-MS011 — Latin phrases

2026-12-10, Codex. In 17 Latin passages, Icelandic spelling rules had changed words in the modernized reading. Preserve the printed Latin apart from long s. Examples include `ſqvama æris`, `Anagallis aqvatica`, `Behen album`. [Passages and page references](../../../modern-spelling.csv).
