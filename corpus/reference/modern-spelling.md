# Modern spelling

[modern-spelling.csv](../modern-spelling.csv) records modern forms for specific source occurrences. Historical text remains in the editable transcription parts.

Each row identifies a book, part, PDF page and exact source line (`source_text`, including Markdown but excluding editorial labels). `span_start` and `span_end` are zero-based, end-exclusive Unicode character offsets within that line; `source_form` must match the selected span. A span can cover several words, allowing changes in word boundaries without a global substitution rule. `modern_form` holds the editorial modern version. Review date, reviewer and a reading-record link accompany each decision.

Validation rejects stale citations, wrong spans, overlapping replacements and missing review links. Source-line uncertainty annotations accompany the record in SQLite as `editorial_annotation_ids`; modernization does not resolve them. Offsets stay attached to the historical line even when a modern form changes length.

SQLite publishes these records in `modern_spellings`. The separate `page_search_text` view folds only ſ → s and retains the page’s qualification links. Search folding does not modernize spelling.

Current coverage is four occurrences in Grasnytjar’s PDF8 heading and opening clause, reviewed in [G-S001](../books/grasnytjar/reference/review-records.md#g-s001--long-s-in-the-preface-opening). Unlisted text has no recorded modern form; it is not implicitly modernized.
