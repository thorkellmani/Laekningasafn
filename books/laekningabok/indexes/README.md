# Lækningabók source indexes

Structured access to the historical text, separate from interpretation for a game or a modern medical system.

| File | Contents | Editing |
| --- | --- | --- |
| [sections.json](sections.json) | 389 units, including 319 numbered sections, ten chapter introductions, 30 recipes, indexes, plant register and errata | Generated from the assembled transcription |
| [plant_register.csv](plant_register.csv) | 51 printed plant-register entries, retaining Latin and `see` wording | Generated from the register |
| [ailment_attestations.csv](ailment_attestations.csv) | 163 exact historical ailment-name occurrences and their citations | Reviewed source annotations |

The database exposes the first two as `laekningabok_sections` and `laekningabok_plants`; this book's raw ailment names appear in `ailment_attestations`.

## Regeneration and source authority

From the repository root:

```sh
python3 tools/build_transcriptions.py
python3 tools/build_indexes.py
python3 tools/build_indexes.py --check
python3 tools/build_database.py
```

The source parser lives in `tools/extract_laekningabok.py`; downstream game importers delegate to it. Generated index files are projections of the editable text, not another transcription to edit. The ailment CSV is separately curated and must retain direct page-level backing.

Ordered JSON blocks preserve their original wording and page. Stable UUIDs are retained for consumer compatibility. The historical namespace strings used for those IDs do not imply game-specific data.

## Decisions and pitfalls

- Preserve both logical section order and the printed section label. §162 is missing; logical §287 is printed as 237. The index records that distinction instead of repairing the transcription.
- Recipes are the `kind = recipe` rows, numbered 1–30. Their ingredient wording and apothecary symbols stay literal. No ingredient substitution, modern dosage or remedy efficacy is inferred.
- Index letters, errata and the plant register are source units, not new ailment concepts. Errata remain a separate section and are not silently applied to body text.
- Topic headings carry forward across following sections until a new heading/topic. That is structural navigation, not an assertion that every nearby complaint belongs to the same modern diagnosis.
- Plant-register rows retain their whole `entry_text`, printed names, literal Latin and unresolved `see_target`. No modern taxonomic equivalence is added.
- An ailment attestation records exactly a printed heading or mention. Keep any Latin spelling as printed. The index does not import modernized game labels, ailment merges, patient manifestations or animations.
- Do not infer a disease profile or treatment efficacy from an incidental name or remedy indication. Whole-term, exact-block and page checks are required for added attestations.

The detailed letter forms, half sign, clean misprints and formatting decisions remain in [transcription/README.md](../transcription/README.md) and the linked [book-specific rulings](../reference/glossary-differences.md).

## Reviewed symptom associations

The shared [association catalogue](../../../catalogue/README.md#reviewed-associations) has an initial reviewed set under Qvefsótt (§117 heading, descriptions §118–119) and Hlustarverk (§185 editorial footnote). It references the raw heading attestations here, preserving source qualifications. Other candidate links remain unreviewed; do not infer them from shared section context alone.
