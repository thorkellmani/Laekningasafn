# Modern spelling rules

Modernize spelling in the derived reading. Preserve historical vocabulary, sentence structure, punctuation, numbering and reading qualifications. The conservative transcription remains unchanged.

## General rules

Apply to Icelandic words, preserving case. Foreign-language passages and foreign names retain their spelling, except for ſ → s. Literal quotations retain their original spelling. Editorial labels, page locators, Markdown syntax and link targets are excluded. In the preview, ordinary prose is treated as Icelandic; explicit foreign-name lines and fully italicized scientific headings are treated as foreign.

| Rule | Change | Example | Exception |
| --- | --- | --- | --- |
| MS-S | `ſ → s` | `Leſarans → Lesarans` | Do not change f, z, ß or abbreviation signs; preserve literal quotations. |
| MS-CK | `ck → kk` | [þryckt → þrykkt](../books/grasnytjar/reference/reading-comparisons.md#þryckt-preface-pdf-page-12) | Foreign spelling. |
| MS-QV | `qv → kv` | [qvenna → kvenna](../books/grasnytjar/reference/character-glossary.md#az-uppercase-and-lowercase) | Foreign spelling. |
| MS-O | `ø → ö` | [sømu → sömu](../books/grasnytjar/reference/reading-comparisons.md#maðra-printed-page-118-pdf-133); `pløntur → plöntur`; `svørtum → svörtum`; `vøtnum → vötnum`; `drøkmur → drökmur` | Foreign spelling; `pløntur` is approved in its plant context. |

## Contextual rules

Apply by word and meaning, not by unrestricted letter replacement. These examples define correspondences for review; they do not authorize replacing every matching sequence.

| Change | Examples | Restriction |
| --- | --- | --- |
| d/t → ð | `blód → blóð`; `látid → látið`; `þat → það`; `seydid → seyðið`; fífu seed `barid → barið`; spatial `vídar → víðar` | Distinguish spatial `víðar` from the noun `viðar`. |
| i → j | `meria → merja`; `leggia → leggja` | Identify the word first. |
| pt → ft | `dupt → duft`; `opt → oft`; `aptur → aftur` | Retain modern pt sequences. |
| Verb-final z → st | `leysiz → leysist`; `síaz → síast`; `brúkaz → brúkast` | Apply only to the corresponding verb forms. |
| Accents and lexical forms | `her → hér`; `arid → árið`; `midi → mjöði`; `mykia → mýkja`; exact `eckért → ekkert`; candidate `lykst → lýkst` | No general accent-removal rule; `midi` is the dative of *mjöður*. The [unclear k](../books/laekningabok/reference/review-records.md#l-r005--lykst-k) remains qualified. |
| Word division | `uppí → upp í`; `svefn-letta → svefnlétta`; `Fianda-fæla → fjandafæla`; `lida verki / verkium / verk → liðaverki / liðaverkjum / liðaverk`; plant name `vidar moſa` / `Vidar-moſi → viðarmosi` | No general splitting or joining; *viðarmosi* and the joint-pain phrases are reviewed lexicalized forms. |
| Doubled consonants | `skulld → skuld`; `halldid → haldið`; `haulin → haulinn` | No general doubling or simplification. |
| Contextual word identity | `lærkyrtilinn → lærkirtilinn`; `Borgarfirdi → Borgarfirði`; `høndur → hendur`; `Mjadurt → Mjaðjurt`; `biltur / billtur → byltur` | Apply to the reviewed exact forms. Preserve the literal `høndur` in the errata quotation. |

Several rules may contribute to one form: `druckid → drukkið` combines ck → kk with final d → ð. Supporting passages are in the [reading comparisons](../books/grasnytjar/reference/reading-comparisons.md).

## Exceptions and limits

The approved word mappings in [contextual-spelling.csv](../contextual-spelling.csv) apply to exact words. Occurrence-specific decisions in [modern-spelling.csv](../modern-spelling.csv) override them. An unchanged modern form protects an occurrence from replacement.

CSV decisions identify the exact source line and Unicode span, replacement, reviewer and review link. Replacements refer to the original text; they are not applied repeatedly to their own output.

Do not supply unclear letters, correct printing errors, apply errata or replace historical words with modern synonyms. Retain qualifications beside the affected reading.

Word mappings are applied only in Icelandic text. The approved list records the project maintainer’s review dated 2026-12-10.
