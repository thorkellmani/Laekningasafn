# Lækningabók fyrir almúga (1834)

**Jón Pétursson, *Lækningabók fyrir almúga*, Copenhagen, 1834.** The work was written earlier; 1834 identifies the printed edition transcribed here.

- [Original scan on Bækur.is](https://baekur.is/bok/48e797f0-2c3d-412f-ba22-c6a9884fb3cf)
- [PDF scan](source/Laekningabok_fyrir.pdf): **261 PDF pages**, including cover, binding and blank leaves; stored with Git LFS.
- [Complete reading copy](transcription/complete.md)
- [Transcription guide, chapter navigation and all reading pitfalls](transcription/README.md)
- [Edition metadata and assembly order](book.json)
- [Binary checksums](checksums.sha256)

## Contents

| Folder | Contents |
| --- | --- |
| `source/` | The original PDF, separate from transcription and commentary |
| `transcription/` | Editable front matter, chapters I–X, indexes, plant register, recipes, errata and closing pages |
| `indexes/` | [Source entries, historical names and directly cited ailment occurrences](indexes/README.md) |
| `reference/` | This book's differences from the shared character glossary and detailed user rulings |

The [transcription guide](transcription/README.md) explains which files to edit and how to preserve source numbering. The full [book-specific reading decisions](reference/glossary-differences.md) take precedence over applying Grasnytjar's typeface conventions by analogy.

## Source-backed index

The [shared symptom index](../../catalogue/README.md) records normalized terms with exact source passages and page references. It is a separate editorial layer; it does not alter this book's wording or import game behavior. Every added concept must have direct source backing.

## Review history

The prior review records report transcription of all 261 pages followed by an independent word-by-word comparison with the scan. The user resolved outstanding readings on **2026-11-17 and 2026-11-18**. A 12-page sample audit on 2026-11-18 found two residual errors in approximately 3,300 words, both subsequently corrected. Further errors are corrected when found; this sample is not a guarantee about the rest of the book.

The current chapter files were split from the reviewed complete transcription during migration. Their exact concatenation reproduces that text, apart from updated navigational links. Earlier working chunks and reports are recoverable from Git history. Current editable chapters and the detailed reading decisions in `reference/` are maintained here.

## Source integrity and license

PDF SHA-256: `78c8a123d867945344c6369484f62eab9053260d418a8acc879a52d442c26c02`.

The scan is credited to Bækur.is / Landsbókasafn Íslands – Háskólabókasafn. Transcription and editorial contributions use [CC0 1.0 Universal](../../LICENSE); source provenance is retained separately. Maintenance scripts use the MIT license in `tools/`.
