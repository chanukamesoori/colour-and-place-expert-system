# B10 — Fundamentals and Applications of Colour Engineering

Phil Green (ed.), Wiley, 2024. Targeted extraction from the supplied 756-page PDF. Section references use the book's numbered sections. All rules are candidate implementation rules, not verbatim prescriptions or professionally validated thresholds.

## Candidate production rules (18)

| ID | IF | THEN | Source section | Explanation |
|---|---|---|---|---|
| B10-R001 | physical colour data are acquired | record illuminant, observer and measurement geometry | 1.5–1.6, 2.4–2.6 | Measurements need comparable conditions |
| B10-R002 | physical measurements differ in geometry | flag comparison as conditional | 1.6 | Directional reflection affects measurement |
| B10-R003 | colour difference is needed for similar finishes under common reference conditions | prefer CIEDE2000 for small colour differences | 2.17–2.19 | Addresses nonuniformity of simple Lab distance |
| B10-R004 | colour comparison concerns saturated or near-neutral colours | avoid interpreting equal Euclidean Lab distances as equal perceived differences | 2.13 | Perceptual uniformity is imperfect |
| B10-R005 | a colour difference metric is used across differing viewing conditions | mark result conditional and request matched-condition samples | 2.14 | Adaptation and surround affect comparisons |
| B10-R006 | colour tolerance is needed | request application-specific acceptability threshold or expert assessment | 2.16, 2.27–2.35 | Perceptibility and acceptability differ |
| B10-R007 | two materials have different gloss or texture | compare total material appearance as well as colour difference | 2.15, 14.1 | Colour numbers alone are insufficient |
| B10-R008 | finish is textured | assess lightness variations and texture in representative samples | 2.15 | Texture changes perceived colour differences |
| B10-R009 | material is evaluated | store colour, texture, gloss and translucency separately | 14.1 | Total appearance combines multiple attributes |
| B10-R010 | illumination or viewpoint changes for glossy material | reassess highlights and apparent gloss | 14.2.3, 15.2 | Directional appearance varies |
| B10-R011 | material transmits or scatters light | assess its translucency with representative thickness and lighting | 14.3 | Appearance depends on viewing conditions |
| B10-R012 | material rendering requires directional appearance and sufficient measurement data exist | consider a BRDF-based model | 15.2–15.4 | Models reflection as a function of incident and viewing direction |
| B10-R013 | only a single colour coordinate is available | prohibit claims of physically accurate gloss or directional rendering | 14.1, 15.2 | Insufficient optical information |
| B10-R014 | digital preview uses RGB | specify encoding and reference space | 8.2–8.5, 16.2 | RGB numbers require interpretation |
| B10-R015 | palette is outside target display gamut | flag or map preview colours without altering physical colour specification | 9.1, 10.3, 16.3–16.4 | Reproduction constraints differ by device |
| B10-R016 | physical colour is inferred from an uncalibrated photograph | mark approximate, never measured | 4.5–4.10, 5.3 | Capture and processing affect colour |
| B10-R017 | final palette is communicated through screen or print | disclose reproduction differences and request actual finish samples | 6.4–6.6, 10, 14–15 | Device output is not material appearance |
| B10-R018 | two palettes are ranked by client preference | keep subjective preference separate from numerical colour accuracy | 13.2, 13.4 | Accuracy is not the same as preference |

## Input dictionary
`colour_encoding`, `reference_white`, `standard_observer`, `measurement_geometry`, `data_origin` (measured/manufacturer/digital-estimate/unknown), `gloss`, `texture`, `translucency`, `sample_thickness`, `viewing_direction`, `light_direction`, `display_gamut`, `match_required`, `acceptability_tolerance` (optional, validated), `delta_e_00`, `physical_sample_status`.

## Implementation
Use deterministic sRGB-to-CIELAB conversion with declared reference white for the existing digital catalogue. Use CIEDE2000 for matching a requested swatch, not for scoring harmony. For measured material data preserve original measurement metadata; do not silently combine different whites or geometries. Any tolerance is application-specific and must be validated. Separate digital preview, physical specification and material appearance. CLIPS owns recommendations and rule traces; a deterministic numerical helper can compute colour coordinates and distances. No ML required.

## Tests
1. Matching digital colours returns zero distance under identical encoding and reference.
2. Identical Lab values with matte and glossy finish trigger a finish comparison, not total-appearance equivalence.
3. Unknown measurement geometry prevents unconditional physical matching.
4. Photograph-derived colour remains an estimate.
5. No threshold supplied: no automatic physical match acceptance.
6. Out-of-gamut preview retains the original specified colour and marks the display approximation.

## Limits
Targeted extraction; not an exhaustive reading. No material measurements or colour-difference algorithm implementation was performed. Chapter references support the principles; the rules and suggested workflow are synthesized for interior design.
