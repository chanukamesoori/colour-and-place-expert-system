# Interior Colour Selection Expert System — Source B03

## Source and scope
Sanzo Wada, *A Dictionary of Color Combinations*, Seigensha, Japanese edition of the collection originally published in 1933–1934. Uploaded PDF: 356 pages. The introductory text, table of contents, sample layouts and index were inspected visually; all 228 palette-bearing pages were sampled programmatically. Printed page = PDF page minus 2 in the relevant sections. The Japanese text is paraphrased from visible pages; scan text is noisy. This is a historical colour reference, not an interior safety or technical lighting manual.

## Catalogue
- 120 two-colour entries, IDs 001–120, printed pp. 26–85 (PDF 28–87).
- 120 three-colour entries, IDs 121–240, printed pp. 88–147 (PDF 90–149).
- 108 four-colour entries, IDs 241–348, printed pp. 150–257 (PDF 152–259).
- Section divider pages 25, 87, 149; index starts 259; colour samples start 282.
- The original index gives colour names and CMYK reference values (printed pp. 259–281). These were NOT transcribed comprehensively.
- Companion JSON and CSV hold 348 palette records and 1032 swatch occurrences (not necessarily distinct colours). RGB values are median samples of small interior swatch patches in the uploaded scan, not measured physical colour, official RGB or exact CMYK conversions. Sampling coordinates were visually checked in contact sheets; all entries have the expected count and sequential ID. Scan lighting, paper ageing, reproduction and colour management may distort appearance. Do not infer physical LRV, regulatory compliance, paint match or exact accessibility contrast from these values. Four-colour source order is top, left, right, bottom; this is not a prescribed design hierarchy.

## Knowledge extracted
- Printed pp. 18–21: colour composition can follow familiar conventions or deliberately explore new combinations. Wada describes two broad tone approaches, similar and contrasting, with bright, dark, pale, deep/intense and mixed variants. These are guiding classifications, not mandatory formulas. Similar-tone composition does not necessarily imply identical hue.
- Printed pp. 22–23: warm/cool character has subtleties within hue families. Transparency, opacity, pigment medium and substrate alter appearances; identical colourants applied to different materials may look different.
- Printed pp. 23–24: swatches displayed at equal area do not prescribe actual colour quantities. Relative visible area can be varied experimentally, and apparent colour changes with scale. Large painted surfaces need evaluation independently of small swatches.

## New variables
palette_id, source_order, palette_size, source_swatch_rgb, candidate_harmony_mode (similar/contrasting/mixed), hue, lightness_proxy, saturation_proxy, colour_temperature_tendency, material_substrate, opacity, surface_finish, surface_area, colour_role, existing_fixed_colour, desired_atmosphere, sample_review_status. Digital attributes are approximate; physical properties require separate data.

## Candidate production rules
All are proposed operationalizations pending expert validation. H = source-derived design heuristic; M = source-derived methodology; I = implementation adaptation informed by source, not a literal rule from the book.

| ID | Module | IF | THEN | Printed pages | Type |
|---|---|---|---|---|---|
| B03-R001 | Harmony | Similar tonal composition desired | Consider palettes with related tone characteristics, without requiring identical hue | 20–21 | H |
| B03-R002 | Harmony | Contrasting tonal composition desired | Consider combinations with distinct tonal characteristics | 20–21 | H |
| B03-R003 | Harmony | A bright, dark, pale or deep tonal objective is specified | Select candidates matching the relevant tonal tendency | 20–21 | I |
| B03-R004 | Harmony | Mixed tonal composition desired | Permit variation in lightness and intensity | 20–21 | H |
| B03-R005 | Harmony | Conventional harmony categories do not meet the design objective | Allow designer-reviewed alternatives rather than rejecting all unconventional combinations | 18–21 | M |
| B03-R006 | Hue | Warm or cool appearance is requested | Assess the specific hue nuance rather than assuming a fixed temperature for the entire hue family | 22 | H |
| B03-R007 | Material | Colourant will be applied to a different substrate | Request material-specific sample assessment | 22–23 | H |
| B03-R008 | Material | Transparent and opaque finishes are being compared | Evaluate appearance separately for each medium | 22–23 | H |
| B03-R009 | Composition | Palette is selected for an actual room | Determine visible colour areas independently of equal-area book swatches | 23–24 | M |
| B03-R010 | Composition | A palette is visually unbalanced at proposed areas | Adjust relative colour quantities and compare alternatives | 23–24 | M |
| B03-R011 | Composition | Colour moves from a small swatch to a large surface | Test a larger sample before final acceptance | 23–24 | H |
| B03-R012 | Catalogue | Two, three or four candidate colours are requested | Retrieve records of matching palette size; preserve source ID | 12, 26–257 | I |
| B03-R013 | Catalogue | A catalogue entry is used for interior design | Assign surface roles using B01/B02 rules rather than source swatch order | 23–24 | I |
| B03-R014 | Catalogue | A source combination contains a fixed material-compatible colour | Consider it as a candidate subject to other design requirements | 22–24 | I |
| B03-R015 | Validation | A candidate uses scanned RGB values | Mark values approximate and require actual material/paint sample verification | 22–24; scan limitation | I |
| B03-R016 | Decision | A catalogue candidate conflicts with an essential functional or accessibility constraint | Revise colour allocation or reject the candidate; explain the conflict | 18–24; B02 prioritization | I |

## Proposed CLIPS integration
Keep palette records as facts (one multifield of RGB strings per palette). Infer room constraints from B01 and B02; filter and rank candidate palettes, then assign surface roles. Derived hue/lightness/chroma proxies can assist search; HSV or CIELAB values calculated from scan RGB are not calibrated physical measurements. Do not use a fixed 60–30–10 rule, infer a universal mood, assume source order denotes dominance or present a suitability score as a probability. If an exact paint is required, request manufacturer or measured sample data. Preserve the original palette ID even when adding a neutral or changing a colour; mark such a result as an adapted palette.

Example facts (schematic):
```clips
(deftemplate palette (slot id) (slot pdf-page) (multislot colors) (slot precision))
(assert (palette (id B03-P003) (pdf-page 29) (colors "#CCC298" "#9C4919") (precision scan-approximate)))
```

## Validation cases
1. A low-daylight living room with a preference for warm earth tones: consider 003 as a candidate, assess larger wall samples; darker warm colour as optional accent, not prescribed by Wada.
2. A calm study where a vivid contrasting palette is selected: flag visual complexity and test a subdued or small-accent adaptation.
3. A visually impaired occupant and low-contrast palette: prioritize functional visibility from B02; physical contrast assessment is required.
4. Identical digital colour on timber and painted plaster: request separate finish samples.
5. Palette source order changed to suit a room: retain original source ID and store assignment separately.

## Cumulative status
B01: 68 rule records; B02: 34; B03: 16; total 118 candidate rule records before deduplication. B03 separately contributes 348 palette facts. No professional validation completed. Existing rule counts are carried forward from earlier deliverables. Book 01 (incomplete Pile upload) was not included as a valid source.
