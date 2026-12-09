# Grasnytjar source indexes

| File | Contents | Source |
| --- | --- | --- |
| [plant_entries.json](plant_entries.json) | Plant entries and printed cross-references, with ordered text blocks and page locations. | Generated from the transcription. |
| [plant_names.csv](plant_names.csv) | Historical plant names and their source occurrences. | Generated from the text and Latin-reference table. |
| [ailment_attestations.csv](ailment_attestations.csv) | Historical ailment names with exact passages and citations. | Curated annotations. |

## Interpreting names

`name` is an extracted label; `source_text` and `source_context` retain its source wording. Alternate names may be separated, descriptive qualifiers omitted, and repeated Latin genus abbreviations expanded. These operations do not establish modern plant identities.

A register occurrence is located on its register page. `printed_reference` retains the reference as printed; `reference_inherited` identifies an association inherited from `idem`. Logical entry order remains distinct from literal Roman headings.

The [Latin cross-reference table](../reference/latin-crossreferences.csv) retains all register rows, including reference errors. Four erroneous source-to-body links are excluded from the associated name index.

Names with `editorial_annotation_ids` retain the qualifications in the [reading registry](../reference/transcription-annotations.json). The [annotation format](../../../reference/annotations.md) explains their export treatment.

An ailment attestation records a name, not a complete symptom profile. Cross-book interpretations and afterword evidence are in the [catalogue](../../../../catalogue/README.md); the afterword is outside the plant-entry index.
