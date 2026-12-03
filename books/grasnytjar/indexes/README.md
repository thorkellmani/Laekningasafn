# Grasnytjar source indexes

Structured access to the reviewed historical text. These files contain source entries and names, not modern plant identifications or game data.

| File | Contents | Editing |
| --- | --- | --- |
| [plant_entries.json](plant_entries.json) | 216 units: 190 numbered entries, one unnumbered entry, 25 printed cross-references | Generated from the transcription |
| [plant_names.csv](plant_names.csv) | 1,187 historical name records in Icelandic, Latin, Danish, Norwegian, German and Swedish | Generated from the text and reviewed Latin-reference CSV |
| [ailment_attestations.csv](ailment_attestations.csv) | 153 cited historical ailment-name occurrences | Reviewed source annotations; update with direct backing |

The same records are published in the depot database as `plants`, `plant_names` and the Grasnytjar rows of `ailment_attestations`. The JSON preserves ordered source blocks with printed/PDF page locations.

## Regeneration

From the repository root:

```sh
python3 tools/build_transcriptions.py
python3 tools/build_indexes.py
python3 tools/build_indexes.py --check
python3 tools/build_database.py
```

The full parsing implementation lives in the depot's `tools/extract_grasnytjar.py`; the game's importer delegates to it. Source-only SQL exports preserve the established UUIDs so existing consumers keep their links. Legacy namespace strings are compatibility identifiers, not game interpretation.

Do not edit generated snapshots independently. Make a transcription or reference correction, regenerate and inspect the diff. The separate ailment-attestation CSV is curated source evidence and is validated, not inferred or overwritten by regeneration.

## Names, normalization and pitfalls

- `name` is an extracted search label, not necessarily a verbatim whole printed phrase. `source_text` and the exact `source_context` preserve what supports it, with PDF/printed page and file locators.
- `editorial_annotation_ids` is a JSON list linking a name occurrence to the [localized annotation registry](../reference/transcription-annotations.json). In particular, the Latin-register occurrence of `Lichen fruticulosus perforatus` links to G-R001; the intact body occurrence is separate. Keep the IDs/registry with CSV or structural SQL exports. The database contains the full records in `editorial_annotations` and the joined `plant_name_annotations` view. An empty list does not certify a reading.
- Heading/name-line languages follow printed language markers. Extraction separates alternate names and omits descriptive qualifiers; the original line is retained for review.
- Latin-register labels can expand a repeated genus abbreviation. Preserve the printed wording, original reference and exact source context alongside that expansion. Expansion does not establish a modern taxon identity.
- The reviewed [Latin cross-reference table](../reference/latin-crossreferences.csv) retains all 306 rows, including printed reference errors. Four wrong source-to-body links are deliberately excluded from the associated name index; their printed names and reference problems remain in that reference table.
- A register-origin name's page refers to the register, not the plant entry it points to. Its printed page can be absent because those leaves are unnumbered.
- A printed `idem` stays `idem`; `reference_inherited` marks its inherited association. Do not present the resolved number from the comparison table as a number actually printed on that line.
- Keep logical entry order separate from literal Roman headings, including repeated/mistaken numerals. Printed `see` targets stay unresolved text; do not silently merge plants.
- Modern accepted herb names, scientific equivalences and judgement-based identifications are not included.

## Historical ailment attestations

Each row preserves the historical name, any literally supplied Latin label, the exact source block, book, source unit and page. `heading` and `mention` are evidence types, not diagnoses. Names in a remedy list attest a historical claim or complaint name; they do not prove efficacy or a complete disease profile.

These raw occurrences do not import the game's modernized ailment labels or editorial groupings. A name must occur as a whole term in its cited block. Latin labels and heading claims are checked against the source as well.

For transcription conventions and known glyph/numbering problems, start with [transcription/README.md](../transcription/README.md) and its linked character glossary.

The shared [association catalogue](../../../catalogue/README.md#reviewed-associations) includes five reviewed links from this book: loss of rumination in livestock, poor digestion and sluggish stools in people with holds-veiki, the horse-collapse definition called trøll-ridinn, and historically moldy-feed-associated rattling in livestock. They preserve the source’s conditions and attributions without adopting treatment efficacy or supernatural explanations. The holds-veiki observation is anchored to its actual passage, rather than a different plant’s remedy mention.

## Extraction pass completed

All 216 plant-entry/indexed cross-reference units have records in `catalogue/source_review.csv`: 190 numbered entries, unnumbered Sína and 25 cross-references. The pass adds 11 concepts, 46 citations and one qualified livestock lung-illness/rattling link. Other new evidence keeps historical remedy indications, anecdotes and attributed adverse effects separate. No plant names or earlier records were normalized again.

Distinguish actual patient effects from plant properties: dye colors, aromatic herbs, spoiled food, burning seaweed and moldy hay are not automatically patient coloration, breath odor, bad mouth taste or a specific disease. The near-blindness anecdote (§96) follows an eye application and later improves; it does not establish complete permanent blindness. Open bowel effects can be dietary/treatment effects, and animal findings retain their species. Older stird augu, svefn-letta, glám-skygnir and sexual-function wording remain deferred where noted.

The front matter (PDF 1–15) supplies publication and scope information, rather than additional specific patient findings. The registers (PDF 254–295) are navigation/name/claimed-use tables, not independent evidence of disease profiles. The closing letter (PDF 296–301) mentions the author's reduced working strength and three fingers holding a pen; it does not prove amputation or loss of seven fingers. Blank leaves and bindings add no findings.

The afterword (PDF 247–253) was also inspected and adds six exact page-level citations to the shared evidence CSV. These lie outside `plant_entries.json`, so their entry locators are blank and they are not counted among the 216 ledger units. No ailment link or fabricated entry ID was created. Its venesection blood description spans PDF 251–252, whose printed labels are 136–137 [sic]. Black/clotted blood and the salty liquid above it remain sample observations with historical claims intact. Named memory loss/ofsvefn and chewing-attributed mucus/mouth warmth do not become modern diagnoses or authored patient animations.

The [page-label format](../../../catalogue/README.md#page-labels-and-compatibility) now supports Roman labels and unnumbered leaves alongside required PDF locators. Do not substitute a PDF number for a printed label.

The [remedy pilot](../../../catalogue/README.md#remedy-and-preparation-pilot) indexes one topical branch of LXIII with exact material/preparation/use/claim quotations. It reuses the existing source unit; this does not imply remedy-extraction coverage of all216 units or turn the symptom ledger into a remedy ledger.
