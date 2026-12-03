# Interior Colour Selection Expert System — Source B04

## Source and scope
Josef Albers, *Interaction of Color*, Revised and Expanded Edition. Uploaded document: 13 image-only PDF pages, including cover. This is an excerpt, not the complete book. PDF page references below use the one-based PDF page index, not original printed pagination. Chapters IV, VI, XV and XVII are represented by plates; chapters VII–XIII are represented by selected text and illustrations. All available pages were inspected visually. No outside source is used. Albers's exercises support qualitative perceptual reasoning; they do not give calibrated appearance predictions or interior safety thresholds.

## Core source-derived knowledge
- PDF 9, chapter IV: the same ochre strip appears to be two different colours against different grounds; the plate demonstrates why isolated swatches cannot fully describe appearance.
- PDF 10, chapter VI: two identical X forms appear different on violet and yellow grounds. The foreground and background relationship matters.
- PDF 2, chapter VII: different foreground colours can be made to look alike through their surroundings. Ground hue and lightness can reduce or accentuate differences; perceived similarity is not evidence of physical colour identity.
- PDF 3, chapter VIII: a sustained red stimulus followed by a white field is used to demonstrate a complementary after-image. For implementation, store temporal exposure separately from spatial adjacency. Do not adopt the excerpt's simplified receptor explanation as a validated physiological model.
- PDF 4–5, chapter IX: opaque papers can suggest a mixture and apparent transparency when placed as an intermediate colour in overlapping shapes. The colour and geometry jointly influence the illusion.
- PDF 5–6, chapter X: projected-light mixtures and pigment/reflected-light mixtures are distinguished. Do not equate screen RGB averaging with real paint mixing. The chapter discusses optical mixtures separately as well.
- PDF 6–8, chapter XI: mixture appearance depends on proportions and parent colours. Relative intermediate appearance is important; boundaries that appear softer can suggest connection, while harder boundaries may suggest separation. Colour arrangement can evoke spatial depth.
- PDF 8 and 11, chapters XII–XIII: fine repeated pattern colours can visually combine; changing a recurring colour can alter the overall impression (Bezold effect). Size and viewing distance matter. Page 11 compares repeated red/gray bands with different recurring light/dark bands.
- PDF 12, chapter XV: the intersection plate demonstrates an apparent layered/sculptural effect through colour boundaries and shape.
- PDF 13, chapter XVII: an apparent translucent film across multiple backgrounds is created with opaque paper. Apparent transparency is not physical transparency.

## New facts / variables
`surface_id`, `surface_role`, `nominal_colour`, `colour_source_precision`, `adjacent_surface_ids`, `background_colour`, `foreground_colour`, `relative_lightness`, `hue_relationship`, `visible_area`, `boundary_strength`, `pattern_scale`, `pattern_density`, `viewing_distance`, `viewing_position`, `exposure_duration`, `colour_transition`, `mixing_medium` (projected-light / pigment / optical-pattern / unknown), `overlay_intent`, `perceived_match`, `appearance_review_status`, `critical_boundary`, `lighting_scenario`, `material_sample_status`.

Digital RGB/HEX and any derived lightness/hue metrics are screening aids only. Keep nominal colour separate from observer-reported appearance. Unknown facts should remain unknown until measured or observed; do not invent numerical thresholds.

## Candidate production rules
H = source-derived qualitative heuristic; M = source-derived method; I = system implementation adaptation. Conditions and conclusions are proposed operationalizations for interior use, not direct quotations or universally proven laws. All pending expert validation.

| ID | Module | IF | THEN | PDF pages | Type |
|---|---|---|---|---|---|
| B04-R001 | Adjacency | Same nominal colour appears in different surrounds | Assess each context independently; retain identical nominal colour identifiers | 9–10 | H |
| B04-R002 | Adjacency | Adjacent background changes | Re-evaluate foreground appearance and palette suitability | 2, 9–10 | H |
| B04-R003 | Adjacency | Two different samples appear similar | Do not merge nominal identities; compare against a common surround | 2 | M |
| B04-R004 | Adjacency | Foreground/background hues or lightness differ substantially | Flag possible contextual contrast and request paired sample comparison | 2, 9–10 | I |
| B04-R005 | Adjacency | A surface candidate is evaluated only as an isolated swatch | Request a view alongside its actual neighbouring finishes | 9–10 | I |
| B04-R006 | Adjacency | Surrounding colour data is unknown | Ask for adjacent wall, ceiling, floor or furniture colours as applicable | 9–10 | I |
| B04-R007 | Temporal perception | A strongly coloured field is viewed for a sustained period before a neutral field | Flag possible transient after-image; review viewing sequence if relevant | 3 | I |
| B04-R008 | Temporal perception | Observer reports an apparent colour change after shifting gaze | Distinguish after-image review from simultaneous adjacency review; avoid changing nominal colour automatically | 3 | I |
| B04-R009 | Mixing | User requests a physical pigment mixture from digital colour values | Do not treat additive RGB arithmetic as a paint mixing formula; request actual pigment/finish samples | 5–6 | I |
| B04-R010 | Mixing | Projected light colours are mixed | Use an appropriate additive-light model if sufficient data exist, rather than a pigment model | 5–6 | H |
| B04-R011 | Transparency | An apparent transparent overlay is desired using opaque colours | Consider an intermediate-looking colour and overlap geometry; compare visual alternatives | 4–5, 13 | H |
| B04-R012 | Transparency | A perceived mixture is adjusted toward one parent colour | Reassess balance against both parents, rather than assuming a numerical midpoint | 6–7 | M |
| B04-R013 | Boundaries | A continuous/connected visual reading is desired | Explore intermediate colours and softer perceived boundaries where function permits | 7–8 | H |
| B04-R014 | Boundaries | A visually separated or layered appearance is desired | Compare stronger boundaries and alternative colour placement | 7–8, 12 | H |
| B04-R015 | Patterns | Fine repeated patterns are present | Evaluate overall perceived colour at intended viewing distances, not isolated motifs alone | 8 | H |
| B04-R016 | Patterns | One recurring colour in a pattern is changed | Re-evaluate the entire pattern appearance before acceptance | 8, 11 | H |
| B04-R017 | Patterns | Pattern scale or viewing distance changes | Repeat review for optical blending or visual differentiation | 8 | H |
| B04-R018 | Spatial effects | A decorative depth or layering illusion is proposed | Compare arrangements of overlapping forms and intermediate colour boundaries; label effect perceptual | 6–8, 12–13 | I |
| B04-R019 | Conflict resolution | Contextual blending or softer boundaries conflicts with required visibility of a step, door, control or other critical feature | Prioritize physical/functional visibility review (B02) and revise or reject decorative option | 7–8; B02 accessibility | I |
| B04-R020 | Validation | A candidate passes harmony and context rules but lacks real material/context review | Label provisional; request actual adjacent samples under relevant lighting and viewing conditions (B01/B02) | 2–10; B01 lighting/material | I |

## Proposed reasoning sequence
1. B01/B02 infer room goals and functional constraints. B03 retrieves palette candidates. Assign tentative surface roles.
2. Build an adjacency graph: nodes = surfaces or objects, edges = visually adjacent/foreground-background relationships from relevant viewpoints. Add relevant pattern and material facts.
3. Run B04 qualitative review rules. Mark issues as `review-needed`, `observed-acceptable`, `observed-problem` or `unknown`. Do not infer precise apparent HEX values or guaranteed shifts.
4. For conflicts, protect critical boundaries and essential requirements first. Compare candidate surface allocations, substitute an accent or adjust a background if needed. Preserve B03 source palette ID and label any altered palette as adapted.
5. Ask follow-up questions for missing neighbours or viewing conditions. Show the same colour in different simulated backgrounds for comparison, and keep actual material sampling as final verification.

### Schematic CLIPS example
```clips
(deftemplate surface
  (slot id)
  (slot nominal-colour)
  (slot background-colour (default unknown)))
(deftemplate context-review
  (slot surface-a)
  (slot surface-b)
  (slot reason)
  (slot status (default review-needed)))
(defrule B04-R001
  (surface (id ?a) (nominal-colour ?c&~unknown) (background-colour ?bg1&~unknown))
  (surface (id ?b&~?a) (nominal-colour ?c) (background-colour ?bg2&~unknown&~?bg1))
  (test (< (str-compare (str-cat ?a) (str-cat ?b)) 0))
  =>
  (assert (context-review (surface-a ?a) (surface-b ?b)
                          (reason identical-colour-different-surrounds))))
```
This is illustrative, untested CLIPS code; it flags a review rather than calculating human colour appearance.

## Validation scenarios
1. Identical beige walls next to dark timber and pale cabinetry: nominal colour remains identical, but contextual sample review is requested.
2. Two distinct paint samples seem alike against different backgrounds: compare on a common background; keep separate IDs.
3. Red-and-gray textile with black recurring bands versus white bands: compare overall visual impression at intended viewing distances.
4. Designer proposes a translucent-looking mural using opaque paints: test intermediate hues and overlapping geometry; do not label the material itself transparent.
5. Decorative continuity makes a stair edge hard to distinguish: accessibility review takes priority over perceived continuity.
6. User asks to mix two physical paints using averaged HEX values: explain the medium difference and require paint-specific testing.
7. Adjacent floor colour is unknown: ask a targeted question; keep palette provisional.

## Cumulative status and limits
B01: 68, B02: 34, B03: 16, B04: 20 = 138 candidate production-rule records before deduplication. B03 separately supplies 348 palette facts (1,032 scanned swatch occurrences). The B04 rules add perceptual-context validation, not new catalogued palettes. No professional validation or calibrated colour appearance modelling has been performed. Several B04 checks overlap earlier contrast/material rules; merge them with provenance preserved. A complete copy of Albers would be needed for extraction beyond the supplied excerpt.
