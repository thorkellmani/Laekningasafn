<!-- Pre-migration README from the game repository; paths describe its former layout. -->

# Lækningabók reference text

Jón Pétursson, *Lækningabók fyrir almúga* (written in the late 1700s, printed in Copenhagen in 1834): [original scan](Laekningabok_fyrir.pdf), downloaded from Bækur.is. The PDF has 261 pages, including the cover, binding and blank leaves.

## Source scan

The scan is not in git (`resources/**/*.pdf` is ignored). Download it from Bækur.is: <https://baekur.is/bok/48e797f0-2c3d-412f-ba22-c6a9884fb3cf/0/4/Laekningabok_fyrir#page/n3/mode/2up>. Save it as `resources/laekningabok/Laekningabok_fyrir.pdf` and check it against the SHA-256 at the end of this file:

```sh
shasum -a 256 resources/laekningabok/Laekningabok_fyrir.pdf
```

## Current files

| File | Contents |
| --- | --- |
| [Transcription](transcription.md) | The whole book, page by page: front matter, preface, chapters I–X (§. 1–320), index, plant register, recipe list and errata |
| [Glossary differences](glossary-differences.md) | Reading conventions specific to this book, and every user ruling on doubtful readings |
| [Review archive](archive/review.zip) | Retired working records: the source chunks, transcription and review reports, the page ledger, cited scan crops, the sample audit and the scripts that assembled and checked them |

Letter forms are shared with Grasnytjar: see its [character glossary](../grasnytjar/character-glossary.md).

## Reading conventions

- Historical spelling, accents and apparent misprints are preserved. The book writes d for ð, ø for ö and `dt` for tt.
- Long s is rendered as s. **Bold** records letterspacing in the print (nothing else is bold), and *italic* records roman type.
- Footnotes are `>` lines. `> [framh.]` continues a footnote from the previous page.
- Clean misprints stay as printed, including turned u/n (`manui`, `hálsinnm`). Damaged type is read as the intended letter. Letters that did not print are not supplied unless the same page proves the word.
- Catchwords, ornaments and sheet signatures are omitted. Running heads and short editorial notes from the transcribers are kept, in English.

Give printed page numbers first and use PDF numbers as a secondary locator. The book skips §. 162 and prints §. 287 as "237". Modern spelling, translation and medical interpretation belong in separate work.

## Review state

All 261 pages were transcribed and then compared word by word against the scan by a second, independent reviewer. The user ruled on every unresolved reading (2026-11-17 and 2026-11-18). A random sample audit of 12 pages on 2026-11-18 found 2 residual errors in about 3,300 words (about 0.6 per 1,000 words, mostly accents), both since corrected. The user accepted that rate: further errors will be fixed as they are found, in this transcription and then the database seed.

`transcription.md` is now the source of truth. It is parsed into the healing-corpus database by `data/tools/extract_laekningabok.py` (see [data/](../../data/README.md)). The page-range chunks and review records it was assembled from were retired to `archive/review.zip`, together with the cited crops (converted to JPEG at up to 1800 px) and the scripts.

Source PDF SHA-256: `78c8a123d867945344c6369484f62eab9053260d418a8acc879a52d442c26c02`.
