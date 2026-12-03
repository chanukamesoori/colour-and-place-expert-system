# Interior Colour Selection Expert System — B06

Source: Gary Gordon, *Interior Lighting for Designers*, fifth edition, Wiley, copyright 2014, ISBN 978-0-470-11422-3. Uploaded PDF 370 pages. Printed main-text page n corresponds to PDF page n+18. Targeted extraction of relevant design chapters, not a complete chapter-by-chapter summary. All rules below are paraphrased engineering candidates, not verbatim prescriptions, current standards or expert-validated rules. No external research used.

## Knowledge model and facts

- Illuminance (lux): light incident on a surface; luminance (cd/m²): light emitted/reflected in a direction; brightness: subjective impression influenced by adaptation and contrast (pp. 11–14, 65–70). Do not use these interchangeably.
- Light-source SPD and material spectral reflectance jointly determine colour stimulus. CCT describes white-light appearance, not fidelity. CRI Ra is an average and can hide individual colour differences (pp. 56–62).
- Metamerism: two finishes that match under one illuminant can mismatch under another (p. 61). Check installed sources and daylight separately.
- For task-oriented interiors, Gordon suggests floor reflectance 20–50%, walls 50–70%, ceiling 70–90%, furniture/machinery 25–45%, work surfaces 25–50% (p. 236). Historical design guidance, not universal limits. Obtain measured/manufacturer reflectance (p. 237); never treat screen HEX as physical LRV.
- For ideal diffuse reflectors, a proposed implementation approximation is L ≈ Eρ/π, where E is incident lux and ρ is fractional reflectance. This is an engineering extension, not a general glare or interreflection simulation.
- Three lighting elements: ambient, focal glow and sparkle (pp. 27–29). Lighting patterns affect perceived spaciousness, clarity and pleasantness (pp. 30–33).
- Daylight heuristic: full-width, single-sided window; room depth about twice floor-to-window-head height, potentially 2.5 times with carefully controlled high reflectance (p. 75). Not a compliance threshold or reliable daylight prediction. Bilateral openings can extend reach. North/south examples in the book relate to its climatic context; do not transfer blindly to Sri Lanka near the equator.
- Task-oriented lighting guidance from historical IES categories (p. 235): common social/large tasks 4–20 fc (~43–216 lux); reading/writing task area 30–75 fc (~323–807 lux); these broad categories are not room-wide specifications. Obtain applicable current standards and professional calculations.

## Input dictionary (extensions to B01–B05)

| Fact | Type / units |
|---|---|
| light-source-id | identifier per source |
| CCT | kelvin, measured/specification/unknown |
| CRI-Ra | numeric or unknown |
| SPD | manufacturer spectrum reference or unknown |
| light-scene | day/evening/task/other |
| task-illuminance, wall-illuminance | lux, separately measured or unknown |
| luminance | cd/m² by surface/viewpoint, optional |
| surface-reflectance | fraction 0–1, measured/specification/unknown |
| finish | matte/satin/gloss/specular/unknown |
| surface-texture | smooth/rough/unknown |
| distribution | direct/indirect/diffuse/concentrated/mixed/unknown |
| ambient, focal, sparkle | low/medium/high/unknown |
| direct-glare, reflected-glare | present/absent/unknown |
| window-head-height, room-depth | metres; depth perpendicular to primary window |
| full-width-window, opposite-openings | yes/no/unknown |
| orientation | azimuth or cardinal direction |
| daylight-distribution | even/uneven/unknown |
| shading | fixed/adjustable/none/unknown |
| glazing | type, tint, transmission if known |
| lighting-flexibility | fixed/adjustable/unknown |
| task-location | fixed/variable/unknown |
| visual-task-demand | low/moderate/high/unknown |
| sample-match | pass/fail/unknown per scene |
| lighting-verification | measured/calculated/mock-up/pending |

## Candidate production rules

Each row is IF → THEN with printed page provenance. Recommendations are advisory and can be superseded by higher-priority safety, accessibility and task constraints. Unknown values must not be treated as false.

| ID | IF | THEN | Printed pp. |
|---|---|---|---|
| B06-R001 | Lighting design not established | Identify surfaces and objects to illuminate before selecting luminaires | 3–5 |
| B06-R002 | User wants brighter appearance | Assess surface luminance and surroundings, not just incident lux | 11–12, 43–44 |
| B06-R003 | Brightness changes sharply between adjoining zones | Review adaptation and safe transitions | 12, 19–21 |
| B06-R004 | Older occupants or reduced visual discrimination reported | Assess task lighting, contrast and glare together | 19–21 |
| B06-R005 | Complex concentration task | Prefer restrained environmental stimulation | 22–23 |
| B06-R006 | Routine task and monotonous surroundings | Consider moderate variation | 23, 33–35 |
| B06-R007 | Desired atmosphere is quiet | Consider balanced ambient lighting with restrained focal contrast | 27–29 |
| B06-R008 | Feature requires visual emphasis | Consider focal illumination relative to ambient | 27–29, 226 |
| B06-R009 | Festive or decorative highlights desired | Consider controlled sparkle; screen for glare | 27–29, 53–55 |
| B06-R010 | Room should appear larger | Evaluate perimeter and vertical surface illumination | 30–32 |
| B06-R011 | Public interaction is desired | Support facial clarity with appropriate general illumination | 30 |
| B06-R012 | Intimacy is desired | Consider selective nonuniform lighting while retaining safe visibility | 30–33, 227–229 |
| B06-R013 | Navigation visibility is poor | Increase usable visibility before preserving a dim aesthetic | 33 |
| B06-R014 | Large dark low-reflectance surfaces and dim appearance | Consider lighter finishes or revised lighting distribution | 43–45 |
| B06-R015 | Indirect lighting is planned | Check ceiling and wall reflectance before palette approval | 43–45, 236 |
| B06-R016 | Large light surfaces reduce intended dramatic contrast | Review interreflection, surface distribution and focal light | 44–45 |
| B06-R017 | Rough material texture should be emphasized | Consider grazing light | 45–46 |
| B06-R018 | Smooth wall imperfections should be minimized | Consider diffuse frontal wash rather than grazing | 46 |
| B06-R019 | Fine surface detail must be visible | Consider diffuse fill to soften excessive shadows | 46–49 |
| B06-R020 | Glare reported | Investigate direction, luminance, area and position, not wattage alone | 49–53 |
| B06-R021 | Glossy task surface causes reflections | Consider low-gloss finish and reposition lighting | 53 |
| B06-R022 | Glossy retained feature causes reflections | Review reflected field of view and shield/reposition bright sources | 213–214 |
| B06-R023 | Source spectrum lacks wavelengths important to a material | Flag possible colour distortion; test alternative sources | 56–58 |
| B06-R024 | Two sources have equal CCT | Do not infer equal colour rendering; request CRI/SPD and samples | 58–59 |
| B06-R025 | Two sources have equal CRI and CCT | Do not assume identical rendering; inspect critical colours | 59 |
| B06-R026 | Colour match changes between scenes | Flag possible metamerism and seek robust material pairing | 61 |
| B06-R027 | Lighting is unknown | Request source data; compare samples under spectrally distinct lights | 61 |
| B06-R028 | Warm relaxed atmosphere desired | Consider warm white with suitable light distribution and quantity | 60–61 |
| B06-R029 | Visual clarity desired | Consider neutral/cooler white as candidate and verify task visibility | 60–61 |
| B06-R030 | Daylight depth inadequate with single-sided window | Assess window-head height, depth, reflectance and supplemental lighting | 74–75 |
| B06-R031 | Daylight distribution uneven | Evaluate higher/bilateral openings, light shelves or supplementary light | 74–78 |
| B06-R032 | Direct sun creates glare or heat gain | Investigate shading while preserving useful daylight | 79–83 |
| B06-R033 | Tinted glazing present | Assess daylight appearance through actual glazing | 83 |
| B06-R034 | Multiple LED luminaires illuminate adjacent surfaces | Check colour consistency and sample appearance | 129–132 |
| B06-R035 | Walls look patchy due to unintended downlight scallops | Consider suitable wallwash/perimeter lighting | 209–212 |
| B06-R036 | Fixed detailed task location | Consider task-ambient lighting with adequate local illuminance | 214–215 |
| B06-R037 | Task location changes frequently | Consider flexible or general-ambient distribution | 214–215 |
| B06-R038 | Task-oriented room surface reflectance outside source guideline | Flag review of efficiency, brightness and glare; do not automatically reject | 236–237 |
| B06-R039 | Task illuminance unknown or unverified | Request measurement or photometric calculation before compliance claim | 234–247 |
| B06-R040 | Final palette and lighting not physically checked | Mark provisional; require actual finishes and intended sources in mock-up | 247 |

## Inference and conflict resolution

1. Ask about room activities, existing light scenes, surfaces, actual glare and ability to modify lighting. Ask only unresolved high-impact questions.
2. Infer lighting requirements independently from palette preferences. Retrieve Wada candidates and allocate surface roles using B01–B05.
3. Evaluate each allocation in every important lighting scene. A missing SPD or reflectance is an uncertainty flag, not a fabricated value.
4. Safety and functional visibility outrank optional mood and accent rules. Prefer modifying lighting or surface allocation over unnecessarily discarding client-preferred hues. If constraints cannot be met, present alternatives and reasons.
5. Use rule IDs and source page references in the explanation trace. Do not report a calibrated confidence percentage without validation data.

## CLIPS illustration (not executed)

```clips
(deftemplate surface
  (slot role) (slot finish) (slot reflected-glare))
(deftemplate recommendation
  (slot rule-id) (slot action))
(defrule b06-r021
  (surface (role work-surface) (finish glossy) (reflected-glare present))
  (not (recommendation (rule-id B06-R021)))
  =>
  (assert (recommendation (rule-id B06-R021)
     (action review-matte-finish-and-light-position))))
```

## Validation cases

- Narrow room, dark paint, low daylight: flag lighting and reflectance together, offer lighter walls or a revised lighting scene; never claim guaranteed enlargement.
- Same CCT/CRI from two lamps, different upholstery appearance: recommend installed-source comparison; do not report exact predicted HEX.
- Matte vs glossy kitchen worktop under a spot: review reflected glare and task detail.
- Rough terracotta feature and smooth plaster adjacent: grazing light for texture, diffuse wash for smooth surface, subject to glare checks.
- South or north-facing Sri Lankan room: request local observed sun exposure and shading; no imported cardinal-direction absolute.
- Older occupant, dim luxury interior: preserve aesthetic through accents, but verify safe visibility and glare.
- Matching paint and textile in daylight, mismatching at night: flag possible metamerism and test alternatives under both scenes.

## Scope and limitations

This source dates to 2014. LED market, efficacy, health claims, product details and cited standards may be outdated; no medical or fixed circadian prescriptions encoded. No photometric simulation, spectral measurement or CLIPS execution performed. Numerical guidance applies only to its stated context. Proposed implementation thresholds and priority rules must be tested and independently reviewed by an interior designer or lighting specialist. 40 new candidate records; historical cumulative count 174 + 40 = 214 before deduplication, not 214 independently validated rules. Palette catalogue remains 348 entries and 26 prior mood profiles.
