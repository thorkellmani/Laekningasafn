# Transcription Depot

Reviewed transcriptions of historical Icelandic books, with source scans, reading conventions and a source-backed symptom index for lookup sites and other uses.

| Book | Author | Edition | Read | Original scan |
| --- | --- | --- | --- | --- |
| **Grasnytjar** | Björn Halldórsson | 1783 | [Book guide](books/grasnytjar/README.md) · [Complete text](books/grasnytjar/transcription/complete.md) | [Bækur.is](https://baekur.is/bok/5a8eb85a-396f-4a31-90c0-0ba113c2c581) |
| **Lækningabók fyrir almúga** | Jón Pétursson | 1834 | [Book guide and chapters](books/laekningabok/README.md) · [Complete text](books/laekningabok/transcription/complete.md) | [Bækur.is](https://baekur.is/bok/48e797f0-2c3d-412f-ba22-c6a9884fb3cf) |

The transcriptions preserve historical spelling, wording, page references and apparent printing errors. They are not modernized editions. Review records document the work completed; corrections are welcome where a reading can be checked against the scan.

## Repository layout

```text
books/
  grasnytjar/
    source/          Original PDF scan
    transcription/   Editable text parts and assembled complete.md
    reference/       Character glossary, source crops and Latin cross-references
    book.json        Edition, source URL, checksums and text assembly order
  laekningabok/
    source/          Original PDF scan
    transcription/
      chapters/      The ten chapters, I–X
      back-matter/   Index, plant register, recipes, errata and closing pages
    reference/       Book-specific reading conventions
    book.json
catalogue/          Source-backed symptom terms and exact page-level evidence
tools/              Text assembly and source/catalogue verification scripts
```

Each book has its own structure. *Grasnytjar* is organized by plant entries rather than numbered chapters; its body, front matter, afterword and registers remain separate editable parts. *Lækningabók* is split into its ten original chapters and back matter.

Edit the parts listed in each `book.json`. `transcription/complete.md` is a generated reading copy, assembled in order without changing or inserting text. The parts are the editing source of truth. Earlier working records are recoverable from Git history.

## PDFs and Git LFS

PDFs, scan crops and review ZIPs use **Git LFS**. Text, metadata and tables remain normal Git files.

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

The PDFs were downloaded from Bækur.is. Their original filenames, scan-page counts and SHA-256 checksums are recorded in each book's `book.json`.

## Editing and validation

Python 3.9 or newer is sufficient; the maintenance scripts have no third-party dependencies.

```sh
python3 tools/build_transcriptions.py          # rebuild complete reading copies
python3 tools/build_transcriptions.py --check  # detect stale assembled copies
python3 tools/verify_sources.py               # check downloaded source binary hashes
python3 tools/verify_sources.py --require-lfs # require all source binaries locally
python3 tools/validate_catalogue.py           # require exact backing for every symptom
```

Preserve historical spelling and printed mistakes unless the scan proves a transcription error. Put interpretation or modernization outside the historical text. Cite printed pages first and PDF pages second; do not silently renumber misprinted sections or insert missing ones. Consult the book's reading conventions before changing uncertain letter forms.

The [source-backed symptom index](catalogue/README.md) contains normalized terms and exact passages supporting them. Every concept requires direct source evidence; named complaints remain distinguished from descriptions. The index can be used independently by a historical lookup site, the game or another consumer.

Authored patient manifestations, fallback rules, material-display simplifications and animation design remain in **St Vincent's Snow Patrol**. They are not source facts and are not included in this catalogue.

## Sources and acknowledgements

The digitized editions come from **Bækur.is**, the digital book collection of the National and University Library of Iceland. Thank you to the library for providing access to the scans. Source links are retained above and in each book guide so readers can verify the transcription against the edition used.

The texts and review material were migrated from the transcription work in St Vincent's Snow Patrol. Current glossaries, cross-references and the source crops supporting them are retained. Obsolete working archives were removed from the current tree and remain recoverable through Git history. Only navigational links were adjusted for this repository's layout; the historical wording was not modernized.

## License

The project's transcription and editorial contributions are dedicated to the public domain under **CC0 1.0 Universal**; see [LICENSE](LICENSE) and the [CC0 deed](https://creativecommons.org/publicdomain/zero/1.0/). Source-provider credits and provenance are retained separately; this dedication does not assert ownership of third-party source scans.

The maintenance scripts under `tools/` use the [MIT License](tools/LICENSE). The original books remain credited to their historical authors and editions. Neither the historical authors nor the source library endorse downstream interpretations or uses.
