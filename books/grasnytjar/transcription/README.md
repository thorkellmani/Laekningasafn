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

## Editorial declaration

Declared **2026-12-02**, convention samples updated **2026-12-03**, under the [shared methodology and convention audit](../../../METHODOLOGY.md). This is a conservative reading transcription with declared typographic regularization, not strict Menota diplomatic. The following implements the baseline for this edition; detailed inherited readings are evidence to assess, not binding authority. Source identity and checksum are in [book.json](../book.json). **Status: not reviewed under this baseline**, except the bounded records G-M001, G-R001, G-D001 and G-C001–G-C002 in the reference file; G-D001 reviews documentation and selected conventions, not all book text.

- Preserve historical spelling, wording, accents, botanical-name variants and clean printed errors. Do not silently modernize, translate or repair them.
- Render long s as ordinary s. Join ordinary within-page line divisions, retaining real compound hyphens. Cross-page word continuations can remain split at their original page markers; this exception is present in the current text and must not be silently treated as a compound hyphen.
- Omit catchwords, printer signatures and decorative ornaments. Distinguish printed text from handwriting, damage, show-through and later library material.
- Preserve literal Roman entry numerals, including duplicates and mistakes. A source numeral is not a reliable unique entry identity.
- Cite printed pages first and PDF pages second. The main-text page offset does not apply to unnumbered registers or closing pages.
- Use the scan to decide literal spelling. Registers and Latin references help identify a word but do not authorize replacing its printed form.
- Keep uncertain meaning separate from unreadable lettering. A strange historical term can be legible without its interpretation being established.

Historical capitalization and punctuation are retained rather than systematically regularized. Paragraphs and editorial headings provide a readable structure; original lineation and exact spacing are not reproduced. Abbreviation signs remain unexpanded unless a specific, labeled editorial expansion is documented. Printed page labels, including errors, are distinct from PDF page identity. Running heads and descriptions of library/binding matter are labeled separately from book prose.

**Typography limits (P, T8):** italic Latin body headings contrast with blackletter, but the current text does not encode every Roman-type phrase. Reviewed inherited exceptions include plain `Galium boreale` in the body on PDF133, plain Latin parentheticals in afterword items9–14 on PDF250, plain Roman register text, and the plain closing address on PDF296 despite spaced/display type. Headings, table labels and lineation are reading conventions. Consequently neither plain text nor Markdown italics alone identifies the original type or actual source italics reliably. [G-C001–G-C002](../reference/character-glossary.md#g-c001--title-preface-and-body-convention-sample) record the samples and declared loss; retain these exceptions pending any justified systematic rendition work.

**Declared sign substitutions (P, project choices under T4/T5/T13):** the title's double-stroke compound hyphen is represented by `-` ([PDF6 and reference card](../reference/character-glossary.md#title-type-short-s-and-double-stroke-hyphen-pdf-page-6)); `&c.` represents the et-cetera abbreviation in afterword items 13/25 ([printed235/PDF250](../source/Grasnytjar.pdf#page=250), [printed238/PDF253](../source/Grasnytjar.pdf#page=253)). This retains an abbreviated reading without reproducing the first glyph or expanding it into words. Other signs, including the `ɔ:` form at printed168/PDF183, are not globally replaced. See [G-D001](../reference/character-glossary.md#g-d001--declaration-and-introduction-reconciliation) for applicability and limits.

The shared audit supplies the scholarly citations and S/P/U classifications. Its rules apply here with these local evidence limits:

| Convention / applicability | Scan evidence and finding | Remaining review |
| --- | --- | --- |
| Spelling, accents, ſ/f and line divisions (S/P; A2, O1–O3, M1 §4.3, T4–T5) | [Printed116/PDF131](../source/Grasnytjar.pdf#page=131), with the retained [remedy crop](../reference/glossary-images/korn-sura-remedy.png), demonstrates historical spelling, long s and divided words. G-M001 checks this crop only. The transcription also retains cross-page splits, e.g. preface PDF8–9 `hag-` / `inn`; this is a declared page-location exception. | No global certification of joins or accents. Retain lexical hyphens; distinguish retained page splits and record ambiguous divisions. G-C001 now visually checks the preface split and selected body joins; other divisions remain unreviewed. |
| Catchwords/signatures/ornaments omitted (P; T6) | [Printed116–117 / PDF131–132](../source/Grasnytjar.pdf#page=131); the glossary's teeth/continuation cards distinguish `hellst` as catchword from body text. | G-C001 additionally checks omitted preface a2/inn and body stund catchword; G-C002 checks register/afterword layout. The PDF131–132 example was not recollated here. Meaningful marginal/other text must not be discarded as ornament. |
| Numbering (P; T7) | Body printed1–231 / PDF16–246; the [Latin cross-reference table](../reference/latin-crossreferences.csv) separates source references from analytical identity. | Duplicate/wrong entry numerals and unnumbered registers require actual page locators; do not infer identity from numerals or a fixed offset alone. |
| Typeface representation (P; T8) | [Printed118 / PDF133](../source/Grasnytjar.pdf#page=133) and its [reference card](../reference/glossary-images/printed-118.png) distinguish heading, blackletter and Latin types. | G-C001–G-C002 now check selected heading/body/afterword/register/address features. Italics mark selected contrasting Roman material; reviewed plain exceptions and actual slanted headings are described above. Bold requires visible spacing under its declared scope; display headings can remain plain. No book-wide typography certification follows. |
| Capitals and damaged type (P/S, particular readings U; O4, T9–T10) | Glossary B/V crops: printed10/PDF25, printed211/PDF226, printed213/PDF228; worn Latin r: unnumbered PDF273, reviewed in G-R001. | B/V observations are local/typeface-specific. Do not impose Lækningabók's shared-I/J rule here without comparisons. The r after f in register `fruticulosus` is explicitly marked unclear; a repeated name supports interpretation, not the visibility of a stroke. |
| Abbreviations, notes and corrections (P; T10, T12–T13) | Glossary's `ɔ:` crop at printed168/PDF183 is retained without expansion. German `Hünerbiß` at printed5/PDF20 uses lexical ß, not an apothecary semis convention. | No semis rule imported from Lækningabók. Retain source notes/call signs; editorial continuations must be labeled. No separate errata policy exception identified; any erratum is transcribed separately, never silently applied. |

No unprinted letter may be silently supplied on botanical or lexical grounds. Readable worn type, an uncertain reading and contextual supply must remain distinct. Use the shared review notation and record procedure; preserve uncertainty rather than forcing a modern name.

## Detailed decisions and evidence

The full [character glossary](../reference/character-glossary.md) records letter forms, comparison crops, layout rules, worked examples and dated reading history. Read its authority note and baseline review records before using an inherited ruling. Its [source images](../reference/glossary-images/) provide primary evidence. The [Latin cross-reference table](../reference/latin-crossreferences.csv) preserves all 306 register rows and separates printed references from analytical identifications.

In particular, preserve the established **B/V heading distinction**, **Yfiar/Ýfiar** readings (modern Ýfjar; f+i, not long-s+l), and source-confirmed distinctions among k, x, f, r, joined ll and historical accents. The glossary records later corrections to earlier readings; compare the actual images instead of treating repeated typed text as independent confirmation.

## Known pitfalls

- Some Roman heading numbers are duplicated or wrong; preserve them rather than renumbering the source.
- The Latin register includes printed spelling differences and wrong cross-references. The cross-reference CSV explains probable intended links without changing historical text. Blank `idem` references inherit an earlier number for analysis only.
- The 69 differences originally found in the Latin-register comparison included both transcription errors and genuine source differences. Do not treat the whole difference list as corrections to apply.
- Provisional lexical interpretations and unverified letter forms remain explicitly provisional in the glossary. Do not convert a possible meaning into a verified transcription decision.
- Part introductions distinguish inherited review reports from current records and link here. References to retired working logs are archival context, not active editing instructions; the task3 reconciliation did not re-establish every earlier review claim.
- A completed review does not prove every word correct. The recorded 2026-11-16 full pass is provenance, not a substitute for checking a disputed reading against the scan.

## Correction workflow

1. Open the [PDF](../source/Grasnytjar.pdf) at the cited printed/PDF location.
2. Compare the glyph with same-typeface examples in the glossary and repeated occurrences. For plant names, also compare the Latin heading and both name registers.
3. Correct the editable part only when the scan supports it. Record a new general rule or resolved difficult reading in the glossary, with source location and evidence.
4. Rebuild and check: `python3 tools/build_transcriptions.py` followed by `python3 tools/build_transcriptions.py --check`.

Follow the complete [scan-review procedure and record fields](../../../METHODOLOGY.md#scan-review-and-correction-procedure), including uncertainty, bounded coverage, before/after evidence and affected index/database checks. Append records in the existing character glossary. Earlier complete-review claims are not baseline review status.

Modern plant taxonomy, ailment mappings, fictional remedies and game manifestations belong outside this transcription.

Source-backed terms may be indexed separately in [catalogue/](../../../catalogue/README.md), with exact passages and page references. A useful interpretation without direct backing is not eligible for that index.

## Structured source indexes

The [book indexes](../indexes/README.md) expose the reviewed text as searchable entries, names and cited historical occurrences. Generated indexes must be rebuilt after relevant text corrections. Their guide distinguishes literal wording from abbreviation expansion and logical numbering; it also lists the source-only validation rules.
