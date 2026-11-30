<!-- Pre-migration README from the game repository; paths describe its former layout. -->

# Grasnytjar reference texts

Björn Halldórsson, *Grasnytjar* (1783): [original scan](Grasnytjar.pdf), downloaded from Bækur.is. The PDF contains 305 pages, including front matter, registers, blank leaves and binding.

## Source scan

The scan is not in git (`resources/**/*.pdf` is ignored). Download it from Bækur.is: <https://baekur.is/bok/5a8eb85a-396f-4a31-90c0-0ba113c2c581>. Save it as `resources/grasnytjar/Grasnytjar.pdf` and check it against the SHA-256 at the end of this file:

```sh
shasum -a 256 resources/grasnytjar/Grasnytjar.pdf
```

## Current files

| File | Contents |
| --- | --- |
| [Character glossary](character-glossary.md) | Letter forms, source-image comparisons, historical spelling, layout rules and reading decisions |
| [Front matter](front-matter.md) | PDF 1–15: title and preface |
| [Plant entries](transcription.md) | Printed 1–231 / PDF 16–246: all 190 entries and cross-references |
| [Eftir-máli](eftirmali.md) | PDF 247–253: afterword and groups of herbal properties |
| [Registers](indexes.md) | Unnumbered PDF 254–295: Icelandic names, Latin names and subjects |
| [Closing letters and end matter](end-matter.md) | Unnumbered PDF 296–305, including blank leaves and binding |
| [Latin cross-references](latin-crossreferences.csv) | All 306 Latin-register rows compared with 190 body entries; source differences and printed reference errors noted separately |
| [Review archive](archive/review.zip) | Retired transcription-review records: page review ledger, the 2026-11-16 visual review log and its source crops |
| [Source images](glossary-images/) | Only the evidence used by the current glossary |

## Reading conventions

Preserve historical spelling, wording, botanical names and apparent printing errors. Render long s as ordinary s, join simple line-break word divisions, retain compound hyphens, and omit catchwords, printer signatures and ornaments. Modern spelling, translation and fictional game effects belong in separate work.

Give printed page numbers first. Use PDF locators as a secondary reference. Registers and closing pages without printed numbers are identified explicitly as unnumbered; do not invent page numbers by extending the main-text offset.

Use the glossary's actual images to compare letters in the same typeface. Before escalating a plant-name reading, compare its Latin heading, both name registers, repeated occurrences and, when needed, primary historical botanical references. The scan determines literal spelling; cross-references support identification. Unknown meaning is distinct from unreadable lettering. Ask the user when a source reading remains unresolved.

## Review state

The transcription has received a full second visual review and a further full rereview across all 305 scan pages. The glossary has had a dedicated source-image audit and subsequent user corrections, including **Yfiar/Ýfiar** (modern Ýfjar) and the **B/V** heading distinction. All 306 Latin-register rows have been cross-referenced; the 69 original differences were classified, and actual transcription fixes were merged. Original printed spelling differences and reference errors remain in the historical text.

Completed coverage is not a guarantee of correctness: repeated readings and earlier audits have still proved wrong. A fresh full pass using this reconciled glossary and context set was completed on 2026-11-16: all 305 scan pages visually compared, with 24 local source-text corrections and no unresolved readings from the pass. Historical spelling is preserved; modernization is deferred. The review records (page ledger, review log and source crops) were retired to [archive/review.zip](archive/review.zip) once the transcription was parsed into the database (see [data/](../../data/README.md)). Unverified letter forms and provisional lexical interpretations remain labeled in the glossary.

The Latin CSV distinguishes the printed register reference from the body entry it points to. Where that reference is wrong, the assessment explains the probable intended cross-link without changing the historical source. Blank `idem` references inherit the previous number for analysis only. Old Roman heading mistakes and duplicate entry numerals are retained separately from logical entry order.

Source PDF SHA-256: `a608475acdfa4a8cb8406826e0b1cd0d3a18797c6fb7696f530791f5d4faa437`.
