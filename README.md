# Lækningasafn

A linked collection of medical and botanical knowledge from two historical Icelandic books.

| Book | Author | Edition | Read | Scan |
| --- | --- | --- | --- | --- |
| **Grasnytjar** | Björn Halldórsson | 1783 | [Contents](corpus/books/grasnytjar/transcription/README.md) · [Complete text](https://github.com/thorkellmani/transcription-depot/releases/latest/download/grasnytjar.md) | [Bækur.is](https://baekur.is/bok/5a8eb85a-396f-4a31-90c0-0ba113c2c581) |
| **Lækningabók fyrir almúga** | Jón Pétursson | 1834 | [Contents](corpus/books/laekningabok/transcription/README.md) · [Complete text](https://github.com/thorkellmani/transcription-depot/releases/latest/download/laekningabok.md) | [Bækur.is](https://baekur.is/bok/48e797f0-2c3d-412f-ba22-c6a9884fb3cf) |

Edition details and review histories: [Grasnytjar](corpus/books/grasnytjar/README.md) · [Lækningabók](corpus/books/laekningabok/README.md).

## Data

[**Download the SQLite database**](https://github.com/thorkellmani/transcription-depot/releases/latest/download/transcription-depot.sqlite3) with conservative spelling, or download the [modernized spelling edition](https://github.com/thorkellmani/transcription-depot/releases/latest/download/transcription-depot-modernized.sqlite3). Both contain the transcriptions, metadata and cited indexes. Both downloads work without the PDFs or Git LFS.

The [catalogue](catalogue/README.md) documents historical terms, associations and selected remedies, with supporting passages and qualifications.

## Source scans

The scans come from **Bækur.is**, the digital book collection of the National and University Library of Iceland. Local PDFs and scan crops use Git LFS. After cloning, download them with:

```sh
git lfs install
git lfs pull
```

## License

Project-authored text and data are dedicated under [CC0 1.0](LICENSE), including transcription and editorial contributions, documentation, catalogue records, metadata, generated indexes and the released SQLite database. This dedication covers contributors' rights, including any database rights, and does not assert new rights over historical source texts. Citation of the repository and source editions is encouraged but is not required by CC0.

Code in `tools/`, including tests and SQL schemas, is licensed under [MIT](tools/LICENSE).

Third-party source PDFs and scan crops are excluded from these grants. Bækur.is reuse terms for the bundled scans have not been verified; inclusion in this repository does not establish permission to redistribute them.

## Contributions

Text and data contributions are accepted under CC0 1.0; code contributions in `tools/` are accepted under MIT, as described above. Contributors must have the rights needed to submit their contributions under those terms. Third-party material must retain its source and rights information and must not be presented as covered by the project's grants.
