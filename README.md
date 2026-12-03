# Transcription Depot

A small historical medical corpus focused on folk remedies and medical understanding in Icelandic books, with reviewed transcriptions, source scans, editorial conventions and directly cited indexes of historical terms and descriptions.

| Book | Author | Edition | Read | Original scan |
| --- | --- | --- | --- | --- |
| **Grasnytjar** | Björn Halldórsson | 1783 | [Book guide](books/grasnytjar/README.md) · [Complete text](books/grasnytjar/transcription/complete.md) | [Bækur.is](https://baekur.is/bok/5a8eb85a-396f-4a31-90c0-0ba113c2c581) |
| **Lækningabók fyrir almúga** | Jón Pétursson | 1834 | [Book guide and chapters](books/laekningabok/README.md) · [Complete text](books/laekningabok/transcription/complete.md) | [Bækur.is](https://baekur.is/bok/48e797f0-2c3d-412f-ba22-c6a9884fb3cf) |

The transcriptions preserve historical spelling, wording, page references and apparent printing errors, with declared typographic regularization. The shared [scholarly methodology, convention audit and scan-review baseline](METHODOLOGY.md) distinguishes source evidence, editorial interpretation and project policy. Read it with the per-book editorial declarations before editing. Earlier review reports are provenance; neither book has received a full review under the 2026-12-02 baseline.

The [project task list](TASKS.md) records editorial fixes, transcription review, medical-corpus development, the deferred OCR trial and optional reuse work, with evidence links and completion criteria.

The [preparation direction](METHODOLOGY.md#preparation-for-a-possible-corpus-contribution) uses Málheild síðari alda as a linguistic and text-preparation resource for our medical corpus. Parallel spelling normalization and possible later contribution are optional reuse paths; the depot does not yet contain full parallel modern-spelling text or an accepted corpus submission.

## Download the database

[**Download the SQLite database published on main**](https://github.com/thorkellmani/transcription-depot/raw/refs/heads/main/data/transcription-depot.sqlite3), or browse [the repository file](data/transcription-depot.sqlite3). Local rebuilds do not update the remote download; it changes when that version is committed and published to main.

This is a generated, portable publication of the current text and source-backed index. It is stored in ordinary Git, so downloading it does not require Git LFS or the source PDFs. It uses standard SQLite tables, with JSON stored as text. JSON queries and the annotation lookup view require SQLite JSON support; see the [official SQLite JSON documentation](https://www.sqlite.org/json1.html#compiling_in_json_support). No custom depot extension is required.

| Table | Contents |
| --- | --- |
| `books` | Edition metadata, source links and scan checksums |
| `text_parts` | The editable transcription parts, in order |
| `pages` | All 566 transcribed PDF pages, with printed labels and text |
| `symptoms` | The 494 directly supported normalized terms |
| `symptom_evidence` | Their 1,027 exact page-level source records |
| `plants` | 216 Grasnytjar source entries and cross-references |
| `plant_names` | 1,187 historical name records with their source lines/pages |
| `laekningabok_sections` | 389 source units, including sections, recipes, indexes and errata |
| `laekningabok_plants` | 51 literal plant-register entries |
| `ailment_attestations` | 349 exact historical name occurrences, without modernized grouping |
| `ailment_symptoms` | 792 reviewed, qualified source associations; includes 355 from fresh extraction |
| `remedies` | Six source-linked remedy/preparation records, with literal fields and editorial qualifications |
| `source_reviews` | 605 bounded source-review records, including explicit deferrals and passages with no additions |
| `editorial_annotations` | Six localized review records, with seven uncertain/supplied spans and links to evidence |

Evidence retains literal page labels, including Roman labels, alongside the nullable legacy Arabic number; unnumbered leaves use their required PDF locator. See [page-label compatibility](catalogue/README.md#page-labels-and-compatibility).

The [historical-claims guide](catalogue/README.md#historical-claims-and-attribution-guide) explains how to retain speakers, competing explanations and the difference between recommendations, reports and warnings.

The [remedy pilot](catalogue/README.md#remedy-and-preparation-pilot) adds structured access to six selected preparations/claims while retaining their historical wording, literal quantities and attribution limits.

The [modern-spelling search pilot](catalogue/README.md#modern-spelling-search-pilot) aligns five short excerpts with proposed search forms, declared rules and preserved uncertainty. It now has a validated portable JSON export and a small command-line search demonstration; the proposals await independent language review. The [reuse assessment](catalogue/README.md#linguistic-reuse-and-contribution-assessment) records decisions on tagging, TEI and possible MSA contribution.

The `symptom_sources` view joins terms to their books and citations for lookup. The `ailment_symptom_sources` view additionally exposes the reviewed associations, including exact qualification quotes; these are contextual historical descriptions rather than universal disease profiles:

```sql
SELECT label, book_title, printed_page_label, pdf_page, exact_excerpt
FROM symptom_sources
WHERE label LIKE '%hóst%';
```

Edit the text parts, curated CSV/JSON annotations or metadata, then rebuild in dependency order:

```sh
python3 tools/build_transcriptions.py
python3 tools/build_indexes.py
python3 tools/validate_catalogue.py
python3 tools/build_database.py
python3 tools/build_database.py --check
```

The builder validates the text assembly, every symptom's backing evidence, page coverage, database integrity and foreign keys. `--check` also detects when the database no longer matches the editable sources. Do not edit the generated database independently.

Editorial qualifications are separately queryable:

```sql
SELECT id, book_id, pdf_page, source_text, readings, review_file, review_anchor
FROM editorial_annotations;
```

`pages` and `plant_names` expose JSON `editorial_annotation_ids`; `plant_name_annotations` joins affected names to their records. Keep qualifications with a displayed reading. A label-free candidate is not necessarily certain, and an empty annotation list is not a claim of completed review. See the [annotation format](METHODOLOGY.md#machine-readable-editorial-annotations).

## Repository layout

```text
books/
  grasnytjar/
    source/          Original PDF scan
    transcription/   Editable text parts and assembled complete.md
    indexes/         Source entries, historical plant names and cited ailment names
    reference/       Character glossary, source crops and Latin cross-references
    book.json        Edition, source URL, checksums and text assembly order
  laekningabok/
    source/          Original PDF scan
    transcription/
      chapters/      The ten chapters, I–X
      back-matter/   Index, plant register, recipes, errata and closing pages
    indexes/         Sections, recipes, registers, errata and cited ailment names
    reference/       Book-specific reading conventions
    book.json
catalogue/          Symptoms, source evidence, remedy pilot and attribution guide
data/               Generated SQLite publication
tools/              Text assembly and source/catalogue verification scripts
```

Each book has its own structure. *Grasnytjar* is organized by plant entries rather than numbered chapters; its body, front matter, afterword and registers remain separate editable parts. *Lækningabók* is split into its ten original chapters and back matter.

Edit the parts listed in each `book.json`. `transcription/complete.md` is a generated reading copy, assembled in order without changing or inserting text. The parts are the editing source of truth. Earlier working records are recoverable from Git history.

## PDFs and Git LFS

PDFs and scan crops use **Git LFS**. Text, metadata and tables remain normal Git files.

```sh
git lfs install
git clone https://github.com/thorkellmani/transcription-depot.git
cd transcription-depot
git lfs pull
```

For a text-only checkout:

```sh
GIT_LFS_SKIP_SMUDGE=1 git clone https://github.com/thorkellmani/transcription-depot.git
```

The PDFs were downloaded from Bækur.is. Their filenames, scan-page counts and SHA-256 checksums are recorded in each book’s `book.json`, alongside title-page publication evidence, separately sourced credits and editorial-reference links. `source.sha256` identifies the retained PDF; `migration.original_transcription_sha256` identifies an inherited migration snapshot, not the current editable text. `verify_sources.py` checks agreement between source metadata and the binary checksum manifest as well as the available binaries.

## Editing and validation

The scripts use Python 3.9+ standard-library APIs and no third-party Python packages. The 2026-12-03 audit ran with Python3.14.4 and SQLite3.53.0; this is the checked environment, not a claim that every interpreter build has been tested. Database lookups use SQLite JSON functions.

```sh
python3 tools/build_transcriptions.py          # rebuild complete reading copies
python3 tools/build_transcriptions.py --check  # detect stale assembled copies
python3 tools/verify_sources.py               # check downloaded source binary hashes
python3 tools/verify_sources.py --require-lfs # require all source binaries locally
python3 tools/validate_catalogue.py           # require exact backing for every symptom
python3 tools/build_indexes.py --check        # validate book indexes and raw ailment names
python3 tools/build_database.py --check       # verify the downloadable database is current
python3 tools/test_transcription_annotations.py # check annotation validation and export preservation
python3 tools/test_remedies.py                # check remedy citations, quantities and exports
python3 tools/test_verify_sources.py          # reject metadata/checksum disagreements
python3 tools/test_catalogue.py               # check evidence and association validation
python3 tools/normalization_pilot.py          # validate five spelling-pilot excerpts
python3 tools/test_normalization_pilot.py     # check alignment, caveats and portable export
```

Preserve historical spelling and printed mistakes unless the scan proves a transcription error. Put interpretation or modernization outside the historical text. Cite printed pages first and PDF pages second; do not silently renumber misprinted sections or insert missing ones. Consult the book's reading conventions before changing uncertain letter forms.

The per-book [Grasnytjar indexes](books/grasnytjar/indexes/README.md) and [Lækningabók indexes](books/laekningabok/indexes/README.md) expose historical entries, names, recipes and directly cited ailment-name occurrences. The [source-backed symptom index](catalogue/README.md) contains normalized terms and exact passages supporting them. Every concept requires direct source evidence; descriptions, named complaints and diagnostic question prompts remain distinguished. The fresh extraction pass covers all 389 indexed Lækningabók units and all 216 Grasnytjar entries/cross-references; the Grasnytjar afterword supplies six additional page-cited records. Explicit deferrals remain documented; this is not a claim that historical meanings or modern classifications are settled. The index can be used independently by a historical lookup site, the game or another consumer.

Authored patient manifestations, fallback rules, material-display simplifications and animation design remain in **St Vincent's Snow Patrol**. They are not source facts and are not included in this catalogue.

## Coverage and publication

The table counts above describe the current local data; older extraction counts in the catalogue guide are explicitly historical milestones. Review coverage has separate scopes:

| Layer | Current scope / limit |
| --- | --- |
| Scan files and reading copies | Both retained PDFs, 566 PDF leaves and21 editable text parts; checks cover hashes/metadata, page milestones and assembly, not every printed word. |
| Scholarly transcription review | Shared baseline and per-book declarations, plus the named feature/reading batches in the reference files. Neither book has a complete visual review under this baseline; inherited full-review reports remain attributed history. |
| Symptom extraction | 605 indexed-unit ledger records; explicit no-addition and deferred decisions remain meaningful. Six Grasnytjar afterword citations are outside those indexed units. Extraction coverage is not exhaustive visual/semantic review. |
| Remedies and historical understanding | Six remedy excerpts in two bounded batches plus source-checked worked attribution examples. The symptom ledger does not establish remedy coverage; broader historical claim relations remain prose annotations. |

After changing text, metadata, annotations or source-index logic, run the dependency-ordered rebuild above, appropriate tests, source verification and `git diff --check`; inspect the changed rows/passages and documented queries. Database `--check` compares source-derived rows, integrity and foreign keys. It verifies publication consistency, not clinical meaning or transcription accuracy. Database contents are reproducible from these sources; byte-identical SQLite files across different SQLite versions are not promised. A local rebuild is separate from remote publication.

## Adding another book

1. Identify the actual edition and retained scan before broad work. Record source URL/provider, PDF filename, page count and SHA-256 in `book.json` and `checksums.sha256`; keep printed labels separate from PDF positions. Distinguish printed title/credits from the digitizer’s cover, metadata and later marks. State whether other editions were collated.
2. Record primary authorship, edition-specific contributors with their evidence, and the scope of the depot’s editorial licence. The existing CC0 dedication does not grant rights in a new third-party scan. Store source binaries/crops under the existing Git LFS conventions.
3. Create the book guide, editable parts/assembly order and a book-specific declaration under [METHODOLOGY.md](METHODOLOGY.md). Sample its type, abbreviations, divisions, numbering and difficult readings before adopting existing conventions. Record justified adaptations and open questions in that book’s reference file; do not assume it uses either present book’s structure.
4. Add the smallest appropriate extraction adapter and metadata/publication support. Existing plant/section parsers and some citation rules are edition-specific; another manifest alone does not provide full index support. Define stable source-unit IDs and test meaningful new parser/citation behavior before broad annotation. Link modern interpretations separately and make no inherited review claim for new material.
5. Rebuild reading/index/database outputs, verify hashes and metadata, inspect exact quotations/qualifications and record bounded coverage. Add links/counts to the shared guides only for work actually completed. Review the resulting diff and publication version; a new source does not require XML or full spelling modernization merely to join the depot.

## Sources and acknowledgements

The digitized editions come from **Bækur.is**, the digital book collection of the National and University Library of Iceland. Thank you to the library for providing access to the scans. Source links are retained above and in each book guide so readers can verify the transcription against the edition used.

The texts and review material were migrated from the transcription work in St Vincent's Snow Patrol. Current glossaries, cross-references and the source crops supporting them are retained. Obsolete working archives were removed from the current tree and remain recoverable through Git history. At initial migration, navigational links were adjusted for this repository’s layout. Subsequent dated transcription qualifications, metadata and annotation changes are recorded in the task list and book reference records; migration history is not a claim that the current tree contains only navigation changes.

## License

The project's transcription and editorial contributions are dedicated to the public domain under **CC0 1.0 Universal**; see [LICENSE](LICENSE) and the [CC0 deed](https://creativecommons.org/publicdomain/zero/1.0/). Source-provider credits and provenance are retained separately; this dedication does not assert ownership of third-party source scans.

The maintenance scripts under `tools/` use the [MIT License](tools/LICENSE). The original books remain credited to their historical authors and editions. Neither the historical authors nor the source library endorse downstream interpretations or uses.
