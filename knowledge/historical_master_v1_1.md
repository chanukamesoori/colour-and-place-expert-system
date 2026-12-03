# Interior Colour Selection Expert System — consolidated knowledge base v1.1

Candidate knowledge, not executable CLIPS or professional validation. 346 source records, 240 rule families, 82 proposed input fields. B12 adds 28 records. Prior source conditions and IDs are preserved; grouping is provisional.

## Rule family index

### Accessibility (14)

#### MR-014 — Assess actual visual needs and illumination without age assumptions

- **B01-R034** — IF Older users need visual comfort; THEN Assess adequate illumination, glare and contrast. Reference: B01, 71, 132.
- **B02-R014** — IF User is an older adult; THEN Ask about actual functional abilities rather than inferring needs solely from age. Reference: B02, 214, 216–219.
- **B02-R021** — IF Occupant reports visual impairment or difficulty; THEN Ask about functional problems and review actual lighting and surfaces; refer complex cases to qualified specialists. Reference: B02, 336–339.
- **B06-R004** — IF Older occupants or reduced visual discrimination reported; THEN Assess task lighting, contrast and glare together. Reference: B06, 19–21.

#### MR-015 — Review adaptation at abrupt changes in brightness

- **B02-R027** — IF User struggles with abrupt light-level changes; THEN Assess more even distribution and task-specific lighting. Reference: B02, 339, 342.
- **B06-R003** — IF Brightness changes sharply between adjoining zones; THEN Review adaptation and safe transitions. Reference: B06, 12, 19–21.
- **B09-R014** — IF Observer moves between differently lit zones; THEN Allow adaptation before judging samples. Reference: B09, 134–135, 146–165.

#### MR-016 — Preserve required boundary visibility before aesthetic blending

- **B01-R016** — IF Insufficient spatial legibility; THEN Introduce controlled hue, saturation or brightness contrast. Reference: B01, 72, 75.
- **B04-R019** — IF Contextual blending or softer boundaries conflicts with required visibility of a step, door, control or other critical feature; THEN Prioritize physical/functional visibility review (B02) and revise or reject decorative option. Reference: B04, 7–8; B02 accessibility.
- **B05-R006** — IF Monotone palette obscures essential boundaries; THEN Add suitable contrast in colour or texture; check visibility. Reference: B05, 13.
- **B06-R013** — IF Navigation visibility is poor; THEN Increase usable visibility before preserving a dim aesthetic. Reference: B06, 33.

#### MR-055 — Differentiate zones using consistent visual cues

- **B01-R039** — IF Multiple functional zones are hard to distinguish; THEN Differentiate zones using consistent visual cues. Reference: B01, 75, 93.

#### MR-056 — Preserve visibility and do not dilute safety-colour meaning; verify applicable current standards

- **B01-R040** — IF Safety signs present; THEN Preserve visibility and do not dilute safety-colour meaning; verify applicable current standards. Reference: B01, 111, 113.

#### MR-068 — Avoid large distracting stair patterns and distinguish step boundaries

- **B01-R056** — IF Older occupants use stairs; THEN Avoid large distracting stair patterns and distinguish step boundaries. Reference: B01, 132.

#### MR-069 — Prefer matt glare-free appearance; independently assess slip resistance

- **B01-R057** — IF Older occupants and polished flooring; THEN Prefer matt glare-free appearance; independently assess slip resistance. Reference: B01, 132.
- **B12-R015** — IF Walking surface is polished or may be wet; THEN Verify product-specific slip resistance in intended conditions; consider honed or textured alternatives without assuming safety.. Reference: B12, Ch 1, PDF p. 28; Ch 13, PDF pp. 365–368.

#### MR-070 — Increase meaningful figure-ground distinction and differentiate functional areas

- **B01-R058** — IF Older occupants need to recognize objects and routes; THEN Increase meaningful figure-ground distinction and differentiate functional areas. Reference: B01, 132–133.

#### MR-092 — Consider visually distinguishable fixture and background colours

- **B02-R022** — IF Fixture blends with background and boundary recognition is important; THEN Consider visually distinguishable fixture and background colours. Reference: B02, 337–338.

#### MR-093 — Introduce appropriate contrast and check on-site visibility

- **B02-R023** — IF Wall-floor boundary is difficult to recognize; THEN Introduce appropriate contrast and check on-site visibility. Reference: B02, 341–342.

#### MR-094 — Flag transition for visibility and safety review

- **B02-R024** — IF Step or change of floor level is difficult to see; THEN Flag transition for visibility and safety review. Reference: B02, 338.

#### MR-095 — Review surface reflectance and lighting distribution before indiscriminately reducing daylight

- **B02-R026** — IF Light-sensitive user experiences excessive reflected brightness; THEN Review surface reflectance and lighting distribution before indiscriminately reducing daylight. Reference: B02, 341–343.

#### MR-096 — Consider contrasting switch plates

- **B02-R028** — IF Light switches blend into walls and are hard to locate; THEN Consider contrasting switch plates. Reference: B02, 342.

#### MR-097 — Consider contrast and low-reflection finish; flag professional safety review

- **B02-R029** — IF Bathroom fixture or bench is hard to distinguish from adjacent surfaces; THEN Consider contrast and low-reflection finish; flag professional safety review. Reference: B02, 342.

### Colour science (16)

#### MR-029 — Record measurement conditions for meaningful comparison

- **B09-R002** — IF Colorimetric measurements are supplied; THEN Record illuminant, observer and measurement geometry. Reference: B09, 138–139.
- **B10-R001** — IF physical colour data are acquired; THEN record illuminant, observer and measurement geometry. Reference: B10, 1.5–1.6, 2.4–2.6.
- **B10-R002** — IF physical measurements differ in geometry; THEN flag comparison as conditional. Reference: B10, 1.6.
- **B10-R005** — IF a colour difference metric is used across differing viewing conditions; THEN mark result conditional and request matched-condition samples. Reference: B10, 2.14.

#### MR-030 — Use common-reference colour distance with appropriate metric

- **B09-R017** — IF Colours compared numerically in one viewing condition; THEN Use common-reference CIELAB and an appropriate difference metric. Reference: B09, 78–82.
- **B09-R023** — IF Only basic common-reference colour ranking is required; THEN Use CIELAB baseline. Reference: B09, 193–194, 276.
- **B10-R003** — IF colour difference is needed for similar finishes under common reference conditions; THEN prefer CIEDE2000 for small colour differences. Reference: B10, 2.17–2.19.
- **B10-R004** — IF colour comparison concerns saturated or near-neutral colours; THEN avoid interpreting equal Euclidean Lab distances as equal perceived differences. Reference: B10, 2.13.

#### MR-031 — Do not infer exact material spectra or finish from digital colours

- **B09-R001** — IF Colour is supplied only as HEX; THEN Treat as digital preview; do not infer physical spectrum or exact paint. Reference: B09, 53–82, 139.
- **B09-R019** — IF Cross-illuminant prediction requested with only scanned RGB; THEN Block physical prediction; request spectral data or scene-specific measurements. Reference: B09, 139, 304–306.
- **B09-R027** — IF Digital preview is presented as exact physical finish; THEN Disclose device gamut, calibration and viewing-condition limitations. Reference: B09, 316–324.
- **B10-R013** — IF only a single colour coordinate is available; THEN prohibit claims of physically accurate gloss or directional rendering. Reference: B10, 14.1, 15.2.
- **B10-R016** — IF physical colour is inferred from an uncalibrated photograph; THEN mark approximate, never measured. Reference: B10, 4.5–4.10, 5.3.
- **B12-R007** — IF Only digital colour is available and actual paint LRV is needed; THEN Request manufacturer LRV or measurement; do not equate HEX with physical reflectance.. Reference: B12, Ch 11, PDF pp. 297–298, Fig. 11.2; B09/B10 for digital limitation.

#### MR-113 — Do not treat additive RGB arithmetic as a paint mixing formula; request actual pigment/finish samples

- **B04-R009** — IF User requests a physical pigment mixture from digital colour values; THEN Do not treat additive RGB arithmetic as a paint mixing formula; request actual pigment/finish samples. Reference: B04, 5–6.

#### MR-114 — Use an appropriate additive-light model if sufficient data exist, rather than a pigment model

- **B04-R010** — IF Projected light colours are mixed; THEN Use an appropriate additive-light model if sufficient data exist, rather than a pigment model. Reference: B04, 5–6.

#### MR-195 — Do not interpret it as harmony or accessibility compliance

- **B09-R018** — IF Delta E is used as similarity measure; THEN Do not interpret it as harmony or accessibility compliance. Reference: B09, 80–82; implementation distinction.

#### MR-196 — Allow observer variability; request occupant validation

- **B09-R021** — IF Different observers report differing matches; THEN Allow observer variability; request occupant validation. Reference: B09, 3–6, 305.

#### MR-197 — Require visibility review, not standard photopic appearance modelling

- **B09-R022** — IF Colour differentiation is critical and illumination is very dim; THEN Require visibility review, not standard photopic appearance modelling. Reference: B09, 8–10, 275.

#### MR-198 — Consider CAT02 with explicit reference white assumptions

- **B09-R024** — IF CIELAB inadequate and corresponding-colour transform needed; THEN Consider CAT02 with explicit reference white assumptions. Reference: B09, 181–182, 276.

#### MR-199 — Consider CIECAM02 for its defined viewing conditions

- **B09-R025** — IF Full appearance modelling is justified and required inputs available; THEN Consider CIECAM02 for its defined viewing conditions. Reference: B09, 266–275.

#### MR-200 — Do not report precise CIECAM02 predictions; use qualitative checks

- **B09-R026** — IF CIECAM02 inputs unavailable or rod contribution significant; THEN Do not report precise CIECAM02 predictions; use qualitative checks. Reference: B09, 275–276.

#### MR-201 — Submit it as a derived fact to the rule engine, not a final design decision

- **B09-R028** — IF Numerical appearance result is available; THEN Submit it as a derived fact to the rule engine, not a final design decision. Reference: B09, 278–298; project architecture.

#### MR-202 — request application-specific acceptability threshold or expert assessment

- **B10-R006** — IF colour tolerance is needed; THEN request application-specific acceptability threshold or expert assessment. Reference: B10, 2.16, 2.27–2.35.

#### MR-205 — specify encoding and reference space

- **B10-R014** — IF digital preview uses RGB; THEN specify encoding and reference space. Reference: B10, 8.2–8.5, 16.2.

#### MR-206 — flag or map preview colours without altering physical colour specification

- **B10-R015** — IF palette is outside target display gamut; THEN flag or map preview colours without altering physical colour specification. Reference: B10, 9.1, 10.3, 16.3–16.4.

#### MR-207 — keep subjective preference separate from numerical colour accuracy

- **B10-R018** — IF two palettes are ranked by client preference; THEN keep subjective preference separate from numerical colour accuracy. Reference: B10, 13.2, 13.4.

### Composition (35)

#### MR-004 — Assign supporting and accent roles after dominant choice

- **B01-R012** — IF Dominant colour chosen; THEN Choose harmonious contrasting secondary colour. Reference: B01, 72.
- **B05-R017** — IF Dominant colour selected; THEN Select supporting colours and accents to reinforce the intended mood. Reference: B05, 62.

#### MR-005 — Restrict strong chroma to controlled accent areas when appropriate

- **B01-R013** — IF Highly saturated accent proposed; THEN Keep its area small. Reference: B01, 72.
- **B05-R023** — IF Energetic red requested; THEN Consider vivid red for selected accents rather than assuming suitability for all surfaces. Reference: B05, 20–22.
- **B07-R021** — IF Saturated colour is essential to brief; THEN consider restricted accent area or alternative allocation. Reference: B07, Adaptation of pp. 240,247–248; not a mandatory area ratio.

#### MR-006 — Allocate and revise visible surface proportions

- **B01-R015** — IF Same hues in different surface proportions; THEN Reassess atmosphere rather than treating palettes as equivalent. Reference: B01, 72.
- **B03-R009** — IF Palette is selected for an actual room; THEN Determine visible colour areas independently of equal-area book swatches. Reference: B03, 23–24.
- **B03-R010** — IF A palette is visually unbalanced at proposed areas; THEN Adjust relative colour quantities and compare alternatives. Reference: B03, 23–24.
- **B03-R013** — IF A catalogue entry is used for interior design; THEN Assign surface roles using B01/B02 rules rather than source swatch order. Reference: B03, 23–24.

#### MR-007 — Emphasize selected feature through accent contrast

- **B01-R014** — IF Important feature needs attention; THEN Use distinct accent contrast. Reference: B01, 72, 75.
- **B05-R021** — IF One element needs emphasis; THEN Consider reserving accent colour for the element; avoid excessive repetition. Reference: B05, 9.
- **B05-R010** — IF Drama desired at a focal point; THEN Consider larger relative lightness contrast locally. Reference: B05, 11.

#### MR-008 — Evaluate warm/cool nuances and undertones

- **B03-R006** — IF Warm or cool appearance is requested; THEN Assess the specific hue nuance rather than assuming a fixed temperature for the entire hue family. Reference: B03, 22.
- **B05-R008** — IF Warm/cool character ambiguous; THEN Inspect undertones rather than relying solely on hue family. Reference: B05, 12.

#### MR-040 — Reduce pattern complexity or saturation

- **B01-R007** — IF Large intense colours plus chaotic patterns; THEN Reduce pattern complexity or saturation. Reference: B01, 22–23, 71.

#### MR-041 — Introduce controlled variation or texture

- **B01-R008** — IF Monotone achromatic scheme with low visual variety; THEN Introduce controlled variation or texture. Reference: B01, 23, 71–72.

#### MR-042 — Use more restrained colour treatment

- **B01-R009** — IF Large surface or varied architectural form; THEN Use more restrained colour treatment. Reference: B01, 72.

#### MR-043 — Consider stronger contrasts subject to visual comfort

- **B01-R010** — IF Short-duration space and desire for strong stimulation; THEN Consider stronger contrasts subject to visual comfort. Reference: B01, 73.

#### MR-044 — Choose a dominant colour that establishes atmosphere without excessive stimulation

- **B01-R011** — IF Selecting predominant surface colour; THEN Choose a dominant colour that establishes atmosphere without excessive stimulation. Reference: B01, 72.

#### MR-082 — Consider richer colour and texture combinations, subject to visual comfort and user feedback

- **B02-R004** — IF Intended ambience is deliberately expressive; THEN Consider richer colour and texture combinations, subject to visual comfort and user feedback. Reference: B02, 100–101.

#### MR-083 — Ask what meaning the designer and occupants want to convey

- **B02-R005** — IF A design is intended to communicate a concept; THEN Ask what meaning the designer and occupants want to convey. Reference: B02, 99–101.

#### MR-101 — Consider palettes with related tone characteristics, without requiring identical hue

- **B03-R001** — IF Similar tonal composition desired; THEN Consider palettes with related tone characteristics, without requiring identical hue. Reference: B03, 20–21.

#### MR-102 — Consider combinations with distinct tonal characteristics

- **B03-R002** — IF Contrasting tonal composition desired; THEN Consider combinations with distinct tonal characteristics. Reference: B03, 20–21.

#### MR-103 — Select candidates matching the relevant tonal tendency

- **B03-R003** — IF A bright, dark, pale or deep tonal objective is specified; THEN Select candidates matching the relevant tonal tendency. Reference: B03, 20–21.

#### MR-104 — Permit variation in lightness and intensity

- **B03-R004** — IF Mixed tonal composition desired; THEN Permit variation in lightness and intensity. Reference: B03, 20–21.

#### MR-105 — Allow designer-reviewed alternatives rather than rejecting all unconventional combinations

- **B03-R005** — IF Conventional harmony categories do not meet the design objective; THEN Allow designer-reviewed alternatives rather than rejecting all unconventional combinations. Reference: B03, 18–21.

#### MR-121 — Consider a restricted neutral value range; maintain task contrast

- **B05-R001** — IF Quiet restrained atmosphere desired; THEN Consider a restricted neutral value range; maintain task contrast. Reference: B05, 11, 13.

#### MR-122 — Consider monochromatic hues with value/intensity variation

- **B05-R002** — IF Subtle variation within one family desired; THEN Consider monochromatic hues with value/intensity variation. Reference: B05, 13.

#### MR-123 — Consider analogous families

- **B05-R003** — IF Related colour variation desired; THEN Consider analogous families. Reference: B05, 13.

#### MR-124 — Consider complementary pairs with sufficient contrast

- **B05-R004** — IF Strong focal impact desired; THEN Consider complementary pairs with sufficient contrast. Reference: B05, 13.

#### MR-125 — Consider softened or deeper complementary nuances

- **B05-R005** — IF Complementary harmony desired but calm atmosphere required; THEN Consider softened or deeper complementary nuances. Reference: B05, 13.

#### MR-126 — Treat emotional associations as separate candidates

- **B05-R007** — IF Two shades of one hue differ in value or saturation; THEN Treat emotional associations as separate candidates. Reference: B05, 11–12.

#### MR-127 — Consider a smaller range of relative lightness

- **B05-R009** — IF Calm restrained look desired; THEN Consider a smaller range of relative lightness. Reference: B05, 11.

#### MR-132 — Consider deeper wine/burgundy nuances

- **B05-R024** — IF Refined red requested; THEN Consider deeper wine/burgundy nuances. Reference: B05, 22.

#### MR-133 — Consider muted pink or mauve; confirm occupant preference

- **B05-R025** — IF Soft romantic pink desired; THEN Consider muted pink or mauve; confirm occupant preference. Reference: B05, 24–25.

#### MR-134 — Consider peach, apricot, coral or softer orange nuances

- **B05-R026** — IF Friendly warmth desired; THEN Consider peach, apricot, coral or softer orange nuances. Reference: B05, 28–30.

#### MR-135 — Consider pale warm yellow; more vivid yellow for localized impact

- **B05-R027** — IF Cheerful atmosphere desired; THEN Consider pale warm yellow; more vivid yellow for localized impact. Reference: B05, 32–34.

#### MR-136 — Consider tan, clay, brown or terracotta; assess actual materials

- **B05-R028** — IF Grounded earthy identity desired; THEN Consider tan, clay, brown or terracotta; assess actual materials. Reference: B05, 36–38.

#### MR-137 — Consider subdued blue; distinguish navy from bright/electric blue

- **B05-R029** — IF Trust or quiet associated with blue; THEN Consider subdued blue; distinguish navy from bright/electric blue. Reference: B05, 40–42.

#### MR-138 — Consider mint, foliage green or blue-green; verify nuance

- **B05-R030** — IF Fresh natural atmosphere desired; THEN Consider mint, foliage green or blue-green; verify nuance. Reference: B05, 44–46.

#### MR-139 — Consider blue-leaning or deep purple as context-dependent options

- **B05-R031** — IF Contemplative or regal character desired; THEN Consider blue-leaning or deep purple as context-dependent options. Reference: B05, 48–49.

#### MR-140 — Consider beige, grey, taupe; distinguish warm and cool undertones

- **B05-R032** — IF Timeless neutral atmosphere desired; THEN Consider beige, grey, taupe; distinguish warm and cool undertones. Reference: B05, 51–52.

#### MR-141 — Consider warming contrast or tinted whites where suitable

- **B05-R033** — IF White interior feels stark and unwelcoming; THEN Consider warming contrast or tinted whites where suitable. Reference: B05, 55–56.

#### MR-142 — Consider relief through other colours and review light/contrast

- **B05-R034** — IF Black-heavy interior feels oppressive; THEN Consider relief through other colours and review light/contrast. Reference: B05, 59–61.

### Context (23)

#### MR-019 — Evaluate adjacent colours and backgrounds

- **B04-R001** — IF Same nominal colour appears in different surrounds; THEN Assess each context independently; retain identical nominal colour identifiers. Reference: B04, 9–10.
- **B04-R002** — IF Adjacent background changes; THEN Re-evaluate foreground appearance and palette suitability. Reference: B04, 2, 9–10.
- **B04-R004** — IF Foreground/background hues or lightness differ substantially; THEN Flag possible contextual contrast and request paired sample comparison. Reference: B04, 2, 9–10.
- **B04-R005** — IF A surface candidate is evaluated only as an isolated swatch; THEN Request a view alongside its actual neighbouring finishes. Reference: B04, 9–10.
- **B05-R011** — IF Small swatch surrounded by a large colour mass; THEN Evaluate with actual surrounding colours. Reference: B05, 12.
- **B07-R031** — IF Colour appearance varies strongly across visual field; THEN assess adjacent colours and adaptation before matching. Reference: B07, pp. 225–226,244–248.
- **B09-R005** — IF Adjacent background changes; THEN Re-evaluate perceived colour and contrast. Reference: B09, 113–114.
- **B09-R006** — IF Same colour is used on dark and light backgrounds; THEN Flag potential simultaneous lightness contrast. Reference: B09, 113.

#### MR-020 — Assess fine patterns at representative viewing distance

- **B04-R015** — IF Fine repeated patterns are present; THEN Evaluate overall perceived colour at intended viewing distances, not isolated motifs alone. Reference: B04, 8.
- **B04-R017** — IF Pattern scale or viewing distance changes; THEN Repeat review for optical blending or visual differentiation. Reference: B04, 8.
- **B09-R008** — IF Fine repeated textile pattern is evaluated; THEN Assess at intended viewing distance for spreading. Reference: B09, 115.

#### MR-028 — Test potential metamerism under relevant illuminants

- **B06-R026** — IF Colour match changes between scenes; THEN Flag possible metamerism and seek robust material pairing. Reference: B06, 61.
- **B09-R020** — IF Two materials match in one light but mismatch in another; THEN Flag potential illuminant metamerism and test both materials. Reference: B09, 304–305.

#### MR-109 — Do not merge nominal identities; compare against a common surround

- **B04-R003** — IF Two different samples appear similar; THEN Do not merge nominal identities; compare against a common surround. Reference: B04, 2.

#### MR-110 — Ask for adjacent wall, ceiling, floor or furniture colours as applicable

- **B04-R006** — IF Surrounding colour data is unknown; THEN Ask for adjacent wall, ceiling, floor or furniture colours as applicable. Reference: B04, 9–10.

#### MR-111 — Flag possible transient after-image; review viewing sequence if relevant

- **B04-R007** — IF A strongly coloured field is viewed for a sustained period before a neutral field; THEN Flag possible transient after-image; review viewing sequence if relevant. Reference: B04, 3.

#### MR-112 — Distinguish after-image review from simultaneous adjacency review; avoid changing nominal colour automatically

- **B04-R008** — IF Observer reports an apparent colour change after shifting gaze; THEN Distinguish after-image review from simultaneous adjacency review; avoid changing nominal colour automatically. Reference: B04, 3.

#### MR-115 — Consider an intermediate-looking colour and overlap geometry; compare visual alternatives

- **B04-R011** — IF An apparent transparent overlay is desired using opaque colours; THEN Consider an intermediate-looking colour and overlap geometry; compare visual alternatives. Reference: B04, 4–5, 13.

#### MR-116 — Reassess balance against both parents, rather than assuming a numerical midpoint

- **B04-R012** — IF A perceived mixture is adjusted toward one parent colour; THEN Reassess balance against both parents, rather than assuming a numerical midpoint. Reference: B04, 6–7.

#### MR-117 — Explore intermediate colours and softer perceived boundaries where function permits

- **B04-R013** — IF A continuous/connected visual reading is desired; THEN Explore intermediate colours and softer perceived boundaries where function permits. Reference: B04, 7–8.

#### MR-118 — Compare stronger boundaries and alternative colour placement

- **B04-R014** — IF A visually separated or layered appearance is desired; THEN Compare stronger boundaries and alternative colour placement. Reference: B04, 7–8, 12.

#### MR-119 — Re-evaluate the entire pattern appearance before acceptance

- **B04-R016** — IF One recurring colour in a pattern is changed; THEN Re-evaluate the entire pattern appearance before acceptance. Reference: B04, 8, 11.

#### MR-120 — Compare arrangements of overlapping forms and intermediate colour boundaries; label effect perceptual

- **B04-R018** — IF A decorative depth or layering illusion is proposed; THEN Compare arrangements of overlapping forms and intermediate colour boundaries; label effect perceptual. Reference: B04, 6–8, 12–13.

#### MR-172 — flag possible spectral colour bias and inspect samples in situ

- **B07-R005** — IF Vegetation or coloured exterior surface reflects into room; THEN flag possible spectral colour bias and inspect samples in situ. Reference: B07, Natural surfaces alter reflected spectrum; pp. 235–236.

#### MR-180 — flag possible colour cast; consider less saturated dominant finish

- **B07-R019** — IF Large reflecting surface has strong chroma; THEN flag possible colour cast; consider less saturated dominant finish. Reference: B07, pp. 235–240,247–248.

#### MR-187 — Distinguish chroma from colorfulness and illumination

- **B09-R004** — IF User requests more vivid appearance; THEN Distinguish chroma from colorfulness and illumination. Reference: B09, 87–88, 120–122.

#### MR-188 — Flag possible crispening of their difference

- **B09-R007** — IF Two similar finishes are viewed against a similar background; THEN Flag possible crispening of their difference. Reference: B09, 114–115.

#### MR-189 — Flag possible hue shift; avoid assuming invariant hue

- **B09-R009** — IF Lighting luminance differs across scenes; THEN Flag possible hue shift; avoid assuming invariant hue. Reference: B09, 116–117.

#### MR-190 — Recheck hue; purity changes may shift perceived hue

- **B09-R010** — IF Colour is lightened or diluted; THEN Recheck hue; purity changes may shift perceived hue. Reference: B09, 117–119.

#### MR-191 — Do not assume equal perceived brightness

- **B09-R011** — IF Equally luminous colours differ in chroma; THEN Do not assume equal perceived brightness. Reference: B09, 119–120.

#### MR-192 — Check colorfulness in both scenes (Hunt effect)

- **B09-R012** — IF Bright daylight and dim scene both matter; THEN Check colorfulness in both scenes (Hunt effect). Reference: B09, 120–122.

#### MR-193 — Check perceived light-dark contrast (Stevens effect)

- **B09-R013** — IF Lighting level changes significantly; THEN Check perceived light-dark contrast (Stevens effect). Reference: B09, 122–123.

#### MR-194 — Ask for data before making quantitative appearance estimates

- **B09-R016** — IF Background or surround unknown; THEN Ask for data before making quantitative appearance estimates. Reference: B09, 134–139.

### Daylight (19)

#### MR-024 — Assess distribution, window geometry and deep-room daylight

- **B02-R016** — IF Single-sided daylight is poorly distributed and redesign is possible; THEN Consider bilateral or multi-sided daylight strategies. Reference: B02, 312.
- **B06-R030** — IF Daylight depth inadequate with single-sided window; THEN Assess window-head height, depth, reflectance and supplemental lighting. Reference: B06, 74–75.
- **B06-R031** — IF Daylight distribution uneven; THEN Evaluate higher/bilateral openings, light shelves or supplementary light. Reference: B06, 74–78.
- **B07-R008** — IF Single-sided room depth exceeds 2 × window-head height; THEN flag potential deep-zone daylight deficit. Reference: B07, Preliminary heuristic, not compliance; pp. 105–106,188.
- **B07-R009** — IF Deep-plan zone has limited sky access; THEN assess internally reflected light and supplementary illumination. Reference: B07, IRC important away from windows; pp. 143–146,235.
- **B07-R010** — IF Daylight varies sharply between near and far zones; THEN assess window arrangement and reflectance pathways. Reference: B07, Uniformity improved through distributed openings and reflective finishes; p. 188.

#### MR-025 — Review tinted glazing under actual transmitted light

- **B06-R033** — IF Tinted glazing present; THEN Assess daylight appearance through actual glazing. Reference: B06, 83.
- **B07-R025** — IF Glazing is tinted or coated; THEN test colour under actual transmitted daylight; request product data. Reference: B07, Table 6.2, p. 241.

#### MR-026 — Review dark or low-reflectance surfaces and lighting

- **B06-R014** — IF Large dark low-reflectance surfaces and dim appearance; THEN Consider lighter finishes or revised lighting distribution. Reference: B06, 43–45.
- **B07-R016** — IF Existing dark side walls in cellular sidelit office; THEN consider higher-reflectance matte finishes, with glare check. Reference: B07, Refurbishment reflection pathways; section 5.1.4.
- **B11-R008** — IF dark roof and shaded interior appear dim; THEN investigate lighter wall finish and supplemental lighting. Reference: B11, 9–15.
- **B09-R003** — IF White wall appears dim; THEN Assess illumination before changing nominal colour lightness. Reference: B09, 86–87.
- **B12-R008** — IF Light distribution is inadequate and walls are dark; THEN Consider a lighter higher-reflectance wall finish; verify actual LRV.. Reference: B12, Ch 14, PDF p. 416.

#### MR-027 — Assess ceiling reflection and obstructions

- **B06-R015** — IF Indirect lighting is planned; THEN Check ceiling and wall reflectance before palette approval. Reference: B06, 43–45, 236.
- **B07-R017** — IF Wide or open-plan room depends on ceiling reflection; THEN assess ceiling reflectance and overhead obstructions. Reference: B07, section 5.1.4.

#### MR-089 — Record daylight variation by time, season and context

- **B02-R015** — IF Daylight conditions are being assessed; THEN Record daylight variation by time, season and context. Reference: B02, 313.

#### MR-090 — Assess task size, illumination and contrast together

- **B02-R019** — IF Visual task requires fine detail; THEN Assess task size, illumination and contrast together. Reference: B02, 312–313.

#### MR-091 — Preserve access and view where compatible with comfort and task performance

- **B02-R020** — IF Daylight access is desired; THEN Preserve access and view where compatible with comfort and task performance. Reference: B02, 314.

#### MR-168 — distinguish direct sun from diffuse sky

- **B07-R001** — IF Daylight assessed; THEN distinguish direct sun from diffuse sky. Reference: B07, Different brightness and shadow characteristics; pp. 77–87,100.

#### MR-169 — ask for site and occupancy period before predicting solar exposure

- **B07-R002** — IF Orientation known but time or latitude unknown; THEN ask for site and occupancy period before predicting solar exposure. Reference: B07, Sun path depends on location and time; pp. 78–80,100.

#### MR-170 — assess local obstruction by affected room/window

- **B07-R003** — IF Nearby buildings or trees obscure sky; THEN assess local obstruction by affected room/window. Reference: B07, Microclimate varies over site; pp. 90–93.

#### MR-171 — assess reflected daylight contribution and potential glare

- **B07-R004** — IF Bright exterior wall is visible; THEN assess reflected daylight contribution and potential glare. Reference: B07, Obstruction can also reflect useful light; pp. 93,204.

#### MR-173 — do not apply European seasonal north/south assumptions; use local sun-path evidence

- **B07-R007** — IF Tropical site; THEN do not apply European seasonal north/south assumptions; use local sun-path evidence. Reference: B07, Regional solar geometry matters; pp. 23–24,78–80; local adaptation.

#### MR-174 — flag uneven distribution for review

- **B07-R011** — IF Sidelit brightest-half / darkest-half average DF ratio >=3; THEN flag uneven distribution for review. Reference: B07, Historical good-target ratio below 3; p. 188; do not reject on this alone.

#### MR-175 — require matched indoor/outdoor horizontal illuminance under diffuse sky

- **B07-R012** — IF Daylight factor is requested; THEN require matched indoor/outdoor horizontal illuminance under diffuse sky. Reference: B07, DF = 100 Ei/Eo; p. 148.

#### MR-176 — do not label simple illuminance ratio a standard diffuse DF

- **B07-R013** — IF Outdoor light is direct sun or electric lighting is on; THEN do not label simple illuminance ratio a standard diffuse DF. Reference: B07, Measurement context; pp. 143,148; implementation safeguard.

#### MR-177 — assess width/height, wall reflectance and obstructions

- **B07-R014** — IF Courtyard/lightwell supplies daylight; THEN assess width/height, wall reflectance and obstructions. Reference: B07, Geometry and reflected paths govern performance; pp. 118–125,128.

#### MR-178 — investigate ground-reflected daylight and clerestory opportunities

- **B07-R015** — IF Cloister shades adjoining openings; THEN investigate ground-reflected daylight and clerestory opportunities. Reference: B07, pp. 123–125.

#### MR-179 — consider rearrangement before changing palette

- **B07-R018** — IF Internal furniture intercepts useful daylight; THEN consider rearrangement before changing palette. Reference: B07, pp. 128, section 5.1.4.

#### MR-181 — consider light matte reveals and contrast grading; assess secondary glare

- **B07-R024** — IF Highly contrasting window edges cause discomfort; THEN consider light matte reveals and contrast grading; assess secondary glare. Reference: B07, p. 423.

### Decision (8)

#### MR-021 — Reject or revise essential-constraint violations and explain

- **B02-R011** — IF Candidate fails an essential requirement; THEN Eliminate or revise the candidate; retain the reason. Reference: B02, 215, 220–221.
- **B03-R016** — IF A catalogue candidate conflicts with an essential functional or accessibility constraint; THEN Revise colour allocation or reject the candidate; explain the conflict. Reference: B03, 18–24; B02 prioritization.
- **B12-R013** — IF Candidate finish is known to fail applicable mandatory safety requirement; THEN Exclude candidate from feasible recommendations; explain the unmet requirement.. Reference: B12, Ch 1, PDF pp. 19–26; proposed hard gate.

#### MR-022 — Generate feasible alternatives before selection

- **B02-R010** — IF Design problem has multiple feasible solutions; THEN Generate several alternatives before narrowing the set. Reference: B02, 215.
- **B08-R007** — IF Several independent design choices are adjustable; THEN Generate alternatives using a morphological matrix of parameter variants, then filter incompatible combinations. Reference: B08, 11, The Morphological Box.

#### MR-078 — Use seven-point semantic differential to record existing and desired impressions

- **B01-R066** — IF Existing room assessment or target atmosphere requested; THEN Use seven-point semantic differential to record existing and desired impressions. Reference: B01, 77–81.

#### MR-079 — Prepare surface/material schedule and seek user acceptance before finalization

- **B01-R068** — IF Concept palette selected; THEN Prepare surface/material schedule and seek user acceptance before finalization. Reference: B01, 78–81.

#### MR-087 — Elicit essential, valuable and optional requirements

- **B02-R012** — IF User priorities are unclear; THEN Elicit essential, valuable and optional requirements. Reference: B02, 220–221.

#### MR-088 — Compare their relative importance and explain the chosen trade-off

- **B02-R013** — IF Requirements conflict; THEN Compare their relative importance and explain the chosen trade-off. Reference: B02, 220–221.

#### MR-237 — Compare life-cycle costs of feasible finish options, including installation, maintenance and replacement.

- **B12-R024** — IF Budget is constrained or maintenance is costly; THEN Compare life-cycle costs of feasible finish options, including installation, maintenance and replacement.. Reference: B12, Ch 1, PDF pp. 30–31.

#### MR-239 — Consider reduction and reuse before replacement; coordinate new colours with retained finishes.

- **B12-R026** — IF Renovation has a sustainability goal and existing materials are serviceable; THEN Consider reduction and reuse before replacement; coordinate new colours with retained finishes.. Reference: B12, Ch 2, PDF pp. 33–34, 37–38.

### Elicitation (8)

#### MR-001 — Personal preferences override generic mood/style heuristics

- **B01-R001** — IF Client associations or preferences conflict with a generic hue association; THEN Prioritize elicited preferences and review alternatives. Reference: B01, 19–21, 28–29.
- **B02-R034** — IF Client has different priorities than a generic aesthetic heuristic; THEN Reassess alternatives with user requirements; do not override essential safety. Reference: B02, 214–215, 220–221.
- **B05-R013** — IF Client reports negative personal associations; THEN Down-rank or exclude the associated colour according to client priority. Reference: B05, 14–16.
- **B07-R033** — IF Colour preferences conflict with generic mood rules; THEN prioritize verified individual/cultural needs subject to functional constraints. Reference: B07, pp. 243–244,423.
- **B11-R016** — IF regional style requested but occupant preferences conflict; THEN offer alternatives instead of imposing a fixed Bawa palette. Reference: B11, 4–5, 12, 16.

#### MR-002 — Verify individual and cultural colour meanings

- **B01-R002** — IF Cultural symbolism matters; THEN Ask users about locally meaningful or unacceptable colours. Reference: B01, 21, 28.
- **B02-R033** — IF Colour symbolism is proposed based on another culture; THEN Verify meaning with the actual users before applying. Reference: B02, 438–440; 15.
- **B05-R014** — IF Cultural meaning is important; THEN Ask about local and individual colour associations before selecting. Reference: B05, 16.
- **B05-R015** — IF Only demographic identity is known; THEN Do not infer an individual's colour preferences from group membership. Reference: B05, 16.

#### MR-003 — Ask for missing design objectives

- **B01-R067** — IF Critical input unknown; THEN Ask targeted follow-up before making dependent recommendation. Reference: B01, 77–81.
- **B05-R016** — IF Desired message is unknown; THEN Ask for the intended atmosphere before selecting dominant colours. Reference: B05, 62.

#### MR-037 — Identify common preferences and allow personal zones

- **B01-R003** — IF Users occupy a shared home; THEN Identify common preferences and allow personal zones. Reference: B01, 145–146.

#### MR-038 — Analyse shared user requirements rather than designer taste

- **B01-R004** — IF Public building serves diverse users; THEN Analyse shared user requirements rather than designer taste. Reference: B01, 70–71.

#### MR-039 — Prefer subtle stimulation over intense large-area colour

- **B01-R005** — IF Long exposure to a colour scheme; THEN Prefer subtle stimulation over intense large-area colour. Reference: B01, 21, 72–73.

#### MR-080 — Offer visual references or a sketch-based preference exercise

- **B02-R001** — IF Client struggles to describe desired atmosphere verbally; THEN Offer visual references or a sketch-based preference exercise. Reference: B02, 13–14.

#### MR-128 — Review suitability of palette for their needs and preferences

- **B05-R018** — IF Target occupants identified; THEN Review suitability of palette for their needs and preferences. Reference: B05, 62.

### Function (24)

#### MR-034 — Limit distraction during demanding concentration tasks

- **B01-R046** — IF Long-duration office work; THEN Keep large surfaces in direct field of view similar in brightness, allow stronger contrast outside it. Reference: B01, 105.
- **B01-R051** — IF Exhausting rapidly changing tasks; THEN Consider quieter colours and avoid harsh contrasts. Reference: B01, 108.
- **B02-R007** — IF Intense hues are proposed for small individual work areas; THEN Request occupant feedback; offer less saturated alternatives. Reference: B02, 121.
- **B06-R005** — IF Complex concentration task; THEN Prefer restrained environmental stimulation. Reference: B06, 22–23.

#### MR-035 — Introduce controlled variation for monotonous work

- **B01-R048** — IF Repetitive monotonous work; THEN Consider lively controlled colour variation. Reference: B01, 107–108.
- **B06-R006** — IF Routine task and monotonous surroundings; THEN Consider moderate variation. Reference: B06, 23, 33–35.

#### MR-057 — Balance warm bright nuances and cooler contrasts, avoid distracting patterns

- **B01-R041** — IF Classroom for sustained study; THEN Balance warm bright nuances and cooler contrasts, avoid distracting patterns. Reference: B01, 93.

#### MR-058 — Aim for calming and refreshing impression distinct from classrooms

- **B01-R043** — IF Staffroom for recovery; THEN Aim for calming and refreshing impression distinct from classrooms. Reference: B01, 94.

#### MR-059 — Aim for dynamic activity and perceived ease, balance thermal impressions

- **B01-R044** — IF Indoor sports space; THEN Aim for dynamic activity and perceived ease, balance thermal impressions. Reference: B01, 95.

#### MR-060 — Coordinate varied lighting and tactile materials without excessive visual disturbance

- **B01-R045** — IF Space for restorative sensory experiences; THEN Coordinate varied lighting and tactile materials without excessive visual disturbance. Reference: B01, 97.

#### MR-061 — Assess historical reflectance reference ranges: ceiling 70–85%, walls 50–65%, floor 20–40%, work surfaces 20–50%; matt to silk matt

- **B01-R047** — IF Computer workstation; THEN Assess historical reflectance reference ranges: ceiling 70–85%, walls 50–65%, floor 20–40%, work surfaces 20–50%; matt to silk matt. Reference: B01, 105.

#### MR-062 — Consider cool blue/blue-green nuances for perceived compensation; correct heat physically

- **B01-R049** — IF Hot work environment; THEN Consider cool blue/blue-green nuances for perceived compensation; correct heat physically. Reference: B01, 107–108.

#### MR-063 — Consider warm orange-red or brown nuances for perceived compensation; correct cold physically

- **B01-R050** — IF Cold work environment; THEN Consider warm orange-red or brown nuances for perceived compensation; correct cold physically. Reference: B01, 107–108.

#### MR-064 — Consider a visually engaging ceiling lighter than walls

- **B01-R052** — IF Patient spends prolonged time in bed; THEN Consider a visually engaging ceiling lighter than walls. Reference: B01, 119.

#### MR-065 — Avoid saturated reflecting surfaces and assess colour rendering

- **B01-R053** — IF Visual diagnosis depends on skin appearance; THEN Avoid saturated reflecting surfaces and assess colour rendering. Reference: B01, 119, 121.

#### MR-066 — Use balanced warm/cool nuances; avoid dominant pure saturated signal hues and clinical monotony

- **B01-R054** — IF Long-term residential care; THEN Use balanced warm/cool nuances; avoid dominant pure saturated signal hues and clinical monotony. Reference: B01, 127–128.

#### MR-067 — Consider subtle sensory stimulation, natural materials and connection to nature

- **B01-R055** — IF Hospice atmosphere needs intimacy and comfort; THEN Consider subtle sensory stimulation, natural materials and connection to nature. Reference: B01, 137.

#### MR-071 — Consider moderately stronger colour accents

- **B01-R059** — IF Desired sociable restaurant atmosphere; THEN Consider moderately stronger colour accents. Reference: B01, 142.

#### MR-072 — Choose restrained colour nuances and materials

- **B01-R060** — IF Desired elegant and quiet atmosphere; THEN Choose restrained colour nuances and materials. Reference: B01, 142.

#### MR-073 — Consider sea-associated cool nuances, based on client preference

- **B01-R061** — IF Seafood concept and desired freshness; THEN Consider sea-associated cool nuances, based on client preference. Reference: B01, 142.

#### MR-074 — Consider warm red/orange/yellow or fresh greens; test food and skin appearance

- **B01-R062** — IF Dining palette intended to support food presentation; THEN Consider warm red/orange/yellow or fresh greens; test food and skin appearance. Reference: B01, 143.

#### MR-075 — Consider blue-green accents and complementary contrasts

- **B01-R063** — IF Food display needs contrasting background; THEN Consider blue-green accents and complementary contrasts. Reference: B01, 143.

#### MR-076 — Consider differentiated lighting around tables and accent lighting

- **B01-R064** — IF Flat lighting or lack of intimacy; THEN Consider differentiated lighting around tables and accent lighting. Reference: B01, 143.

#### MR-077 — Assess occupant wishes, room use and relationships between rooms rather than generic style prescription

- **B01-R065** — IF Living space colour concept requested; THEN Assess occupant wishes, room use and relationships between rooms rather than generic style prescription. Reference: B01, 145–146.

#### MR-084 — Evaluate separate palettes for each zone

- **B02-R006** — IF Shared activity zones and focused work zones differ; THEN Evaluate separate palettes for each zone. Reference: B02, 121–122.

#### MR-085 — Consider a restrained architectural base with flexible personal accents

- **B02-R008** — IF Occupants want to personalize workspaces; THEN Consider a restrained architectural base with flexible personal accents. Reference: B02, 122–123.

#### MR-086 — Translate organizational values into a coherent design rather than relying on literal symbols alone

- **B02-R009** — IF Brand identity is required; THEN Translate organizational values into a coherent design rather than relying on literal symbols alone. Reference: B02, 121–123.

#### MR-144 — Consider brand colours and differentiation as soft constraints; maintain function

- **B05-R036** — IF Commercial client has a defined brand message; THEN Consider brand colours and differentiation as soft constraints; maintain function. Reference: B05, 8–10, 62.

### Geometry (8)

#### MR-009 — Consider advancing/receding colour effects, not physical change

- **B01-R021** — IF End wall should appear closer; THEN Consider warm bright advancing colour on end wall. Reference: B01, 67–68.
- **B01-R022** — IF End wall should appear farther away; THEN Consider light cool receding colour. Reference: B01, 67–68.
- **B01-R026** — IF Wall intended to feel close or enclosing; THEN Consider warm nuances. Reference: B01, 73.
- **B01-R027** — IF Wall intended to feel distant; THEN Consider cool nuances. Reference: B01, 73.
- **B05-R012** — IF Advancing or receding effect requested; THEN Consider warm/cool character and saturation together; verify in context. Reference: B05, 17.

#### MR-045 — Prefer ceiling lighter than adjacent walls

- **B01-R017** — IF Low ceiling and desired higher appearance; THEN Prefer ceiling lighter than adjacent walls. Reference: B01, 68, 73.

#### MR-046 — Consider a darker ceiling relative to walls

- **B01-R018** — IF Ceiling should appear lower; THEN Consider a darker ceiling relative to walls. Reference: B01, 67, 73.

#### MR-047 — Consider pale cool side walls; assess all surfaces together

- **B01-R019** — IF Room should appear wider; THEN Consider pale cool side walls; assess all surfaces together. Reference: B01, 67–68.

#### MR-048 — Consider warmer advancing side walls

- **B01-R020** — IF Room should appear narrower; THEN Consider warmer advancing side walls. Reference: B01, 67–68.

#### MR-049 — Consider ceiling lighter than walls and floor darker than walls

- **B01-R023** — IF General residential scheme seeks grounded natural brightness order; THEN Consider ceiling lighter than walls and floor darker than walls. Reference: B01, 73.

#### MR-050 — Reconsider floor brightness and material

- **B01-R024** — IF Floor lighter than walls and grounded impression desired; THEN Reconsider floor brightness and material. Reference: B01, 73.

#### MR-051 — Consider higher relative lightness; compare surrounding surfaces

- **B01-R025** — IF Perceived visual weight should be reduced; THEN Consider higher relative lightness; compare surrounding surfaces. Reference: B01, 68.

### Lighting (28)

#### MR-010 — Record CCT and colour rendering independently

- **B01-R028** — IF Artificial lighting selected; THEN Record CCT and colour rendering separately. Reference: B01, 43–44.
- **B06-R024** — IF Two sources have equal CCT; THEN Do not infer equal colour rendering; request CRI/SPD and samples. Reference: B06, 58–59.
- **B06-R025** — IF Two sources have equal CRI and CCT; THEN Do not assume identical rendering; inspect critical colours. Reference: B06, 59.

#### MR-012 — Investigate direct sunlight glare and suitable shading

- **B01-R032** — IF Daylight glare present; THEN Consider adjustable shading. Reference: B01, 47.
- **B02-R018** — IF Daylight causes discomfort or task difficulty; THEN Investigate glare, excess brightness, heat gain and adjustable controls. Reference: B02, 311, 314.
- **B06-R032** — IF Direct sun creates glare or heat gain; THEN Investigate shading while preserving useful daylight. Reference: B06, 79–83.
- **B07-R006** — IF Window faces east or west and receives low-angle sun; THEN investigate suitable shading and glare before palette approval. Reference: B07, Low-angle sunlight is difficult to shade; pp. 111–113.
- **B07-R029** — IF Blinds are usually closed while lights are on; THEN investigate glare/solar gain and alternative shading strategies. Reference: B07, pp. 205, section 7.2.

#### MR-013 — Address reflected glare through finish and viewing/light geometry

- **B01-R031** — IF Reflected glare from shiny finish; THEN Consider lower-gloss finish and revise light positioning. Reference: B01, 46–47.
- **B02-R025** — IF Glossy materials create reflected glare or confusing images; THEN Consider matte, brushed, frosted or non-reflective alternatives as appropriate. Reference: B02, 337, 342.
- **B06-R021** — IF Glossy task surface causes reflections; THEN Consider low-gloss finish and reposition lighting. Reference: B06, 53.
- **B06-R022** — IF Glossy retained feature causes reflections; THEN Review reflected field of view and shield/reposition bright sources. Reference: B06, 213–214.
- **B07-R022** — IF Dark glossy finish chosen to reduce glare; THEN do not assume low diffuse reflectance eliminates specular glare. Reference: B07, Figure 6.4, p. 216.
- **B07-R023** — IF Bright glossy surface in task reflection path; THEN consider matte surface and reposition task/light. Reference: B07, pp. 410–413.
- **B07-R030** — IF Screen/task exhibits veiling reflections; THEN change viewing geometry or shading and re-evaluate finishes. Reference: B07, pp. 410–415.
- **B12-R004** — IF High-sheen wall proposed where glare or imperfections are a concern; THEN Review a lower-sheen alternative and test its actual lighting appearance.. Reference: B12, Ch 11, PDF p. 297, Table 11.1; B06/B08 for glare context.

#### MR-023 — Evaluate both daylight and electric lighting scenes

- **B02-R017** — IF Daylight and electric light both contribute; THEN Assess integration of artificial lighting and daylight controls. Reference: B02, 312.
- **B07-R026** — IF Daylight supplemented by electric lighting; THEN assess light distribution and colour compatibility. Reference: B07, pp. 240–242.
- **B07-R027** — IF Same room used during day and after dark; THEN consider separate adjustable scenes and test palette in both. Reference: B07, p. 240; design adaptation.

#### MR-036 — Consider task-background brightness balance

- **B01-R033** — IF Extreme light-dark contrast within direct field of vision; THEN Reduce excessive luminance differences. Reference: B01, 47, 71.
- **B01-R042** — IF Teaching board in direct visual field; THEN Avoid excessive brightness contrast between board and surroundings. Reference: B01, 93.
- **B08-R002** — IF Task and dark surroundings have substantial luminance differences; THEN Review task-background and remote-surface luminance balance; historical 3:1 adjacent and 10:1 remote guidelines are review triggers, not universal compliance thresholds. Reference: B08, 2, Visual Comfort Requirements.

#### MR-052 — Review luminaire position and glare protection

- **B01-R030** — IF Direct glare present; THEN Review luminaire position and glare protection. Reference: B01, 46–47.

#### MR-145 — Identify surfaces and objects to illuminate before selecting luminaires

- **B06-R001** — IF Lighting design not established; THEN Identify surfaces and objects to illuminate before selecting luminaires. Reference: B06, 3–5.

#### MR-146 — Assess surface luminance and surroundings, not just incident lux

- **B06-R002** — IF User wants brighter appearance; THEN Assess surface luminance and surroundings, not just incident lux. Reference: B06, 11–12, 43–44.

#### MR-147 — Consider balanced ambient lighting with restrained focal contrast

- **B06-R007** — IF Desired atmosphere is quiet; THEN Consider balanced ambient lighting with restrained focal contrast. Reference: B06, 27–29.

#### MR-148 — Consider focal illumination relative to ambient

- **B06-R008** — IF Feature requires visual emphasis; THEN Consider focal illumination relative to ambient. Reference: B06, 27–29, 226.

#### MR-149 — Consider controlled sparkle; screen for glare

- **B06-R009** — IF Festive or decorative highlights desired; THEN Consider controlled sparkle; screen for glare. Reference: B06, 27–29, 53–55.

#### MR-150 — Evaluate perimeter and vertical surface illumination

- **B06-R010** — IF Room should appear larger; THEN Evaluate perimeter and vertical surface illumination. Reference: B06, 30–32.

#### MR-151 — Support facial clarity with appropriate general illumination

- **B06-R011** — IF Public interaction is desired; THEN Support facial clarity with appropriate general illumination. Reference: B06, 30.

#### MR-152 — Consider selective nonuniform lighting while retaining safe visibility

- **B06-R012** — IF Intimacy is desired; THEN Consider selective nonuniform lighting while retaining safe visibility. Reference: B06, 30–33, 227–229.

#### MR-153 — Review interreflection, surface distribution and focal light

- **B06-R016** — IF Large light surfaces reduce intended dramatic contrast; THEN Review interreflection, surface distribution and focal light. Reference: B06, 44–45.
- **B12-R009** — IF Indirect lighting is planned using ceiling as reflector; THEN Assess ceiling reflectance, surface smoothness and obstructions.. Reference: B12, Ch 15, PDF p. 476.

#### MR-154 — Consider grazing light

- **B06-R017** — IF Rough material texture should be emphasized; THEN Consider grazing light. Reference: B06, 45–46.

#### MR-155 — Consider diffuse frontal wash rather than grazing

- **B06-R018** — IF Smooth wall imperfections should be minimized; THEN Consider diffuse frontal wash rather than grazing. Reference: B06, 46.

#### MR-156 — Consider diffuse fill to soften excessive shadows

- **B06-R019** — IF Fine surface detail must be visible; THEN Consider diffuse fill to soften excessive shadows. Reference: B06, 46–49.

#### MR-157 — Investigate direction, luminance, area and position, not wattage alone

- **B06-R020** — IF Glare reported; THEN Investigate direction, luminance, area and position, not wattage alone. Reference: B06, 49–53.

#### MR-158 — Flag possible colour distortion; test alternative sources

- **B06-R023** — IF Source spectrum lacks wavelengths important to a material; THEN Flag possible colour distortion; test alternative sources. Reference: B06, 56–58.

#### MR-159 — Request source data; compare samples under spectrally distinct lights

- **B06-R027** — IF Lighting is unknown; THEN Request source data; compare samples under spectrally distinct lights. Reference: B06, 61.

#### MR-160 — Consider warm white with suitable light distribution and quantity

- **B06-R028** — IF Warm relaxed atmosphere desired; THEN Consider warm white with suitable light distribution and quantity. Reference: B06, 60–61.

#### MR-161 — Consider neutral/cooler white as candidate and verify task visibility

- **B06-R029** — IF Visual clarity desired; THEN Consider neutral/cooler white as candidate and verify task visibility. Reference: B06, 60–61.

#### MR-162 — Check colour consistency and sample appearance

- **B06-R034** — IF Multiple LED luminaires illuminate adjacent surfaces; THEN Check colour consistency and sample appearance. Reference: B06, 129–132.

#### MR-163 — Consider suitable wallwash/perimeter lighting

- **B06-R035** — IF Walls look patchy due to unintended downlight scallops; THEN Consider suitable wallwash/perimeter lighting. Reference: B06, 209–212.

#### MR-164 — Consider task-ambient lighting with adequate local illuminance

- **B06-R036** — IF Fixed detailed task location; THEN Consider task-ambient lighting with adequate local illuminance. Reference: B06, 214–215.

#### MR-165 — Consider flexible or general-ambient distribution

- **B06-R037** — IF Task location changes frequently; THEN Consider flexible or general-ambient distribution. Reference: B06, 214–215.

#### MR-166 — Flag review of efficiency, brightness and glare; do not automatically reject

- **B06-R038** — IF Task-oriented room surface reflectance outside source guideline; THEN Flag review of efficiency, brightness and glare; do not automatically reject. Reference: B06, 236–237.

### Materials (23)

#### MR-017 — Evaluate colour together with substrate, finish and texture

- **B01-R035** — IF Surface substrate or texture changes; THEN Reassess same colour on the actual substrate and finish. Reference: B01, 50, 55.
- **B01-R037** — IF Material and palette contribute competing impressions; THEN Assess material and colour as a combined visual and sensory system. Reference: B01, 50, 55.
- **B02-R003** — IF Theme has been selected; THEN Evaluate colour together with texture, form, scale, material and function. Reference: B02, 98–101.
- **B03-R007** — IF Colourant will be applied to a different substrate; THEN Request material-specific sample assessment. Reference: B03, 22–23.
- **B10-R007** — IF two materials have different gloss or texture; THEN compare total material appearance as well as colour difference. Reference: B10, 2.15, 14.1.
- **B10-R008** — IF finish is textured; THEN assess lightness variations and texture in representative samples. Reference: B10, 2.15.
- **B12-R019** — IF Wood is retained or proposed as a dominant material; THEN Evaluate actual grain, species, stain and natural colour variation.. Reference: B12, Ch 7, PDF pp. 184–185; solid wood properties section.

#### MR-032 — Model directional reflection only with appropriate optical data

- **B08-R001** — IF Material selected for daylight reflection; THEN Assess total reflectance and directional reflection pattern independently. Reference: B08, 4, Surface Photometry Characterisation / Selection of Appropriate Materials.
- **B10-R010** — IF illumination or viewpoint changes for glossy material; THEN reassess highlights and apparent gloss. Reference: B10, 14.2.3, 15.2.
- **B10-R012** — IF material rendering requires directional appearance and sufficient measurement data exist; THEN consider a BRDF-based model. Reference: B10, 15.2–15.4.

#### MR-053 — Consider finish that preserves its visible character

- **B01-R036** — IF Natural material texture is valued; THEN Consider finish that preserves its visible character. Reference: B01, 75.

#### MR-054 — Review safety and environmental suitability

- **B01-R038** — IF Material or coating selection; THEN Review safety and environmental suitability. Reference: B01, 75.
- **B12-R012** — IF Indoor air quality is a priority or coatings are specified; THEN Check VOC/emissions documentation and suitable installation conditions.. Reference: B12, Ch 1, PDF p. 27; Ch 2, PDF pp. 32–33; Ch 11, PDF p. 299.

#### MR-106 — Evaluate appearance separately for each medium

- **B03-R008** — IF Transparent and opaque finishes are being compared; THEN Evaluate appearance separately for each medium. Reference: B03, 22–23.

#### MR-203 — store colour, texture, gloss and translucency separately

- **B10-R009** — IF material is evaluated; THEN store colour, texture, gloss and translucency separately. Reference: B10, 14.1.

#### MR-204 — assess its translucency with representative thickness and lighting

- **B10-R011** — IF material transmits or scatters light; THEN assess its translucency with representative thickness and lighting. Reference: B10, 14.3.

#### MR-222 — Consider flat or matte finish; confirm required washability.

- **B12-R001** — IF Low-contact painted surface with minor imperfections; THEN Consider flat or matte finish; confirm required washability.. Reference: B12, Ch 11, PDF p. 297, Table 11.1.

#### MR-223 — Consider eggshell; verify product performance.

- **B12-R002** — IF Residential wall needs some washability and easy touch-up; THEN Consider eggshell; verify product performance.. Reference: B12, Ch 11, PDF p. 297, Table 11.1.

#### MR-224 — Consider satin or semigloss; assess glare, surface defects and touch-up limitations.

- **B12-R003** — IF Trim requires frequent cleaning; THEN Consider satin or semigloss; assess glare, surface defects and touch-up limitations.. Reference: B12, Ch 11, PDF p. 297, Table 11.1.

#### MR-225 — Verify compatible primer, undercoat and topcoat and substrate preparation.

- **B12-R005** — IF Paint system selected for a substrate; THEN Verify compatible primer, undercoat and topcoat and substrate preparation.. Reference: B12, Ch 11, PDF p. 297.

#### MR-226 — Flag preparation or repair before finish specification.

- **B12-R006** — IF Substrate is loose or degraded; THEN Flag preparation or repair before finish specification.. Reference: B12, Ch 11, PDF p. 297.

#### MR-227 — Check manufacturer abrasion, stain and cleaning resistance for expected use.

- **B12-R010** — IF Finish exposed to repeated cleaning or heavy traffic; THEN Check manufacturer abrasion, stain and cleaning resistance for expected use.. Reference: B12, Ch 1, PDF pp. 15–16, 27–28.

#### MR-228 — Check resistance of product, substrate and installation system to expected exposure.

- **B12-R011** — IF Finish exposed to moisture or cleaning chemicals; THEN Check resistance of product, substrate and installation system to expected exposure.. Reference: B12, Ch 1, PDF p. 16.

#### MR-230 — Check tile suitability and abrasion/wear rating for intended use; verify current product data.

- **B12-R016** — IF Floor tile is proposed for a high-traffic location; THEN Check tile suitability and abrasion/wear rating for intended use; verify current product data.. Reference: B12, Ch 13, PDF p. 365, Table 13.2.

#### MR-231 — Do not assume floor suitability; verify load, wear and slip performance.

- **B12-R017** — IF Decorative wall tile is proposed for flooring; THEN Do not assume floor suitability; verify load, wear and slip performance.. Reference: B12, Ch 14, PDF p. 417; Ch 13, PDF p. 365.

#### MR-232 — Review stone porosity, sealing and reapplication needs; compare alternatives.

- **B12-R018** — IF Stone finish is chosen for a stain-prone or low-maintenance location; THEN Review stone porosity, sealing and reapplication needs; compare alternatives.. Reference: B12, Ch 13, PDF pp. 366–368.

#### MR-233 — Verify moisture suitability and acclimation requirements before installation.

- **B12-R020** — IF Wood flooring is proposed in variable humidity; THEN Verify moisture suitability and acclimation requirements before installation.. Reference: B12, Ch 7, PDF p. 184.

#### MR-234 — Check whether proposed coating tends to amber or yellow; compare actual coated samples.

- **B12-R021** — IF Pale wood finish or stable colour is important; THEN Check whether proposed coating tends to amber or yellow; compare actual coated samples.. Reference: B12, Ch 11, PDF pp. 308–310.

#### MR-235 — Check product lightfastness; consider suitable polyester options and verify actual fabric rating.

- **B12-R022** — IF Sun-exposed textile is being selected; THEN Check product lightfastness; consider suitable polyester options and verify actual fabric rating.. Reference: B12, Ch 12, PDF pp. 335–336.

#### MR-236 — Review moisture sensitivity and avoid wet-area leather tiles.

- **B12-R023** — IF Upholstery or flooring made of leather is proposed in humid/wet conditions; THEN Review moisture sensitivity and avoid wet-area leather tiles.. Reference: B12, Ch 12, PDF pp. 358–360.

#### MR-238 — Consider acoustically suitable ceiling alternatives and assess their light reflectance separately.

- **B12-R025** — IF Sound absorption is essential and hard reflective ceiling finish is proposed; THEN Consider acoustically suitable ceiling alternatives and assess their light reflectance separately.. Reference: B12, Ch 15, PDF pp. 476–477.

#### MR-240 — Consider hard nonabsorbent finishes compatible with wet-area assembly; verify applicable local requirements.

- **B12-R027** — IF Wet shower or bath surface needs a finish; THEN Consider hard nonabsorbent finishes compatible with wet-area assembly; verify applicable local requirements.. Reference: B12, Ch 1, PDF p. 26; Ch 14, PDF p. 417.

### Palette retrieval (5)

#### MR-107 — Retrieve records of matching palette size; preserve source ID

- **B03-R012** — IF Two, three or four candidate colours are requested; THEN Retrieve records of matching palette size; preserve source ID. Reference: B03, 12, 26–257.

#### MR-108 — Consider it as a candidate subject to other design requirements

- **B03-R014** — IF A source combination contains a fixed material-compatible colour; THEN Consider it as a candidate subject to other design requirements. Reference: B03, 22–24.

#### MR-129 — Consider compatible options within the same mood; reassess whole palette

- **B05-R019** — IF Additional colours requested; THEN Consider compatible options within the same mood; reassess whole palette. Reference: B05, 63–64.

#### MR-130 — Do not impose a universal count; choose according to design objective

- **B05-R020** — IF Palette size unspecified; THEN Do not impose a universal count; choose according to design objective. Reference: B05, 64.

#### MR-143 — Retrieve candidate palette characteristics; do not guarantee emotional effect

- **B05-R035** — IF Desired atmosphere matches a named mood profile; THEN Retrieve candidate palette characteristics; do not guarantee emotional effect. Reference: B05, 65–115.

### Regional style (17)

#### MR-081 — Investigate local material character, light, climate and cultural history

- **B02-R002** — IF Regional identity is requested; THEN Investigate local material character, light, climate and cultural history. Reference: B02, 15.

#### MR-099 — Consider a restrained background that highlights them

- **B02-R031** — IF Culturally meaningful objects or textiles are intended focal features; THEN Consider a restrained background that highlights them. Reference: B02, 439, Table 25.2.

#### MR-100 — Explore meaningful local patterns, art and materials rather than imposing a stock ethnic palette

- **B02-R032** — IF User seeks contemporary expression of tradition; THEN Explore meaningful local patterns, art and materials rather than imposing a stock ethnic palette. Reference: B02, 438–440, Tables 25.1–25.3.

#### MR-208 — consider a material-led palette

- **B11-R001** — IF Bawa-inspired theme requested; THEN consider a material-led palette. Reference: B11, 4–5, 12–15.

#### MR-209 — include timber colour as a fixed palette anchor

- **B11-R002** — IF timber columns and roof structure retained; THEN include timber colour as a fixed palette anchor. Reference: B11, 5, 12–15.

#### MR-210 — include actual stone appearance as fixed material

- **B11-R003** — IF natural granite bases retained; THEN include actual stone appearance as fixed material. Reference: B11, 5, 12.

#### MR-211 — coordinate proposed finishes with its actual hue and texture

- **B11-R004** — IF local clay roof or paving is visually prominent; THEN coordinate proposed finishes with its actual hue and texture. Reference: B11, 5, 12–15.

#### MR-212 — include courtyard finishes and vegetation in visual context

- **B11-R005** — IF courtyard is visible from interior; THEN include courtyard finishes and vegetation in visual context. Reference: B11, 5–11, 13–15.

#### MR-213 — consider water appearance as a variable visual accent

- **B11-R006** — IF pool visible from interior; THEN consider water appearance as a variable visual accent. Reference: B11, 13–15.

#### MR-214 — evaluate preservation of existing light-dark material contrast

- **B11-R007** — IF dark exposed rafters and lighter walls present; THEN evaluate preservation of existing light-dark material contrast. Reference: B11, 12–15.

#### MR-215 — assess palette continuity across visible zones

- **B11-R009** — IF courtyard and verandah connect rooms; THEN assess palette continuity across visible zones. Reference: B11, 5, 12–15.

#### MR-216 — consider locally sourced materials with actual sample review

- **B11-R010** — IF tropical theme and local craftsmanship desired; THEN consider locally sourced materials with actual sample review. Reference: B11, 5.

#### MR-217 — consider restrained primary-colour accents

- **B11-R011** — IF client wants tropical modernism with vivid identity; THEN consider restrained primary-colour accents. Reference: B11, 16.

#### MR-218 — consider localized contrasting reveals subject to context

- **B11-R012** — IF architectural openings need emphasis; THEN consider localized contrasting reveals subject to context. Reference: B11, 16.

#### MR-219 — consider common base palette plus differentiated accents

- **B11-R013** — IF adjacent rooms require distinct identities; THEN consider common base palette plus differentiated accents. Reference: B11, 16.

#### MR-220 — evaluate samples under shaded and exposed daylight

- **B11-R014** — IF deep eaves or verandah shade the room; THEN evaluate samples under shaded and exposed daylight. Reference: B11, 5, 12–15.

#### MR-221 — do not assign exact historic colours

- **B11-R015** — IF only monochrome architectural images available; THEN do not assign exact historic colours. Reference: B11, 6–11.

### Safety (2)

#### MR-033 — Avoid unsupported physiological or thermal colour claims

- **B01-R006** — IF Colour claimed to produce lasting medical effect; THEN Do not make physiological treatment claims. Reference: B01, 24.
- **B07-R032** — IF User requests warm colour to increase actual room temperature; THEN explain perceived colour association is not a physical thermal solution. Reference: B07, p. 244; distinguish solar absorption from subjective warmth.

#### MR-229 — Flag professional and local-code verification; do not claim compliance.

- **B12-R014** — IF Mandatory finish safety or occupancy requirements are unknown; THEN Flag professional and local-code verification; do not claim compliance.. Reference: B12, Ch 1, PDF pp. 19–26; proposed unknown policy.

### Validation (10)

#### MR-011 — Test real finishes under intended lighting and context

- **B01-R029** — IF Colour or material proposed; THEN Test physical samples under intended illumination. Reference: B01, 43.
- **B03-R015** — IF A candidate uses scanned RGB values; THEN Mark values approximate and require actual material/paint sample verification. Reference: B03, 22–24; scan limitation.
- **B04-R020** — IF A candidate passes harmony and context rules but lacks real material/context review; THEN Label provisional; request actual adjacent samples under relevant lighting and viewing conditions (B01/B02). Reference: B04, 2–10; B01 lighting/material.
- **B06-R040** — IF Final palette and lighting not physically checked; THEN Mark provisional; require actual finishes and intended sources in mock-up. Reference: B06, 247.
- **B07-R028** — IF Colour rendering critical; THEN test material samples under intended illuminants. Reference: B07, pp. 236–242.
- **B07-R034** — IF Daylight/reflectance data incomplete or palette untested; THEN report provisional result and request measurements or sample check. Reference: B07, pp. 148,188,240–242; implementation safeguard.
- **B10-R017** — IF final palette is communicated through screen or print; THEN disclose reproduction differences and request actual finish samples. Reference: B10, 6.4–6.6, 10, 14–15.
- **B12-R028** — IF Colour selection depends on a specific finish or coating; THEN Review the actual finished sample, not a bare substrate or generic screen colour.. Reference: B12, Ch 11, PDF pp. 297–298, 308–310; proposed validation application.

#### MR-018 — Review representative larger swatches in context

- **B03-R011** — IF Colour moves from a small swatch to a large surface; THEN Test a larger sample before final acceptance. Reference: B03, 23–24.
- **B07-R020** — IF Colour is selected from small swatch for large wall; THEN require larger sample in intended location. Reference: B07, Area changes perceived strength; pp. 240,244–246.
- **B09-R015** — IF Paint chip approved away from installation; THEN Require larger in-context sample under planned light. Reference: B09, Introduction xxi, 134–139.

#### MR-098 — Record windows, lighting, floor, walls, furnishings, edges, colour/contrast, obstacles and visit conditions

- **B02-R030** — IF Renovating existing room for visual needs; THEN Record windows, lighting, floor, walls, furnishings, edges, colour/contrast, obstacles and visit conditions. Reference: B02, 338, Fig. 19.1.

#### MR-131 — Compare samples against a neutral grey background, then actual surroundings

- **B05-R022** — IF Colour matching comparison requested; THEN Compare samples against a neutral grey background, then actual surroundings. Reference: B05, 63.

#### MR-167 — Request measurement or photometric calculation before compliance claim

- **B06-R039** — IF Task illuminance unknown or unverified; THEN Request measurement or photometric calculation before compliance claim. Reference: B06, 234–247.

#### MR-182 — Match geometry, colour, reflectivity, texture and transmittance of real finishes and furnishings

- **B08-R003** — IF Physical scale model is used to compare colour alternatives; THEN Match geometry, colour, reflectivity, texture and transmittance of real finishes and furnishings. Reference: B08, 9, Scale Models / Materials and Construction of the Model.

#### MR-183 — Block apertures and check for unintended light transmission or leaks before interpreting measurements

- **B08-R004** — IF Physical model has opaque surfaces or joints; THEN Block apertures and check for unintended light transmission or leaks before interpreting measurements. Reference: B08, 9, Scale Models / Materials and Construction of the Model.

#### MR-184 — Use representative actual glazing when assessing transmitted light; otherwise disclose model limitations

- **B08-R005** — IF Model has tinted, semi-reflective or prismatic glazing; THEN Use representative actual glazing when assessing transmitted light; otherwise disclose model limitations. Reference: B08, 9, Scale Models / Materials and Construction of the Model.

#### MR-185 — Record sky conditions and monitor changing sky luminance during measurement

- **B08-R006** — IF Quantitative physical daylight model is tested under real sky; THEN Record sky conditions and monitor changing sky luminance during measurement. Reference: B08, 9, Scale Models / Real Sky Conditions.

#### MR-186 — Choose model detail and scale to suit solar access, room performance or aperture-level question; use full mock-up if necessary

- **B08-R008** — IF Daylight validation model is proposed; THEN Choose model detail and scale to suit solar access, room performance or aperture-level question; use full mock-up if necessary. Reference: B08, 9, Scale Models / Materials and Construction of the Model.
