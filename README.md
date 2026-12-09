# Lækningasafn

A linked collection of medical and botanical knowledge from two historical Icelandic books.

| Book | Author | Edition | Read | Scan |
| --- | --- | --- | --- | --- |
| **Grasnytjar** | Björn Halldórsson | 1783 | [Contents](books/grasnytjar/transcription/README.md) · [Complete text](https://github.com/thorkellmani/transcription-depot/releases/latest/download/grasnytjar.md) | [Bækur.is](https://baekur.is/bok/5a8eb85a-396f-4a31-90c0-0ba113c2c581) |
| **Lækningabók fyrir almúga** | Jón Pétursson | 1834 | [Contents](books/laekningabok/transcription/README.md) · [Complete text](https://github.com/thorkellmani/transcription-depot/releases/latest/download/laekningabok.md) | [Bækur.is](https://baekur.is/bok/48e797f0-2c3d-412f-ba22-c6a9884fb3cf) |

Edition details and review histories: [Grasnytjar](books/grasnytjar/README.md) · [Lækningabók](books/laekningabok/README.md).

## Data

[**Download the SQLite database**](https://github.com/thorkellmani/transcription-depot/releases/latest/download/transcription-depot.sqlite3) containing the transcriptions, metadata and cited indexes. It is built from the sources for each release and can be downloaded without the PDFs or Git LFS.

The [catalogue](catalogue/README.md) documents historical terms, associations and selected remedies, with supporting passages and qualifications.

## Source scans

The scans come from **Bækur.is**, the digital book collection of the National and University Library of Iceland. Local PDFs and scan crops use Git LFS. After cloning, download them with:

```sh
git lfs install
git lfs pull
```

## License

Transcription and editorial contributions: [CC0 1.0](LICENSE). Maintenance scripts: [MIT](tools/LICENSE). These licenses do not grant rights to third-party source scans.
