# Transcription methodology

These are AI-assisted reading transcriptions of two historical Icelandic books. They have scan-linked corrections and unresolved readings, but no established independent specialist review of the complete texts. Their overall accuracy has not been measured.

## Purpose and authority

We use the [TEI P5 editorial declaration](https://www.tei-c.org/release/doc/tei-p5-doc/en/html/ref-editorialDecl.html) as a framework for stating our choices about spelling, corrections, hyphenation and presentation. TEI provides ways to describe those choices; it does not decide them or verify our readings. The files are Markdown, not TEI-encoded editions.

## Transcription choices

| Feature | Treatment |
| --- | --- |
| Wording | Historical spelling, accents, capitalization, punctuation and clear printing errors are retained. |
| Character representation | ſ → s in both books. Edition-specific treatments of I/J, abbreviation signs, the double-stroke hyphen and apothecary symbols are listed in the book conventions below. |
| Hyphenation | Ordinary within-page word divisions are joined; compound hyphens remain. Some words remain split across page markers. |
| Layout | Paragraphs and headings provide reading structure. Exact spacing and lineation are not reproduced; catchwords, sheet signatures and ornaments are omitted. |
| Typography | Markdown approximates selected type distinctions. It does not preserve every change of typeface. |
| Pagination | Printed labels remain literal, including mistakes. PDF numbers identify scan leaves. |
| Abbreviations and errata | Abbreviations generally remain abbreviated. Printed errata are transcribed separately rather than silently applied. |
| Editorial additions | Descriptions of blank leaves, binding and layout are distinguished from historical prose. |

Book-specific signs and typography exceptions are documented for [Grasnytjar](books/grasnytjar/METHODOLOGY.md) and [Lækningabók](books/laekningabok/METHODOLOGY.md).

## Uncertainty

An `[editorial: …]` label identifies an unclear or supplied reading and links it to a review record. Legacy `[?]` and `[ólesanlegt]` marks also occur. Unmarked text is not necessarily verified. Modern interpretations and catalogue labels are separate from the transcription.

### Machine-readable editorial annotations

The [annotation format](catalogue/annotations.md) explains how qualifications accompany text in JSON and SQLite exports. Removing a visible label does not resolve the reading.

## Scan review and correction procedure

Corrections are based on comparison with the retained scan. The book reference files record locations, evidence, alternatives and unresolved questions: [Grasnytjar](books/grasnytjar/reference/character-glossary.md) and [Lækningabók](books/laekningabok/reference/glossary-differences.md). Earlier reports of complete review are retained as history; their independence has not been established. Automated checks verify assembly, citations and export consistency, not transcription accuracy.

## References

The [source register](reference/methodological-sources.md) resolves citations in existing review records. [IcePaHC](https://github.com/antonkarl/icecorpus) provides a historical Icelandic comparison, with modernized spelling; [CoPaDocs](https://github.com/deutschestextarchiv/copadocs) provides a separate example of publishing historical medical documents with metadata and documentation. Neither project's review status transfers to this corpus.
