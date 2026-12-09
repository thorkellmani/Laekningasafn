# Evidence and associations

Catalogue labels are editorial descriptions, not quotations or modern diagnoses. Each concept has at least one cited passage. Historical wording remains in the transcription; `exact_excerpt` contains the quoted evidence and `source_context` its surrounding text.

## Evidence kinds

| Kind | What the passage supports |
| --- | --- |
| `description` | A finding described in its historical context. |
| `named_complaint` | The complaint is named, often as a remedy target. This alone supplies no symptom profile. |
| `question_prompt` | The author asks about an observation. This does not establish a positive finding in a patient. |

An observation's subject, conditions, alternatives, timing and treatment context matter. A procedure-induced finding is distinct from a spontaneous symptom. Medical plausibility or proximity to another term does not establish an association.

## Associations

`ailment_symptoms.csv` connects historical ailment-name occurrences to descriptive evidence. `qualification_excerpt` is an exact source span; `qualification_summary` is an editorial summary. Both qualify the relationship and belong with it when displayed.

| `review_basis` | Citation relationship |
| --- | --- |
| `heading_context` | A heading governs the passage within an uninterrupted topic. |
| `same_unit` | The named condition and finding are connected within one source unit. |
| `explicit_context` | A reviewed connection crosses source units, such as a continuing note. |

`context_unit_ids` lists the relevant source units, including intervening context where needed. These resolve against each book's entry/section index. Physical location alone does not assign a footnote to a nearby heading. The basis describes citation structure, not medical confidence.

## Page labels

`printed_page_label` preserves the printed label; the required, 1-based `pdf_page` identifies the scan leaf even when labels repeat or are wrong.

| Printed label | `printed_page_label` | Legacy `printed_page` |
| --- | --- | --- |
| Arabic 60 | `60` | `60` |
| Roman V | `V` | Empty / NULL |
| Inferred [1] | `[1]` | `1`, retained for compatibility |
| Unnumbered | Empty / NULL | Empty / NULL |

Section and entry numbers are logical locators; `printed_section_label` and `printed_entry_label` retain the source's numbering.

## Qualifications and coverage

Unclear or supplied readings retain their [editorial annotations](../../corpus/reference/annotations.md). Label-free candidate text remains qualified by those records. An empty annotation list does not imply verification.

`source_review.csv` records symptom-extraction decisions for indexed units, including no-addition and deferred cases. This is separate from transcription accuracy and remedy coverage. Validation checks citations and references; it does not establish historical meaning or medical efficacy.
