# Lækningabók fyrir almúga (1834)

**Jón Pétursson, *Lækningabók fyrir almúga*, Copenhagen, 1834.** The work was written earlier; 1834 identifies the printed edition transcribed here.

- [Original scan on Bækur.is](https://baekur.is/bok/48e797f0-2c3d-412f-ba22-c6a9884fb3cf)
- [PDF scan](source/Laekningabok_fyrir.pdf): **261 PDF pages**, including cover, binding and blank leaves; stored with Git LFS.
- [Complete reading copy](transcription/complete.md)
- [Editorial declaration, chapter navigation and reading pitfalls](transcription/README.md#editorial-declaration)
- [Shared methodology and convention audit](../../METHODOLOGY.md)
- [Edition metadata and assembly order](book.json)
- [Binary checksums](checksums.sha256)

## Edition and witness

The depot retains this existing 1834 scan as its transcription witness; this audit did not collate alternative editions. The [title, PDF6](source/Laekningabok_fyrir.pdf#page=6), names Jóni Þorsteinssyni and Sveini Pálssyni under Yfirlesin, aukin og endurbætt, and Þorsteini Jónssyni after Utgéfin ... af. It prints Kaupmannahöfn and printer S. L. Møller. `book.json` preserves these credits in their transcribed forms and links their printed evidence; they are separate from the digitizer’s cover/metadata and the primary-author field. Title metadata does not authenticate each unsigned passage’s authorship; use the attribution guide for claim-level decisions.

## Contents

| Folder | Contents |
| --- | --- |
| `source/` | The original PDF, separate from transcription and commentary |
| `transcription/` | Editable front matter, chapters I–X, indexes, plant register, recipes, errata and closing pages |
| `indexes/` | [Source entries, historical names and directly cited ailment occurrences](indexes/README.md) |
| `reference/` | This book's differences from the shared character glossary and detailed user rulings |

The [transcription guide](transcription/README.md) declares this book's editorial practices and identifies files to edit. The [book-specific reference](reference/glossary-differences.md) holds reading history, evidence and open issues; same-typeface evidence takes precedence over cross-book analogy. Earlier agreement does not settle an unsupported restoration or glyph identity. This methodology audit does not constitute a full scan review under the new baseline.

## Source-backed index

The [shared symptom index](../../catalogue/README.md) records normalized terms with exact source passages and page references. It is a separate editorial layer; it does not alter this book's wording or import game behavior. Every added concept must have direct source backing.

## Review history

The prior review records report transcription of all 261 pages followed by a word-by-word scan comparison, described at the time as independent. The reviewer identity and independence of that earlier comparison have not been established in this baseline work. The user provided decisions on outstanding questions on **2026-11-17 and 2026-11-18**; those decisions remain review provenance rather than proof that every affected glyph is certain. A 12-page sample audit on 2026-11-18 reported two residual errors in approximately 3,300 words, subsequently corrected. This is bounded review history, not a guarantee about the rest of the book.

The chapter files were split from the then-reviewed complete transcription during migration, with navigational links updated. Their concatenation now reproduces the current editable text, including subsequent dated editorial qualifications; it is not a claim of byte identity with the original migration snapshot. Earlier working chunks and reports are recoverable from Git history. Current editable chapters and the detailed reading decisions in `reference/` are maintained here.

## Source integrity and license

PDF SHA-256: `78c8a123d867945344c6369484f62eab9053260d418a8acc879a52d442c26c02`.

The scan is credited to Bækur.is / Landsbókasafn Íslands – Háskólabókasafn. Transcription and editorial contributions use [CC0 1.0 Universal](../../LICENSE); this dedication does not license the third-party scan. Source-provider provenance is retained separately. Maintenance scripts use the MIT license in `tools/`.
