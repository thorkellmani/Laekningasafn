# Transcription methodology

These are AI-assisted reading transcriptions of two historical Icelandic books. Corrections and unresolved readings are linked to source scans. Independent specialist review of the complete texts has not been established, and overall accuracy has not been measured.

## Purpose and authority

The editorial conventions draw on selected [TEI P5 guidance on documenting editorial practices](https://www.tei-c.org/release/doc/tei-p5-doc/en/html/ref-editorialDecl.html), including spelling, corrections, hyphenation and uncertainty. The transcriptions use Markdown with JSON annotations; they do not implement TEI encoding.

## Transcription choices

| Feature | Treatment |
| --- | --- |
| Wording | Historical spelling, accents, capitalization, punctuation and clear printing errors are retained. |
| Character representation | Printed ſ and s are retained following occurrence-level scan comparison across both books. Completed s-form review coverage is recorded for [Grasnytjar](books/grasnytjar/reference/review-records.md#s-form-review-coverage) and [Lækningabók](books/laekningabok/reference/review-records.md#s-form-review-coverage). Edition-specific treatments of I/J, abbreviation signs, the double-stroke hyphen and apothecary symbols are listed below. |
| Hyphenation | Ordinary within-page word divisions are joined; compound hyphens remain. Some words remain split across page markers. |
| Layout | Paragraphs and headings provide reading structure. Exact spacing and lineation are not reproduced; catchwords, sheet signatures and ornaments are omitted. |
| Typography | Markdown approximates selected type distinctions. It does not preserve every change of typeface. |
| Pagination | Printed labels remain literal, including mistakes. PDF numbers identify scan leaves. |
| Abbreviations and errata | Abbreviations generally remain abbreviated. Printed errata are transcribed separately rather than silently applied. |
| Editorial additions | Descriptions of blank leaves, binding and layout are distinguished from historical prose. |

Book-specific signs and typography exceptions are documented for [Grasnytjar](books/grasnytjar/METHODOLOGY.md) and [Lækningabók](books/laekningabok/METHODOLOGY.md).

Modern spelling remains separate from the transcription. The [modern spelling rules](reference/modern-spelling.md) define transformations and exceptions, with occurrence-specific decisions in [modern-spelling.csv](modern-spelling.csv). The [preview tool](../tools/preview_modernization.py) applies approved rules to Icelandic prose, preserves literal quotations, and retains foreign spelling outside the ſ → s rule. Run `python3 tools/preview_modernization.py` after assembling the texts; it writes JSON and CSV reports under `dist/`. The modernized SQLite edition renders this reading in `pages.content` and `text_parts.content`. Its `modernization_lines` table records changes and qualified readings with line-relative source and output offsets. Both editions retain the literal catalogue evidence and source indexes.

## Uncertainty

An `[editorial: …]` label identifies an unclear or supplied reading and links it to a review record. Legacy `[?]` and `[ólesanlegt]` marks also occur. Unmarked text is not necessarily verified. Modern interpretations and catalogue labels are separate from the transcription.

### Machine-readable editorial annotations

The [annotation format](reference/annotations.md) explains how qualifications accompany text in JSON and SQLite exports. Removing a visible label does not resolve the reading.

## Scan review and correction procedure

Corrections are based on comparison with the retained scan. The book reference files record locations, evidence, alternatives and unresolved questions: [Grasnytjar](books/grasnytjar/reference/review-records.md) and [Lækningabók](books/laekningabok/reference/review-records.md). Earlier reports of complete review are retained as history; their independence has not been established. Automated checks verify assembly, citations and export consistency, not transcription accuracy.

## References

The [methodological references](reference/methodological-sources.md) explain the comparisons used in later reviews of the existing transcriptions. [IcePaHC](https://github.com/antonkarl/icecorpus) provides a historical Icelandic comparison, with modernized spelling; [CoPaDocs](https://github.com/deutschestextarchiv/copadocs) provides a separate example of publishing historical medical documents with metadata and documentation. Neither project's review status transfers to this corpus.
