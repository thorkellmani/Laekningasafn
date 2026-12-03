# Grasnytjar (1783)

**Björn Halldórsson, *Grasnytjar*, 1783.** The scan's library cover also credits Jón Eiríksson. This folder preserves the historical edition and its reviewed transcription; botanical identification and modern interpretation are separate work.

- [Original scan on Bækur.is](https://baekur.is/bok/5a8eb85a-396f-4a31-90c0-0ba113c2c581)
- [PDF scan](source/Grasnytjar.pdf): **305 PDF pages**, including covers, binding and blank leaves; stored with Git LFS.
- [Complete reading copy](transcription/complete.md)
- [Editorial declaration, decisions and editing instructions](transcription/README.md#editorial-declaration)
- [Shared methodology and convention audit](../../METHODOLOGY.md)
- [Edition metadata and assembly order](book.json)
- [Binary checksums](checksums.sha256)

## Edition and witness

The depot retains this existing 1783 scan as its transcription witness; this audit did not collate alternative editions. The [title, PDF6](source/Grasnytjar.pdf#page=6), prints Kaupmannahøfn and August Friderich Stein, with the title represented here as Gras-nytiar under the declared glyph conventions. Jón Eiríksson is an additional credit on the digitizer’s cover; that credit is distinct from a verified sole editorial role. The library’s modern cover, printed pages and later handwritten marks are different evidence layers. `book.json` records the publication fields, credit basis and editorial-reference links.

## Contents

| Folder | Contents |
| --- | --- |
| `source/` | Original PDF, separate from all text and commentary |
| `transcription/` | Front matter, plant entries, afterword, registers and end matter; assembled complete text |
| `indexes/` | [Source entries, historical names and directly cited ailment occurrences](indexes/README.md) |
| `reference/` | Character glossary, source-image comparisons and Latin cross-reference table |

The transcription guide and shared methodology are the starting points for editing. The [character glossary](reference/character-glossary.md) carries detailed source comparisons, reading history and bounded review records. Earlier agreement is not independent evidence; unresolved readings remain qualified. Modern plant names do not override the scan. This methodology audit does not constitute a full scan review under the new baseline.

## Source-backed index

The [shared symptom index](../../catalogue/README.md) records normalized terms with exact source passages and page references. It is a separate editorial layer; it does not alter this book's wording or import game behavior. Every added concept must have direct source backing.

## Review history

The prior review records report a second visual review, a full rereview of all 305 scan pages, a dedicated glossary-image audit, and reconciliation of all 306 Latin-register rows. A further pass completed on **2026-11-16** recorded 24 local source-text corrections and no unresolved readings from that pass. This is review provenance, not a guarantee that the text contains no errors. Provisional interpretations remain labeled in the glossary.

Earlier working logs and review crops were removed from the current tree. The relevant reading decisions and supporting images remain in `reference/`; the old records are recoverable from Git history.

## Source integrity and license

PDF SHA-256: `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`.

The scan is credited to Bækur.is / Landsbókasafn Íslands – Háskólabókasafn. Transcription and editorial contributions use [CC0 1.0 Universal](../../LICENSE); this dedication does not license the third-party scan. Source-provider provenance is retained separately. Maintenance scripts use the MIT license in `tools/`.
