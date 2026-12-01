# Grasnytjar source indexes

Structured access to the reviewed historical text. These files contain source entries and names, not modern plant identifications or game data.

| File | Contents | Editing |
| --- | --- | --- |
| [plant_entries.json](plant_entries.json) | 216 units: 190 numbered entries, one unnumbered entry, 25 printed cross-references | Generated from the transcription |
| [plant_names.csv](plant_names.csv) | 1,187 historical name records in Icelandic, Latin, Danish, Norwegian, German and Swedish | Generated from the text and reviewed Latin-reference CSV |
| [ailment_attestations.csv](ailment_attestations.csv) | 152 cited historical ailment-name occurrences | Reviewed source annotations; update with direct backing |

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

The shared [association catalogue](../../../catalogue/README.md#reviewed-associations) includes four reviewed links from this book: loss of rumination in livestock, poor digestion and sluggish stools in people with holds-veiki, and the horse-collapse definition called trøll-ridinn. They preserve the source’s conditions and attributions without adopting treatment efficacy or supernatural explanations. The holds-veiki observation is anchored to its actual passage, rather than a different plant’s remedy mention.
