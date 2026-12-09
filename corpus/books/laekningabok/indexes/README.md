# Lækningabók source indexes

| File | Contents | Source |
| --- | --- | --- |
| [sections.json](sections.json) | Sections, chapter introductions, recipes, registers and errata, with ordered text blocks and page locations. | Generated from the transcription. |
| [plant_register.csv](plant_register.csv) | Plant-register entries, including literal Latin names and cross-references. | Generated from the register. |
| [ailment_attestations.csv](ailment_attestations.csv) | Historical ailment names with exact passages and citations. | Curated annotations. |

## Interpreting the indexes

Logical section order and printed labels are separate: §162 is absent, and logical §287 is printed as 237. Recipes are identified by `kind = recipe`. Errata remain separate from body readings.

Topic headings carry forward until a new topic. This supports navigation; an ailment association still requires passage-level evidence. A footnote's physical source unit may differ from the topic it answers.

Plant-register `entry_text` preserves the printed names and Latin wording. `see_target` is an unresolved printed cross-reference, not a modern taxonomic identification. An ailment attestation records a heading or mention, not a complete symptom profile.

Qualified text blocks retain `text`, a label-free `transcribed_text`, and `editorial_annotation_ids` pointing to the [reading registry](../reference/transcription-annotations.json). Removing the visible label does not resolve the reading; see the [annotation format](../../../reference/annotations.md).

Shared symptom evidence, associations and selected remedies are in the [catalogue](../../../../catalogue/README.md).
