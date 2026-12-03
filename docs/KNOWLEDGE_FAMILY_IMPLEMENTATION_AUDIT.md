# Knowledge family implementation audit — 3 December 2026

All 240 families are accounted for. A–G below describe implementation disposition, **not completeness**. Existing source records and family aggregations are unchanged. The prior manually reviewed `completion_audit.json` dispositions are reconciled with the current explicit rule map; this audit never compiles natural-language triggers. Deferred classifications are proposals, not workflow implementation credit.

| Class | Disposition | Families |
|---|---|---:|
| A | Explicit CLIPS reasoning | 15 |
| B | Retain/merge existing scoped rules | 60 |
| C | Questionnaire workflow | 16 |
| D | Calculation-assisted reasoning | 27 |
| E | Physical verification workflow | 62 |
| F | Background/reference | 48 |
| G | Insufficient evidence or representation | 12 |

**Current implementation:** 30 partial, 52 advisory-only, 158 unimplemented; zero fully implemented. The machine-readable [family audit](../knowledge/family_implementation_audit.json) contains exact input patterns, output expressions, potential consumers, original triggers/references, tests, evidence dependencies, policy links and deferred branches for every family. This document summarizes the same records.

The current source-linked task, role, spatial and lighting chains improve decision sensitivity. Material/shading/CRI/exterior workflows prescribe specific review actions; they do not prove physical compatibility or earn extra ranking votes. Calculation dispositions retain authored Python arithmetic with CLIPS interpretation. Advice-only families stay advisory. Counts are not a quality score.

| Family | Disposition | Current coverage | Explicit productions | Deferred branches |
|---|---|---|---|---|
| MR-001 — Personal preferences override generic mood/style heuristics | B | advisory_only | personal-exclusion | B01-R001, B02-R034, B07-R033, B11-R016 |
| MR-002 — Verify individual and cultural colour meanings | C | not_implemented | None | B01-R002, B02-R033, B05-R014, B05-R015 |
| MR-003 — Ask for missing design objectives | B | partially_implemented | ask-colour_relationship, ask-daylight_obstruction, ask-window_arrangement, ask-exterior_reflection, ask-task_location, ask-room_type, ask-activity, ask-spatial_goal, ask-daylight_level, ask-theme, ask-mood, ask-retained_material, ask-excluded_family, ask-glare, ask-critical_boundary, ask-occupancy_period, ask-local_safety_status, ask-spatial_priority, ask-mood_priority, ask-exclusion_scope, ask-moisture_exposure, ask-cleaning_frequency, ask-substrate_condition, ask-slip_suitability, ask-moisture_suitability, ask-boundary_visibility, ask-finish_washability, ask-window_orientation, ask-direct_sun, ask-shading, ask-cct_k, ask-cri_ra, ask-courtyard_visible, ask-acoustic_suitability, ask-retained_wall, ask-retained_ceiling, ask-retained_floor, ask-retained_accent, explicit-uncertainty | B05-R016 |
| MR-004 — Assign supporting and accent roles after dominant choice | A | partially_implemented | derive-accent-allocation, evaluate-accent-allocation | B01-R012 |
| MR-005 — Restrict strong chroma to controlled accent areas when appropriate | B | advisory_only | energetic-guidance | B01-R013, B07-R021 |
| MR-006 — Allocate and revise visible surface proportions | A | partially_implemented | select-accent-allocation, surface-proportions | B01-R015, B03-R009, B03-R010 |
| MR-007 — Emphasize selected feature through accent contrast | B | advisory_only | dramatic-guidance | B01-R014, B05-R021 |
| MR-008 — Evaluate warm/cool nuances and undertones | D | not_implemented | None | B03-R006, B05-R008 |
| MR-009 — Consider advancing/receding colour effects, not physical change | A | partially_implemented | derive-spatial-direction, evaluate-spatial-direction, deeper-room, shorter-room | B01-R026, B01-R027 |
| MR-010 — Record CCT and colour rendering independently | B | advisory_only | rendering-data-action, rendering-independent | B06-R024, B06-R025 |
| MR-011 — Test real finishes under intended lighting and context | B | advisory_only | sample-context | B01-R029, B04-R020, B06-R040, B07-R028, B07-R034, B10-R017, B12-R028 |
| MR-012 — Investigate direct sunlight glare and suitable shading | B | advisory_only | sun-shading, direct-glare | B01-R032, B02-R018, B07-R006, B07-R029 |
| MR-013 — Address reflected glare through finish and viewing/light geometry | B | advisory_only | reflected-glare, dark-gloss, washable-wall-glare-tradeoff | B02-R025, B06-R022, B07-R022, B07-R023, B07-R030 |
| MR-014 — Assess actual visual needs and illumination without age assumptions | C | partially_implemented | visual-detail-review, ask-visual_review | B01-R034, B02-R014, B06-R004 |
| MR-015 — Review adaptation at abrupt changes in brightness | B | advisory_only | adaptation-transition-review | None; family validation still pending |
| MR-016 — Preserve required boundary visibility before aesthetic blending | B | advisory_only | boundary-first | B01-R016, B05-R006, B06-R013 |
| MR-017 — Evaluate colour together with substrate, finish and texture | A | partially_implemented | select-material-adjacency-review, material-review-action, retained-timber | B01-R035, B01-R037, B02-R003, B10-R007, B10-R008 |
| MR-018 — Review representative larger swatches in context | B | advisory_only | large-samples | B07-R020, B09-R015 |
| MR-019 — Evaluate adjacent colours and backgrounds | A | partially_implemented | select-material-adjacency-review, material-review-action | B04-R001, B04-R002, B04-R004, B05-R011, B07-R031, B09-R005, B09-R006 |
| MR-020 — Assess fine patterns at representative viewing distance | B | advisory_only | fine-pattern, distance-review | None; family validation still pending |
| MR-021 — Reject or revise essential-constraint violations and explain | A | partially_implemented | essential-failure-support, safety-failure-support, essential-spatial-requirement | B03-R016 |
| MR-022 — Generate feasible alternatives before selection | B | partially_implemented | select-champion | B08-R007 |
| MR-023 — Evaluate both daylight and electric lighting scenes | B | advisory_only | two-scenes | B02-R017, B07-R026 |
| MR-024 — Assess distribution, window geometry and deep-room daylight | B | advisory_only | deep-room, uneven-daylight | B02-R016, B06-R030, B07-R009, B07-R010 |
| MR-025 — Review tinted glazing under actual transmitted light | B | advisory_only | tinted-glazing | B06-R033 |
| MR-026 — Review dark or low-reflectance surfaces and lighting | A | partially_implemented | dim-light-review, observe-limited-daylight, derive-brightness-support, select-light-surface-strategy | B07-R016, B09-R003 |
| MR-027 — Assess ceiling reflection and obstructions | E | not_implemented | None | B06-R015, B07-R017 |
| MR-028 — Test potential metamerism under relevant illuminants | B | advisory_only | metamerism-review | None; family validation still pending |
| MR-029 — Record measurement conditions for meaningful comparison | E | not_implemented | None | B09-R002, B10-R001, B10-R002, B10-R005 |
| MR-030 — Use common-reference colour distance with appropriate metric | B | advisory_only | difference-not-harmony | B09-R017, B09-R023, B10-R004 |
| MR-031 — Do not infer exact material spectra or finish from digital colours | B | advisory_only | screen-limit | B09-R019, B09-R027, B10-R013, B10-R016, B12-R007 |
| MR-032 — Model directional reflection only with appropriate optical data | E | not_implemented | None | B08-R001, B10-R010, B10-R012 |
| MR-033 — Avoid unsupported physiological or thermal colour claims | F | not_implemented | None | B01-R006, B07-R032 |
| MR-034 — Limit distraction during demanding concentration tasks | A | partially_implemented | task-focus, derive-task-restraint, select-restrained-base, evaluate-task-field | B01-R046, B01-R051, B02-R007 |
| MR-035 — Introduce controlled variation for monotonous work | F | not_implemented | None | B01-R048, B06-R006 |
| MR-036 — Consider task-background brightness balance | E | not_implemented | None | B01-R033, B01-R042, B08-R002 |
| MR-037 — Identify common preferences and allow personal zones | C | not_implemented | None | B01-R003 |
| MR-038 — Analyse shared user requirements rather than designer taste | C | not_implemented | None | B01-R004 |
| MR-039 — Prefer subtle stimulation over intense large-area colour | D | not_implemented | None | B01-R005 |
| MR-040 — Reduce pattern complexity or saturation | D | not_implemented | None | B01-R007 |
| MR-041 — Introduce controlled variation or texture | D | not_implemented | None | B01-R008 |
| MR-042 — Use more restrained colour treatment | D | not_implemented | None | B01-R009 |
| MR-043 — Consider stronger contrasts subject to visual comfort | D | not_implemented | None | B01-R010 |
| MR-044 — Choose a dominant colour that establishes atmosphere without excessive stimulation | D | not_implemented | None | B01-R011 |
| MR-045 — Prefer ceiling lighter than adjacent walls | B | partially_implemented | ceiling-higher-fit, ceiling-higher, opposite-goals | None; family validation still pending |
| MR-046 — Consider a darker ceiling relative to walls | B | partially_implemented | ceiling-lower-fit, ceiling-lower, opposite-goals | None; family validation still pending |
| MR-047 — Consider pale cool side walls; assess all surfaces together | A | partially_implemented | derive-spatial-direction, evaluate-spatial-direction, wider-room | None; family validation still pending |
| MR-048 — Consider warmer advancing side walls | A | partially_implemented | derive-spatial-direction, evaluate-spatial-direction, narrower-room | None; family validation still pending |
| MR-049 — Consider ceiling lighter than walls and floor darker than walls | B | partially_implemented | grounded-balance-fit, grounded-room | None; family validation still pending |
| MR-050 — Reconsider floor brightness and material | D | not_implemented | None | B01-R024 |
| MR-051 — Consider higher relative lightness; compare surrounding surfaces | D | not_implemented | None | B01-R025 |
| MR-052 — Review luminaire position and glare protection | F | not_implemented | None | B01-R030 |
| MR-053 — Consider finish that preserves its visible character | E | not_implemented | None | B01-R036 |
| MR-054 — Review safety and environmental suitability | E | not_implemented | None | B01-R038, B12-R012 |
| MR-055 — Differentiate zones using consistent visual cues | G | not_implemented | None | B01-R039 |
| MR-056 — Preserve visibility and do not dilute safety-colour meaning; verify applicable current standards | E | not_implemented | None | B01-R040 |
| MR-057 — Balance warm bright nuances and cooler contrasts, avoid distracting patterns | G | not_implemented | None | B01-R041 |
| MR-058 — Aim for calming and refreshing impression distinct from classrooms | G | not_implemented | None | B01-R043 |
| MR-059 — Aim for dynamic activity and perceived ease, balance thermal impressions | G | not_implemented | None | B01-R044 |
| MR-060 — Coordinate varied lighting and tactile materials without excessive visual disturbance | F | not_implemented | None | B01-R045 |
| MR-061 — Assess historical reflectance reference ranges: ceiling 70–85%, walls 50–65%, floor 20–40%, work surfaces 20–50%; matt to silk matt | B | advisory_only | computer-lrv | None; family validation still pending |
| MR-062 — Consider cool blue/blue-green nuances for perceived compensation; correct heat physically | B | advisory_only | thermal-hot | None; family validation still pending |
| MR-063 — Consider warm orange-red or brown nuances for perceived compensation; correct cold physically | B | advisory_only | thermal-cold | None; family validation still pending |
| MR-064 — Consider a visually engaging ceiling lighter than walls | G | not_implemented | None | B01-R052 |
| MR-065 — Avoid saturated reflecting surfaces and assess colour rendering | G | not_implemented | None | B01-R053 |
| MR-066 — Use balanced warm/cool nuances; avoid dominant pure saturated signal hues and clinical monotony | G | not_implemented | None | B01-R054 |
| MR-067 — Consider subtle sensory stimulation, natural materials and connection to nature | G | not_implemented | None | B01-R055 |
| MR-068 — Avoid large distracting stair patterns and distinguish step boundaries | E | not_implemented | None | B01-R056 |
| MR-069 — Prefer matt glare-free appearance; independently assess slip resistance | E | not_implemented | None | B01-R057, B12-R015 |
| MR-070 — Increase meaningful figure-ground distinction and differentiate functional areas | E | not_implemented | None | B01-R058 |
| MR-071 — Consider moderately stronger colour accents | G | not_implemented | None | B01-R059 |
| MR-072 — Choose restrained colour nuances and materials | F | not_implemented | None | B01-R060 |
| MR-073 — Consider sea-associated cool nuances, based on client preference | G | not_implemented | None | B01-R061 |
| MR-074 — Consider warm red/orange/yellow or fresh greens; test food and skin appearance | E | not_implemented | None | B01-R062 |
| MR-075 — Consider blue-green accents and complementary contrasts | E | not_implemented | None | B01-R063 |
| MR-076 — Consider differentiated lighting around tables and accent lighting | F | not_implemented | None | B01-R064 |
| MR-077 — Assess occupant wishes, room use and relationships between rooms rather than generic style prescription | C | not_implemented | None | B01-R065 |
| MR-078 — Use seven-point semantic differential to record existing and desired impressions | G | not_implemented | None | B01-R066 |
| MR-079 — Prepare surface/material schedule and seek user acceptance before finalization | F | not_implemented | None | B01-R068 |
| MR-080 — Offer visual references or a sketch-based preference exercise | C | not_implemented | None | B02-R001 |
| MR-081 — Investigate local material character, light, climate and cultural history | C | not_implemented | None | B02-R002 |
| MR-082 — Consider richer colour and texture combinations, subject to visual comfort and user feedback | F | not_implemented | None | B02-R004 |
| MR-083 — Ask what meaning the designer and occupants want to convey | C | not_implemented | None | B02-R005 |
| MR-084 — Evaluate separate palettes for each zone | G | not_implemented | None | B02-R006 |
| MR-085 — Consider a restrained architectural base with flexible personal accents | F | not_implemented | None | B02-R008 |
| MR-086 — Translate organizational values into a coherent design rather than relying on literal symbols alone | C | not_implemented | None | B02-R009 |
| MR-087 — Elicit essential, valuable and optional requirements | A | partially_implemented | mood-priority-unresolved, ask-composition_priority, ask-spatial_priority, ask-mood_priority, essential-spatial-requirement | None; family validation still pending |
| MR-088 — Compare their relative importance and explain the chosen trade-off | A | partially_implemented | task-mood-tradeoff, ask-opposing-goal-revision, opposite-goals | None; family validation still pending |
| MR-089 — Record daylight variation by time, season and context | E | not_implemented | None | B02-R015 |
| MR-090 — Assess task size, illumination and contrast together | B | advisory_only | visual-detail-review | None; family validation still pending |
| MR-091 — Preserve access and view where compatible with comfort and task performance | E | not_implemented | None | B02-R020 |
| MR-092 — Consider visually distinguishable fixture and background colours | E | not_implemented | None | B02-R022 |
| MR-093 — Introduce appropriate contrast and check on-site visibility | E | not_implemented | None | B02-R023 |
| MR-094 — Flag transition for visibility and safety review | E | not_implemented | None | B02-R024 |
| MR-095 — Review surface reflectance and lighting distribution before indiscriminately reducing daylight | E | not_implemented | None | B02-R026 |
| MR-096 — Consider contrasting switch plates | B | advisory_only | controls-visibility-review | None; family validation still pending |
| MR-097 — Consider contrast and low-reflection finish; flag professional safety review | E | not_implemented | None | B02-R029 |
| MR-098 — Record windows, lighting, floor, walls, furnishings, edges, colour/contrast, obstacles and visit conditions | C | not_implemented | None | B02-R030 |
| MR-099 — Consider a restrained background that highlights them | F | not_implemented | None | B02-R031 |
| MR-100 — Explore meaningful local patterns, art and materials rather than imposing a stock ethnic palette | F | not_implemented | None | B02-R032 |
| MR-101 — Consider palettes with related tone characteristics, without requiring identical hue | D | not_implemented | None | B03-R001 |
| MR-102 — Consider combinations with distinct tonal characteristics | D | not_implemented | None | B03-R002 |
| MR-103 — Select candidates matching the relevant tonal tendency | D | partially_implemented | tone-objective-fit | None; family validation still pending |
| MR-104 — Permit variation in lightness and intensity | D | not_implemented | None | B03-R004 |
| MR-105 — Allow designer-reviewed alternatives rather than rejecting all unconventional combinations | F | not_implemented | None | B03-R005 |
| MR-106 — Evaluate appearance separately for each medium | E | not_implemented | None | B03-R008 |
| MR-107 — Retrieve records of matching palette size; preserve source ID | D | not_implemented | None | B03-R012 |
| MR-108 — Consider it as a candidate subject to other design requirements | D | not_implemented | None | B03-R014 |
| MR-109 — Do not merge nominal identities; compare against a common surround | E | not_implemented | None | B04-R003 |
| MR-110 — Ask for adjacent wall, ceiling, floor or furniture colours as applicable | A | partially_implemented | observe-retained-surface, ask-retained_wall, ask-retained_ceiling, ask-retained_floor, ask-retained_accent, ask-retained_scope | None; family validation still pending |
| MR-111 — Flag possible transient after-image; review viewing sequence if relevant | F | not_implemented | None | B04-R007 |
| MR-112 — Distinguish after-image review from simultaneous adjacency review; avoid changing nominal colour automatically | F | not_implemented | None | B04-R008 |
| MR-113 — Do not treat additive RGB arithmetic as a paint mixing formula; request actual pigment/finish samples | F | not_implemented | None | B04-R009 |
| MR-114 — Use an appropriate additive-light model if sufficient data exist, rather than a pigment model | F | not_implemented | None | B04-R010 |
| MR-115 — Consider an intermediate-looking colour and overlap geometry; compare visual alternatives | F | not_implemented | None | B04-R011 |
| MR-116 — Reassess balance against both parents, rather than assuming a numerical midpoint | F | not_implemented | None | B04-R012 |
| MR-117 — Explore intermediate colours and softer perceived boundaries where function permits | F | not_implemented | None | B04-R013 |
| MR-118 — Compare stronger boundaries and alternative colour placement | F | not_implemented | None | B04-R014 |
| MR-119 — Re-evaluate the entire pattern appearance before acceptance | F | not_implemented | None | B04-R016 |
| MR-120 — Compare arrangements of overlapping forms and intermediate colour boundaries; label effect perceptual | F | not_implemented | None | B04-R018 |
| MR-121 — Consider a restricted neutral value range; maintain task contrast | D | not_implemented | None | B05-R001 |
| MR-122 — Consider monochromatic hues with value/intensity variation | D | partially_implemented | colour-relationship-fit | None; family validation still pending |
| MR-123 — Consider analogous families | D | partially_implemented | colour-relationship-fit | None; family validation still pending |
| MR-124 — Consider complementary pairs with sufficient contrast | D | partially_implemented | colour-relationship-fit | None; family validation still pending |
| MR-125 — Consider softened or deeper complementary nuances | A | partially_implemented | calm-complementary-allocation, calm-accent-strategy, evaluate-calm-complement | None; family validation still pending |
| MR-126 — Treat emotional associations as separate candidates | F | not_implemented | None | B05-R007 |
| MR-127 — Consider a smaller range of relative lightness | D | not_implemented | None | B05-R009 |
| MR-128 — Review suitability of palette for their needs and preferences | C | not_implemented | None | B05-R018 |
| MR-129 — Consider compatible options within the same mood; reassess whole palette | D | not_implemented | None | B05-R019 |
| MR-130 — Do not impose a universal count; choose according to design objective | D | not_implemented | None | B05-R020 |
| MR-131 — Compare samples against a neutral grey background, then actual surroundings | E | not_implemented | None | B05-R022 |
| MR-132 — Consider deeper wine/burgundy nuances | F | not_implemented | None | B05-R024 |
| MR-133 — Consider muted pink or mauve; confirm occupant preference | F | not_implemented | None | B05-R025 |
| MR-134 — Consider peach, apricot, coral or softer orange nuances | F | not_implemented | None | B05-R026 |
| MR-135 — Consider pale warm yellow; more vivid yellow for localized impact | F | not_implemented | None | B05-R027 |
| MR-136 — Consider tan, clay, brown or terracotta; assess actual materials | F | not_implemented | None | B05-R028 |
| MR-137 — Consider subdued blue; distinguish navy from bright/electric blue | F | not_implemented | None | B05-R029 |
| MR-138 — Consider mint, foliage green or blue-green; verify nuance | F | not_implemented | None | B05-R030 |
| MR-139 — Consider blue-leaning or deep purple as context-dependent options | F | not_implemented | None | B05-R031 |
| MR-140 — Consider beige, grey, taupe; distinguish warm and cool undertones | F | not_implemented | None | B05-R032 |
| MR-141 — Consider warming contrast or tinted whites where suitable | F | not_implemented | None | B05-R033 |
| MR-142 — Consider relief through other colours and review light/contrast | F | not_implemented | None | B05-R034 |
| MR-143 — Retrieve candidate palette characteristics; do not guarantee emotional effect | B | partially_implemented | mood-quiet, mood-earthy, mood-drama, mood-energy | None; family validation still pending |
| MR-144 — Consider brand colours and differentiation as soft constraints; maintain function | C | not_implemented | None | B05-R036 |
| MR-145 — Identify surfaces and objects to illuminate before selecting luminaires | C | not_implemented | None | B06-R001 |
| MR-146 — Assess surface luminance and surroundings, not just incident lux | E | not_implemented | None | B06-R002 |
| MR-147 — Consider balanced ambient lighting with restrained focal contrast | F | not_implemented | None | B06-R007 |
| MR-148 — Consider focal illumination relative to ambient | F | not_implemented | None | B06-R008 |
| MR-149 — Consider controlled sparkle; screen for glare | F | not_implemented | None | B06-R009 |
| MR-150 — Evaluate perimeter and vertical surface illumination | B | advisory_only | spatial-perimeter-lighting | None; family validation still pending |
| MR-151 — Support facial clarity with appropriate general illumination | F | not_implemented | None | B06-R011 |
| MR-152 — Consider selective nonuniform lighting while retaining safe visibility | F | not_implemented | None | B06-R012 |
| MR-153 — Review interreflection, surface distribution and focal light | E | not_implemented | None | B06-R016, B12-R009 |
| MR-154 — Consider grazing light | E | not_implemented | None | B06-R017 |
| MR-155 — Consider diffuse frontal wash rather than grazing | B | advisory_only | diffuse-wall-imperfections | None; family validation still pending |
| MR-156 — Consider diffuse fill to soften excessive shadows | E | not_implemented | None | B06-R019 |
| MR-157 — Investigate direction, luminance, area and position, not wattage alone | E | not_implemented | None | B06-R020 |
| MR-158 — Flag possible colour distortion; test alternative sources | E | not_implemented | None | B06-R023 |
| MR-159 — Request source data; compare samples under spectrally distinct lights | C | not_implemented | None | B06-R027 |
| MR-160 — Consider warm white with suitable light distribution and quantity | F | not_implemented | None | B06-R028 |
| MR-161 — Consider neutral/cooler white as candidate and verify task visibility | F | not_implemented | None | B06-R029 |
| MR-162 — Check colour consistency and sample appearance | E | not_implemented | None | B06-R034 |
| MR-163 — Consider suitable wallwash/perimeter lighting | E | not_implemented | None | B06-R035 |
| MR-164 — Consider task-ambient lighting with adequate local illuminance | B | advisory_only | fixed-task-lighting | None; family validation still pending |
| MR-165 — Consider flexible or general-ambient distribution | B | advisory_only | flexible-task-lighting | None; family validation still pending |
| MR-166 — Flag review of efficiency, brightness and glare; do not automatically reject | B | advisory_only | computer-lrv | B06-R038 |
| MR-167 — Request measurement or photometric calculation before compliance claim | E | not_implemented | None | B06-R039 |
| MR-168 — distinguish direct sun from diffuse sky | C | not_implemented | None | B07-R001 |
| MR-169 — ask for site and occupancy period before predicting solar exposure | B | advisory_only | east-west-inquiry | None; family validation still pending |
| MR-170 — assess local obstruction by affected room/window | B | advisory_only | exterior-obstruction-review | None; family validation still pending |
| MR-171 — assess reflected daylight contribution and potential glare | B | advisory_only | bright-exterior-reflection | None; family validation still pending |
| MR-172 — flag possible spectral colour bias and inspect samples in situ | A | partially_implemented | exterior-colour-cast, exterior-context-review, exterior-review-action | None; family validation still pending |
| MR-173 — do not apply European seasonal north/south assumptions; use local sun-path evidence | B | advisory_only | local-sun | None; family validation still pending |
| MR-174 — flag uneven distribution for review | D | not_implemented | None | B07-R011 |
| MR-175 — require matched indoor/outdoor horizontal illuminance under diffuse sky | D | partially_implemented | validated-daylight-factor | None; family validation still pending |
| MR-176 — do not label simple illuminance ratio a standard diffuse DF | D | partially_implemented | unvalidated-light-ratio | None; family validation still pending |
| MR-177 — assess width/height, wall reflectance and obstructions | B | advisory_only | courtyard-light-path | None; family validation still pending |
| MR-178 — investigate ground-reflected daylight and clerestory opportunities | E | not_implemented | None | B07-R015 |
| MR-179 — consider rearrangement before changing palette | B | advisory_only | furniture-daylight-path | None; family validation still pending |
| MR-180 — flag possible colour cast; consider less saturated dominant finish | D | not_implemented | None | B07-R019 |
| MR-181 — consider light matte reveals and contrast grading; assess secondary glare | E | not_implemented | None | B07-R024 |
| MR-182 — Match geometry, colour, reflectivity, texture and transmittance of real finishes and furnishings | E | not_implemented | None | B08-R003 |
| MR-183 — Block apertures and check for unintended light transmission or leaks before interpreting measurements | E | not_implemented | None | B08-R004 |
| MR-184 — Use representative actual glazing when assessing transmitted light; otherwise disclose model limitations | E | not_implemented | None | B08-R005 |
| MR-185 — Record sky conditions and monitor changing sky luminance during measurement | E | not_implemented | None | B08-R006 |
| MR-186 — Choose model detail and scale to suit solar access, room performance or aperture-level question; use full mock-up if necessary | E | not_implemented | None | B08-R008 |
| MR-187 — Distinguish chroma from colorfulness and illumination | F | not_implemented | None | B09-R004 |
| MR-188 — Flag possible crispening of their difference | E | not_implemented | None | B09-R007 |
| MR-189 — Flag possible hue shift; avoid assuming invariant hue | E | not_implemented | None | B09-R009 |
| MR-190 — Recheck hue; purity changes may shift perceived hue | E | not_implemented | None | B09-R010 |
| MR-191 — Do not assume equal perceived brightness | E | not_implemented | None | B09-R011 |
| MR-192 — Check colorfulness in both scenes (Hunt effect) | E | not_implemented | None | B09-R012 |
| MR-193 — Check perceived light-dark contrast (Stevens effect) | E | not_implemented | None | B09-R013 |
| MR-194 — Ask for data before making quantitative appearance estimates | C | not_implemented | None | B09-R016 |
| MR-195 — Do not interpret it as harmony or accessibility compliance | B | advisory_only | difference-not-harmony | None; family validation still pending |
| MR-196 — Allow observer variability; request occupant validation | E | not_implemented | None | B09-R021 |
| MR-197 — Require visibility review, not standard photopic appearance modelling | E | not_implemented | None | B09-R022 |
| MR-198 — Consider CAT02 with explicit reference white assumptions | E | not_implemented | None | B09-R024 |
| MR-199 — Consider CIECAM02 for its defined viewing conditions | E | not_implemented | None | B09-R025 |
| MR-200 — Do not report precise CIECAM02 predictions; use qualitative checks | F | not_implemented | None | B09-R026 |
| MR-201 — Submit it as a derived fact to the rule engine, not a final design decision | F | not_implemented | None | B09-R028 |
| MR-202 — request application-specific acceptability threshold or expert assessment | E | not_implemented | None | B10-R006 |
| MR-203 — store colour, texture, gloss and translucency separately | E | not_implemented | None | B10-R009 |
| MR-204 — assess its translucency with representative thickness and lighting | E | not_implemented | None | B10-R011 |
| MR-205 — specify encoding and reference space | B | advisory_only | screen-limit | None; family validation still pending |
| MR-206 — flag or map preview colours without altering physical colour specification | E | not_implemented | None | B10-R015 |
| MR-207 — keep subjective preference separate from numerical colour accuracy | F | not_implemented | None | B10-R018 |
| MR-208 — consider a material-led palette | B | advisory_only | material-led-theme | B11-R001 |
| MR-209 — include timber colour as a fixed palette anchor | E | not_implemented | None | B11-R002 |
| MR-210 — include actual stone appearance as fixed material | E | not_implemented | None | B11-R003 |
| MR-211 — coordinate proposed finishes with its actual hue and texture | E | not_implemented | None | B11-R004 |
| MR-212 — include courtyard finishes and vegetation in visual context | B | advisory_only | courtyard-context | None; family validation still pending |
| MR-213 — consider water appearance as a variable visual accent | E | not_implemented | None | B11-R006 |
| MR-214 — evaluate preservation of existing light-dark material contrast | D | not_implemented | None | B11-R007 |
| MR-215 — assess palette continuity across visible zones | E | not_implemented | None | B11-R009 |
| MR-216 — consider locally sourced materials with actual sample review | E | not_implemented | None | B11-R010 |
| MR-217 — consider restrained primary-colour accents | B | advisory_only | expressive-theme | None; family validation still pending |
| MR-218 — consider localized contrasting reveals subject to context | F | not_implemented | None | B11-R012 |
| MR-219 — consider common base palette plus differentiated accents | F | not_implemented | None | B11-R013 |
| MR-220 — evaluate samples under shaded and exposed daylight | E | not_implemented | None | B11-R014 |
| MR-221 — do not assign exact historic colours | F | not_implemented | None | B11-R015 |
| MR-222 — Consider flat or matte finish; confirm required washability. | B | advisory_only | uneven-substrate, low-contact-finish | None; family validation still pending |
| MR-223 — Consider eggshell; verify product performance. | B | advisory_only | moderate-cleaning | None; family validation still pending |
| MR-224 — Consider satin or semigloss; assess glare, surface defects and touch-up limitations. | E | not_implemented | None | B12-R003 |
| MR-225 — Verify compatible primer, undercoat and topcoat and substrate preparation. | E | not_implemented | None | B12-R005 |
| MR-226 — Flag preparation or repair before finish specification. | B | advisory_only | substrate-repair | None; family validation still pending |
| MR-227 — Check manufacturer abrasion, stain and cleaning resistance for expected use. | B | partially_implemented | ask-floor_wear_suitability, floor-wear-check, washable-wall-glare-tradeoff, frequent-cleaning | None; family validation still pending |
| MR-228 — Check resistance of product, substrate and installation system to expected exposure. | B | advisory_only | wet-assembly | None; family validation still pending |
| MR-229 — Flag professional and local-code verification; do not claim compliance. | B | advisory_only | scope-referral | B12-R014 |
| MR-230 — Check tile suitability and abrasion/wear rating for intended use; verify current product data. | B | advisory_only | tile-wear | None; family validation still pending |
| MR-231 — Do not assume floor suitability; verify load, wear and slip performance. | E | not_implemented | None | B12-R017 |
| MR-232 — Review stone porosity, sealing and reapplication needs; compare alternatives. | B | advisory_only | stone-maintenance | None; family validation still pending |
| MR-233 — Verify moisture suitability and acclimation requirements before installation. | B | advisory_only | humid-timber | None; family validation still pending |
| MR-234 — Check whether proposed coating tends to amber or yellow; compare actual coated samples. | B | advisory_only | coating-yellowing | None; family validation still pending |
| MR-235 — Check product lightfastness; consider suitable polyester options and verify actual fabric rating. | B | partially_implemented | ask-textile_lightfastness, sun-textile | None; family validation still pending |
| MR-236 — Review moisture sensitivity and avoid wet-area leather tiles. | B | advisory_only | wet-leather | None; family validation still pending |
| MR-237 — Compare life-cycle costs of feasible finish options, including installation, maintenance and replacement. | B | advisory_only | budget-review | None; family validation still pending |
| MR-238 — Consider acoustically suitable ceiling alternatives and assess their light reflectance separately. | B | advisory_only | acoustic-independent | None; family validation still pending |
| MR-239 — Consider reduction and reuse before replacement; coordinate new colours with retained finishes. | B | advisory_only | reuse-first | None; family validation still pending |
| MR-240 — Consider hard nonabsorbent finishes compatible with wet-area assembly; verify applicable local requirements. | B | advisory_only | bath-finish | None; family validation still pending |

## Per-family rationale and evidence

### MR-001 — Personal preferences override generic mood/style heuristics

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B01-R001 (B01, 19–21, 28–29); B02-R034 (B02, 214–215, 220–221); B05-R013 (B05, 14–16); B07-R033 (B07, pp. 243–244,423); B11-R016 (B11, 4–5, 12, 16).

Inputs/outputs: personal-exclusion: input, phase

Tests: tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-002 — Verify individual and cultural colour meanings

Useful conditional elicitation, but defer additional interview branches until their downstream decisions and scope are specified. Existing preference/room questions overlap only partly; no new implementation credit.

References: B01-R002 (B01, 21, 28); B02-R033 (B02, 438–440; 15); B05-R014 (B05, 16); B05-R015 (B05, 16).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-003 — Ask for missing design objectives

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B01-R067 (B01, 77–81); B05-R016 (B05, 62).

Inputs/outputs: ask-colour_relationship: input, phase; ask-daylight_obstruction: input, phase; ask-window_arrangement: input, phase; ask-exterior_reflection: input, phase; ask-task_location: input, phase; ask-room_type: input, phase; ask-activity: input, phase; ask-spatial_goal: input, phase; ask-daylight_level: input, phase; ask-theme: input, phase; ask-mood: input, phase; ask-retained_material: input, phase; ask-excluded_family: input, phase; ask-glare: input, phase; ask-critical_boundary: input, phase; ask-occupancy_period: input, phase; ask-local_safety_status: input, phase; ask-spatial_priority: input, phase; ask-mood_priority: input, phase; ask-exclusion_scope: input, phase; ask-moisture_exposure: input, phase; ask-cleaning_frequency: input, phase; ask-substrate_condition: input, phase; ask-slip_suitability: input, phase; ask-moisture_suitability: input, phase; ask-boundary_visibility: input, phase; ask-finish_washability: input, phase; ask-window_orientation: input, phase; ask-direct_sun: input, phase; ask-shading: input, phase; ask-cct_k: input, phase; ask-cri_ra: input, phase; ask-courtyard_visible: input, phase; ask-acoustic_suitability: input, phase; ask-retained_wall: input, phase; ask-retained_ceiling: input, phase; ask-retained_floor: input, phase; ask-retained_accent: input, phase; explicit-uncertainty: input, phase

Tests: tests/test_acceptance.py, tests/test_engine.py, tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires, tests/test_knowledge_completion.py::test_merged_source_links_have_firing_witnesses, tests/test_production_coverage.py, tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-004 — Assign supporting and accent roles after dominant choice

Extended only the explicit branches listed below. Intermediate observations/requirements/strategies, inquiry or evaluation now have native witnesses. Deferred branches and physical validation remain open.

References: B01-R012 (B01, 72); B05-R017 (B05, 62).

Inputs/outputs: derive-accent-allocation: input, phase; evaluate-accent-allocation: design-strategy, phase, swatch

Tests: tests/test_production_coverage.py, tests/test_upgrade.py Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-005 — Restrict strong chroma to controlled accent areas when appropriate

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B01-R013 (B01, 72); B05-R023 (B05, 20–22); B07-R021 (B07, Adaptation of pp. 240,247–248; not a mandatory area ratio).

Inputs/outputs: energetic-guidance: input, phase

Tests: tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-006 — Allocate and revise visible surface proportions

Extended only the explicit branches listed below. Intermediate observations/requirements/strategies, inquiry or evaluation now have native witnesses. Deferred branches and physical validation remain open.

References: B01-R015 (B01, 72); B03-R009 (B03, 23–24); B03-R010 (B03, 23–24); B03-R013 (B03, 23–24).

Inputs/outputs: select-accent-allocation: design-requirement, phase; surface-proportions: input, phase

Tests: tests/test_production_coverage.py, tests/test_rules.py::test_rule_witness, tests/test_upgrade.py Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-007 — Emphasize selected feature through accent contrast

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B01-R014 (B01, 72, 75); B05-R021 (B05, 9); B05-R010 (B05, 11).

Inputs/outputs: dramatic-guidance: input, phase

Tests: tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-008 — Evaluate warm/cool nuances and undertones

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

References: B03-R006 (B03, 22); B05-R008 (B05, 12).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-009 — Consider advancing/receding colour effects, not physical change

Extended only the explicit branches listed below. Intermediate observations/requirements/strategies, inquiry or evaluation now have native witnesses. Deferred branches and physical validation remain open.

References: B01-R021 (B01, 67–68); B01-R022 (B01, 67–68); B01-R026 (B01, 73); B01-R027 (B01, 73); B05-R012 (B05, 17).

Inputs/outputs: derive-spatial-direction: input, phase; evaluate-spatial-direction: design-strategy, input, parameter, phase, swatch; deeper-room: input, phase; shorter-room: input, phase

Tests: tests/test_production_coverage.py, tests/test_rules.py::test_rule_witness, tests/test_upgrade.py Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-010 — Record CCT and colour rendering independently

Extended only the explicit branches listed below. Intermediate observations/requirements/strategies, inquiry or evaluation now have native witnesses. Deferred branches and physical validation remain open.

References: B01-R028 (B01, 43–44); B06-R024 (B06, 58–59); B06-R025 (B06, 59).

Inputs/outputs: rendering-data-action: input, phase; rendering-independent: input, phase

Tests: tests/test_production_coverage.py, tests/test_rules.py::test_rule_witness, tests/test_upgrade.py Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-011 — Test real finishes under intended lighting and context

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B01-R029 (B01, 43); B03-R015 (B03, 22–24; scan limitation); B04-R020 (B04, 2–10; B01 lighting/material); B06-R040 (B06, 247); B07-R028 (B07, pp. 236–242); B07-R034 (B07, pp. 148,188,240–242; implementation safeguard); B10-R017 (B10, 6.4–6.6, 10, 14–15); B12-R028 (B12, Ch 11, PDF pp. 297–298, 308–310; proposed validation application).

Inputs/outputs: sample-context: input, phase

Tests: tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-012 — Investigate direct sunlight glare and suitable shading

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B01-R032 (B01, 47); B02-R018 (B02, 311, 314); B06-R032 (B06, 79–83); B07-R006 (B07, Low-angle sunlight is difficult to shade; pp. 111–113); B07-R029 (B07, pp. 205, section 7.2).

Inputs/outputs: sun-shading: input, phase; direct-glare: input, phase

Tests: tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-013 — Address reflected glare through finish and viewing/light geometry

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B01-R031 (B01, 46–47); B02-R025 (B02, 337, 342); B06-R021 (B06, 53); B06-R022 (B06, 213–214); B07-R022 (B07, Figure 6.4, p. 216); B07-R023 (B07, pp. 410–413); B07-R030 (B07, pp. 410–415); B12-R004 (B12, Ch 11, PDF p. 297, Table 11.1; B06/B08 for glare context).

Inputs/outputs: reflected-glare: input, phase; dark-gloss: input, phase; washable-wall-glare-tradeoff: input, phase

Tests: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires, tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-014 — Assess actual visual needs and illumination without age assumptions

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Ask about actual functional difficulty, then require scoped review evidence rather than inferring needs from demographics. Complex cases still require qualified review.

References: B01-R034 (B01, 71, 132); B02-R014 (B02, 214, 216–219); B02-R021 (B02, 336–339); B06-R004 (B06, 19–21).

Inputs/outputs: visual-detail-review: input, phase; ask-visual_review: input, phase

Tests: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-015 — Review adaptation at abrupt changes in brightness

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Implement a scoped practical recommendation from an explicit observation. Qualify appearance claims and preserve alternative treatments; do not add aesthetic votes for advisory text.

References: B02-R027 (B02, 339, 342); B06-R003 (B06, 12, 19–21); B09-R014 (B09, 134–135, 146–165).

Inputs/outputs: adaptation-transition-review: input, phase

Tests: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-016 — Preserve required boundary visibility before aesthetic blending

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B01-R016 (B01, 72, 75); B04-R019 (B04, 7–8; B02 accessibility); B05-R006 (B05, 13); B06-R013 (B06, 33).

Inputs/outputs: boundary-first: input, phase

Tests: tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-017 — Evaluate colour together with substrate, finish and texture

Extended only the explicit branches listed below. Intermediate observations/requirements/strategies, inquiry or evaluation now have native witnesses. Deferred branches and physical validation remain open.

References: B01-R035 (B01, 50, 55); B01-R037 (B01, 50, 55); B02-R003 (B02, 98–101); B03-R007 (B03, 22–23); B10-R007 (B10, 2.15, 14.1); B10-R008 (B10, 2.15); B12-R019 (B12, Ch 7, PDF pp. 184–185; solid wood properties section).

Inputs/outputs: select-material-adjacency-review: design-requirement, input, phase; material-review-action: design-strategy, phase; retained-timber: input, phase

Tests: tests/test_production_coverage.py, tests/test_rules.py::test_rule_witness, tests/test_upgrade.py Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-018 — Review representative larger swatches in context

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B03-R011 (B03, 23–24); B07-R020 (B07, Area changes perceived strength; pp. 240,244–246); B09-R015 (B09, Introduction xxi, 134–139).

Inputs/outputs: large-samples: input, phase

Tests: tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-019 — Evaluate adjacent colours and backgrounds

Extended only the explicit branches listed below. Intermediate observations/requirements/strategies, inquiry or evaluation now have native witnesses. Deferred branches and physical validation remain open.

References: B04-R001 (B04, 9–10); B04-R002 (B04, 2, 9–10); B04-R004 (B04, 2, 9–10); B04-R005 (B04, 9–10); B05-R011 (B05, 12); B07-R031 (B07, pp. 225–226,244–248); B09-R005 (B09, 113–114); B09-R006 (B09, 113).

Inputs/outputs: select-material-adjacency-review: design-requirement, input, phase; material-review-action: design-strategy, phase

Tests: tests/test_production_coverage.py, tests/test_upgrade.py Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-020 — Assess fine patterns at representative viewing distance

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B04-R015 (B04, 8); B04-R017 (B04, 8); B09-R008 (B09, 115).

Inputs/outputs: fine-pattern: input, phase; distance-review: input, phase

Tests: tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-021 — Reject or revise essential-constraint violations and explain

Extended only the explicit branches listed below. Intermediate observations/requirements/strategies, inquiry or evaluation now have native witnesses. Deferred branches and physical validation remain open.

References: B02-R011 (B02, 215, 220–221); B03-R016 (B03, 18–24; B02 prioritization); B12-R013 (B12, Ch 1, PDF pp. 19–26; proposed hard gate).

Inputs/outputs: essential-failure-support: criterion, phase; safety-failure-support: criterion, phase; essential-spatial-requirement: input, phase

Tests: tests/test_acceptance.py, tests/test_production_coverage.py, tests/test_upgrade.py Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-022 — Generate feasible alternatives before selection

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B02-R010 (B02, 215); B08-R007 (B08, 11, The Morphological Box).

Inputs/outputs: select-champion: candidate, champion, cursor, input, phase, tally

Tests: tests/test_acceptance.py, tests/test_engine.py, tests/test_production_coverage.py Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-023 — Evaluate both daylight and electric lighting scenes

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B02-R017 (B02, 312); B07-R026 (B07, pp. 240–242); B07-R027 (B07, p. 240; design adaptation).

Inputs/outputs: two-scenes: input, phase

Tests: tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-024 — Assess distribution, window geometry and deep-room daylight

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B02-R016 (B02, 312); B06-R030 (B06, 74–75); B06-R031 (B06, 74–78); B07-R008 (B07, Preliminary heuristic, not compliance; pp. 105–106,188); B07-R009 (B07, IRC important away from windows; pp. 143–146,235); B07-R010 (B07, Uniformity improved through distributed openings and reflective finishes; p. 188).

Inputs/outputs: deep-room: input, phase; uneven-daylight: input, phase

Tests: tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-025 — Review tinted glazing under actual transmitted light

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B06-R033 (B06, 83); B07-R025 (B07, Table 6.2, p. 241).

Inputs/outputs: tinted-glazing: input, phase

Tests: tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-026 — Review dark or low-reflectance surfaces and lighting

Extended only the explicit branches listed below. Intermediate observations/requirements/strategies, inquiry or evaluation now have native witnesses. Deferred branches and physical validation remain open.

References: B06-R014 (B06, 43–45); B07-R016 (B07, Refurbishment reflection pathways; section 5.1.4); B11-R008 (B11, 9–15); B09-R003 (B09, 86–87); B12-R008 (B12, Ch 14, PDF p. 416).

Inputs/outputs: dim-light-review: input, phase; observe-limited-daylight: input, phase; derive-brightness-support: contextual-observation, phase; select-light-surface-strategy: design-requirement, phase

Tests: tests/test_production_coverage.py, tests/test_rules.py::test_rule_witness, tests/test_upgrade.py Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-027 — Assess ceiling reflection and obstructions

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B06-R015 (B06, 43–45, 236); B07-R017 (B07, section 5.1.4).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-028 — Test potential metamerism under relevant illuminants

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B06-R026 (B06, 61); B09-R020 (B09, 304–305).

Inputs/outputs: metamerism-review: input, phase

Tests: tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-029 — Record measurement conditions for meaningful comparison

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B09-R002 (B09, 138–139); B10-R001 (B10, 1.5–1.6, 2.4–2.6); B10-R002 (B10, 1.6); B10-R005 (B10, 2.14).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-030 — Use common-reference colour distance with appropriate metric

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B09-R017 (B09, 78–82); B09-R023 (B09, 193–194, 276); B10-R003 (B10, 2.17–2.19); B10-R004 (B10, 2.13).

Inputs/outputs: difference-not-harmony: input, phase

Tests: tests/test_knowledge_completion.py::test_merged_source_links_have_firing_witnesses, tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-031 — Do not infer exact material spectra or finish from digital colours

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B09-R001 (B09, 53–82, 139); B09-R019 (B09, 139, 304–306); B09-R027 (B09, 316–324); B10-R013 (B10, 14.1, 15.2); B10-R016 (B10, 4.5–4.10, 5.3); B12-R007 (B12, Ch 11, PDF pp. 297–298, Fig. 11.2; B09/B10 for digital limitation).

Inputs/outputs: screen-limit: input, phase

Tests: tests/test_knowledge_completion.py::test_merged_source_links_have_firing_witnesses, tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-032 — Model directional reflection only with appropriate optical data

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B08-R001 (B08, 4, Surface Photometry Characterisation / Selection of Appropriate Materials); B10-R010 (B10, 14.2.3, 15.2); B10-R012 (B10, 15.2–15.4).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-033 — Avoid unsupported physiological or thermal colour claims

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B01-R006 (B01, 24); B07-R032 (B07, p. 244; distinguish solar absorption from subjective warmth).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-034 — Limit distraction during demanding concentration tasks

Extended only the explicit branches listed below. Intermediate observations/requirements/strategies, inquiry or evaluation now have native witnesses. Deferred branches and physical validation remain open.

References: B01-R046 (B01, 105); B01-R051 (B01, 108); B02-R007 (B02, 121); B06-R005 (B06, 22–23).

Inputs/outputs: task-focus: input, phase; derive-task-restraint: input, phase; select-restrained-base: design-requirement, phase; evaluate-task-field: design-strategy, parameter, phase, swatch

Tests: tests/test_production_coverage.py, tests/test_rules.py::test_rule_witness, tests/test_upgrade.py Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-035 — Introduce controlled variation for monotonous work

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B01-R048 (B01, 107–108); B06-R006 (B06, 23, 33–35).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-036 — Consider task-background brightness balance

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B01-R033 (B01, 47, 71); B01-R042 (B01, 93); B08-R002 (B08, 2, Visual Comfort Requirements).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-037 — Identify common preferences and allow personal zones

Useful conditional elicitation, but defer additional interview branches until their downstream decisions and scope are specified. Existing preference/room questions overlap only partly; no new implementation credit.

References: B01-R003 (B01, 145–146).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-038 — Analyse shared user requirements rather than designer taste

Useful conditional elicitation, but defer additional interview branches until their downstream decisions and scope are specified. Existing preference/room questions overlap only partly; no new implementation credit.

References: B01-R004 (B01, 70–71).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-039 — Prefer subtle stimulation over intense large-area colour

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

References: B01-R005 (B01, 21, 72–73).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-040 — Reduce pattern complexity or saturation

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

References: B01-R007 (B01, 22–23, 71).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-041 — Introduce controlled variation or texture

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

References: B01-R008 (B01, 23, 71–72).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-042 — Use more restrained colour treatment

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

References: B01-R009 (B01, 72).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-043 — Consider stronger contrasts subject to visual comfort

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

References: B01-R010 (B01, 73).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-044 — Choose a dominant colour that establishes atmosphere without excessive stimulation

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

References: B01-R011 (B01, 72).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-045 — Prefer ceiling lighter than adjacent walls

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B01-R017 (B01, 68, 73).

Inputs/outputs: ceiling-higher-fit: candidate, input, phase, swatch; ceiling-higher: input, phase; opposite-goals: input, phase

Tests: tests/test_acceptance.py, tests/test_engine.py, tests/test_knowledge_completion.py::test_merged_source_links_have_firing_witnesses, tests/test_production_coverage.py, tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-046 — Consider a darker ceiling relative to walls

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B01-R018 (B01, 67, 73).

Inputs/outputs: ceiling-lower-fit: candidate, input, phase, swatch; ceiling-lower: input, phase; opposite-goals: input, phase

Tests: tests/test_acceptance.py, tests/test_engine.py, tests/test_knowledge_completion.py::test_merged_source_links_have_firing_witnesses, tests/test_production_coverage.py, tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-047 — Consider pale cool side walls; assess all surfaces together

Extended only the explicit branches listed below. Intermediate observations/requirements/strategies, inquiry or evaluation now have native witnesses. Deferred branches and physical validation remain open.

References: B01-R019 (B01, 67–68).

Inputs/outputs: derive-spatial-direction: input, phase; evaluate-spatial-direction: design-strategy, input, parameter, phase, swatch; wider-room: input, phase

Tests: tests/test_production_coverage.py, tests/test_rules.py::test_rule_witness, tests/test_upgrade.py Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-048 — Consider warmer advancing side walls

Extended only the explicit branches listed below. Intermediate observations/requirements/strategies, inquiry or evaluation now have native witnesses. Deferred branches and physical validation remain open.

References: B01-R020 (B01, 67–68).

Inputs/outputs: derive-spatial-direction: input, phase; evaluate-spatial-direction: design-strategy, input, parameter, phase, swatch; narrower-room: input, phase

Tests: tests/test_production_coverage.py, tests/test_rules.py::test_rule_witness, tests/test_upgrade.py Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-049 — Consider ceiling lighter than walls and floor darker than walls

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B01-R023 (B01, 73).

Inputs/outputs: grounded-balance-fit: input, phase, swatch; grounded-room: input, phase

Tests: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires, tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-050 — Reconsider floor brightness and material

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

References: B01-R024 (B01, 73).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-051 — Consider higher relative lightness; compare surrounding surfaces

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

References: B01-R025 (B01, 68).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-052 — Review luminaire position and glare protection

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B01-R030 (B01, 46–47).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-053 — Consider finish that preserves its visible character

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B01-R036 (B01, 75).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-054 — Review safety and environmental suitability

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B01-R038 (B01, 75); B12-R012 (B12, Ch 1, PDF p. 27; Ch 2, PDF pp. 32–33; Ch 11, PDF p. 299).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-055 — Differentiate zones using consistent visual cues

Defer: present single-room representation or source/application validation is insufficient for the specialized decision. Do not extrapolate home/office heuristics to clinical, public or multi-zone specifications.

References: B01-R039 (B01, 75, 93).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-056 — Preserve visibility and do not dilute safety-colour meaning; verify applicable current standards

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B01-R040 (B01, 111, 113).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-057 — Balance warm bright nuances and cooler contrasts, avoid distracting patterns

Defer: present single-room representation or source/application validation is insufficient for the specialized decision. Do not extrapolate home/office heuristics to clinical, public or multi-zone specifications.

References: B01-R041 (B01, 93).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-058 — Aim for calming and refreshing impression distinct from classrooms

Defer: present single-room representation or source/application validation is insufficient for the specialized decision. Do not extrapolate home/office heuristics to clinical, public or multi-zone specifications.

References: B01-R043 (B01, 94).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-059 — Aim for dynamic activity and perceived ease, balance thermal impressions

Defer: present single-room representation or source/application validation is insufficient for the specialized decision. Do not extrapolate home/office heuristics to clinical, public or multi-zone specifications.

References: B01-R044 (B01, 95).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-060 — Coordinate varied lighting and tactile materials without excessive visual disturbance

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B01-R045 (B01, 97).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-061 — Assess historical reflectance reference ranges: ceiling 70–85%, walls 50–65%, floor 20–40%, work surfaces 20–50%; matt to silk matt

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B01-R047 (B01, 105).

Inputs/outputs: computer-lrv: input, phase

Tests: tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-062 — Consider cool blue/blue-green nuances for perceived compensation; correct heat physically

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B01-R049 (B01, 107–108).

Inputs/outputs: thermal-hot: input, phase

Tests: tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-063 — Consider warm orange-red or brown nuances for perceived compensation; correct cold physically

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B01-R050 (B01, 107–108).

Inputs/outputs: thermal-cold: input, phase

Tests: tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-064 — Consider a visually engaging ceiling lighter than walls

Defer: present single-room representation or source/application validation is insufficient for the specialized decision. Do not extrapolate home/office heuristics to clinical, public or multi-zone specifications.

References: B01-R052 (B01, 119).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-065 — Avoid saturated reflecting surfaces and assess colour rendering

Defer: present single-room representation or source/application validation is insufficient for the specialized decision. Do not extrapolate home/office heuristics to clinical, public or multi-zone specifications.

References: B01-R053 (B01, 119, 121).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-066 — Use balanced warm/cool nuances; avoid dominant pure saturated signal hues and clinical monotony

Defer: present single-room representation or source/application validation is insufficient for the specialized decision. Do not extrapolate home/office heuristics to clinical, public or multi-zone specifications.

References: B01-R054 (B01, 127–128).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-067 — Consider subtle sensory stimulation, natural materials and connection to nature

Defer: present single-room representation or source/application validation is insufficient for the specialized decision. Do not extrapolate home/office heuristics to clinical, public or multi-zone specifications.

References: B01-R055 (B01, 137).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-068 — Avoid large distracting stair patterns and distinguish step boundaries

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B01-R056 (B01, 132).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-069 — Prefer matt glare-free appearance; independently assess slip resistance

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B01-R057 (B01, 132); B12-R015 (B12, Ch 1, PDF p. 28; Ch 13, PDF pp. 365–368).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-070 — Increase meaningful figure-ground distinction and differentiate functional areas

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B01-R058 (B01, 132–133).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-071 — Consider moderately stronger colour accents

Defer: present single-room representation or source/application validation is insufficient for the specialized decision. Do not extrapolate home/office heuristics to clinical, public or multi-zone specifications.

References: B01-R059 (B01, 142).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-072 — Choose restrained colour nuances and materials

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B01-R060 (B01, 142).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-073 — Consider sea-associated cool nuances, based on client preference

Defer: present single-room representation or source/application validation is insufficient for the specialized decision. Do not extrapolate home/office heuristics to clinical, public or multi-zone specifications.

References: B01-R061 (B01, 142).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-074 — Consider warm red/orange/yellow or fresh greens; test food and skin appearance

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B01-R062 (B01, 143).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-075 — Consider blue-green accents and complementary contrasts

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B01-R063 (B01, 143).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-076 — Consider differentiated lighting around tables and accent lighting

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B01-R064 (B01, 143).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-077 — Assess occupant wishes, room use and relationships between rooms rather than generic style prescription

Useful conditional elicitation, but defer additional interview branches until their downstream decisions and scope are specified. Existing preference/room questions overlap only partly; no new implementation credit.

References: B01-R065 (B01, 145–146).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-078 — Use seven-point semantic differential to record existing and desired impressions

Defer: present single-room representation or source/application validation is insufficient for the specialized decision. Do not extrapolate home/office heuristics to clinical, public or multi-zone specifications.

References: B01-R066 (B01, 77–81).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-079 — Prepare surface/material schedule and seek user acceptance before finalization

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B01-R068 (B01, 78–81).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-080 — Offer visual references or a sketch-based preference exercise

Useful conditional elicitation, but defer additional interview branches until their downstream decisions and scope are specified. Existing preference/room questions overlap only partly; no new implementation credit.

References: B02-R001 (B02, 13–14).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-081 — Investigate local material character, light, climate and cultural history

Useful conditional elicitation, but defer additional interview branches until their downstream decisions and scope are specified. Existing preference/room questions overlap only partly; no new implementation credit.

References: B02-R002 (B02, 15).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-082 — Consider richer colour and texture combinations, subject to visual comfort and user feedback

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B02-R004 (B02, 100–101).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-083 — Ask what meaning the designer and occupants want to convey

Useful conditional elicitation, but defer additional interview branches until their downstream decisions and scope are specified. Existing preference/room questions overlap only partly; no new implementation credit.

References: B02-R005 (B02, 99–101).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-084 — Evaluate separate palettes for each zone

Defer: present single-room representation or source/application validation is insufficient for the specialized decision. Do not extrapolate home/office heuristics to clinical, public or multi-zone specifications.

References: B02-R006 (B02, 121–122).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-085 — Consider a restrained architectural base with flexible personal accents

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B02-R008 (B02, 122–123).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-086 — Translate organizational values into a coherent design rather than relying on literal symbols alone

Useful conditional elicitation, but defer additional interview branches until their downstream decisions and scope are specified. Existing preference/room questions overlap only partly; no new implementation credit.

References: B02-R009 (B02, 121–123).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-087 — Elicit essential, valuable and optional requirements

Extended only the explicit branches listed below. Intermediate observations/requirements/strategies, inquiry or evaluation now have native witnesses. Deferred branches and physical validation remain open.

References: B02-R012 (B02, 220–221).

Inputs/outputs: mood-priority-unresolved: candidate, input, phase; ask-composition_priority: input, phase; ask-spatial_priority: input, phase; ask-mood_priority: input, phase; essential-spatial-requirement: input, phase

Tests: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires, tests/test_knowledge_completion.py::test_merged_source_links_have_firing_witnesses, tests/test_production_coverage.py, tests/test_rules.py::test_rule_witness, tests/test_upgrade.py Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-088 — Compare their relative importance and explain the chosen trade-off

Extended only the explicit branches listed below. Intermediate observations/requirements/strategies, inquiry or evaluation now have native witnesses. Deferred branches and physical validation remain open.

References: B02-R013 (B02, 220–221).

Inputs/outputs: task-mood-tradeoff: design-strategy, input, phase; ask-opposing-goal-revision: input, phase; opposite-goals: input, phase

Tests: tests/test_knowledge_completion.py::test_merged_source_links_have_firing_witnesses, tests/test_production_coverage.py, tests/test_rules.py::test_rule_witness, tests/test_upgrade.py Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-089 — Record daylight variation by time, season and context

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B02-R015 (B02, 313).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-090 — Assess task size, illumination and contrast together

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Merge source traceability into an already appropriate inquiry/evaluation/guard, or share one new advisory with equivalent intent. Do not duplicate recommendation votes. Only listed source branches receive credit.

References: B02-R019 (B02, 312–313).

Inputs/outputs: visual-detail-review: input, phase

Tests: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-091 — Preserve access and view where compatible with comfort and task performance

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B02-R020 (B02, 314).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-092 — Consider visually distinguishable fixture and background colours

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B02-R022 (B02, 337–338).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-093 — Introduce appropriate contrast and check on-site visibility

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B02-R023 (B02, 341–342).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-094 — Flag transition for visibility and safety review

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B02-R024 (B02, 338).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-095 — Review surface reflectance and lighting distribution before indiscriminately reducing daylight

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B02-R026 (B02, 341–343).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-096 — Consider contrasting switch plates

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Implement a scoped practical recommendation from an explicit observation. Qualify appearance claims and preserve alternative treatments; do not add aesthetic votes for advisory text.

References: B02-R028 (B02, 342).

Inputs/outputs: controls-visibility-review: input, phase

Tests: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-097 — Consider contrast and low-reflection finish; flag professional safety review

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B02-R029 (B02, 342).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-098 — Record windows, lighting, floor, walls, furnishings, edges, colour/contrast, obstacles and visit conditions

Useful conditional elicitation, but defer additional interview branches until their downstream decisions and scope are specified. Existing preference/room questions overlap only partly; no new implementation credit.

References: B02-R030 (B02, 338, Fig. 19.1).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-099 — Consider a restrained background that highlights them

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B02-R031 (B02, 439, Table 25.2).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-100 — Explore meaningful local patterns, art and materials rather than imposing a stock ethnic palette

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B02-R032 (B02, 438–440, Tables 25.1–25.3).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-101 — Consider palettes with related tone characteristics, without requiring identical hue

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

References: B03-R001 (B03, 20–21).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-102 — Consider combinations with distinct tonal characteristics

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

References: B03-R002 (B03, 20–21).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-103 — Select candidates matching the relevant tonal tendency

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Use versioned digital comparison parameters in CLIPS for an explicitly requested tendency. Neutral hues and threshold boundaries remain unknown. Numeric cutoffs are prototype interpretations, not cited standards.

References: B03-R003 (B03, 20–21).

Inputs/outputs: tone-objective-fit: input, parameter, phase, swatch

Tests: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-104 — Permit variation in lightness and intensity

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

References: B03-R004 (B03, 20–21).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-105 — Allow designer-reviewed alternatives rather than rejecting all unconventional combinations

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B03-R005 (B03, 18–21).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-106 — Evaluate appearance separately for each medium

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B03-R008 (B03, 22–23).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-107 — Retrieve records of matching palette size; preserve source ID

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

References: B03-R012 (B03, 12, 26–257).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-108 — Consider it as a candidate subject to other design requirements

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

References: B03-R014 (B03, 22–24).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-109 — Do not merge nominal identities; compare against a common surround

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B04-R003 (B04, 2).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-110 — Ask for adjacent wall, ceiling, floor or furniture colours as applicable

Extended only the explicit branches listed below. Intermediate observations/requirements/strategies, inquiry or evaluation now have native witnesses. Deferred branches and physical validation remain open.

References: B04-R006 (B04, 9–10).

Inputs/outputs: observe-retained-surface: input, phase; ask-retained_wall: input, phase; ask-retained_ceiling: input, phase; ask-retained_floor: input, phase; ask-retained_accent: input, phase; ask-retained_scope: input, phase

Tests: tests/test_knowledge_completion.py::test_merged_source_links_have_firing_witnesses, tests/test_production_coverage.py, tests/test_rules.py::test_rule_witness, tests/test_upgrade.py Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-111 — Flag possible transient after-image; review viewing sequence if relevant

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B04-R007 (B04, 3).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-112 — Distinguish after-image review from simultaneous adjacency review; avoid changing nominal colour automatically

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B04-R008 (B04, 3).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-113 — Do not treat additive RGB arithmetic as a paint mixing formula; request actual pigment/finish samples

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B04-R009 (B04, 5–6).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-114 — Use an appropriate additive-light model if sufficient data exist, rather than a pigment model

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B04-R010 (B04, 5–6).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-115 — Consider an intermediate-looking colour and overlap geometry; compare visual alternatives

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B04-R011 (B04, 4–5, 13).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-116 — Reassess balance against both parents, rather than assuming a numerical midpoint

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B04-R012 (B04, 6–7).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-117 — Explore intermediate colours and softer perceived boundaries where function permits

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B04-R013 (B04, 7–8).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-118 — Compare stronger boundaries and alternative colour placement

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B04-R014 (B04, 7–8, 12).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-119 — Re-evaluate the entire pattern appearance before acceptance

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B04-R016 (B04, 8, 11).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-120 — Compare arrangements of overlapping forms and intermediate colour boundaries; label effect perceptual

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B04-R018 (B04, 6–8, 12–13).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-121 — Consider a restricted neutral value range; maintain task contrast

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

References: B05-R001 (B05, 11, 13).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-122 — Consider monochromatic hues with value/intensity variation

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Use versioned digital comparison parameters in CLIPS for an explicitly requested tendency. Neutral hues and threshold boundaries remain unknown. Numeric cutoffs are prototype interpretations, not cited standards.

References: B05-R002 (B05, 13).

Inputs/outputs: colour-relationship-fit: input, parameter, phase, swatch

Tests: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-123 — Consider analogous families

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Use versioned digital comparison parameters in CLIPS for an explicitly requested tendency. Neutral hues and threshold boundaries remain unknown. Numeric cutoffs are prototype interpretations, not cited standards.

References: B05-R003 (B05, 13).

Inputs/outputs: colour-relationship-fit: input, parameter, phase, swatch

Tests: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-124 — Consider complementary pairs with sufficient contrast

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Use versioned digital comparison parameters in CLIPS for an explicitly requested tendency. Neutral hues and threshold boundaries remain unknown. Numeric cutoffs are prototype interpretations, not cited standards.

References: B05-R004 (B05, 13).

Inputs/outputs: colour-relationship-fit: input, parameter, phase, swatch

Tests: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-125 — Consider softened or deeper complementary nuances

Extended only the explicit branches listed below. Intermediate observations/requirements/strategies, inquiry or evaluation now have native witnesses. Deferred branches and physical validation remain open.

References: B05-R005 (B05, 13).

Inputs/outputs: calm-complementary-allocation: input, phase; calm-accent-strategy: input, phase; evaluate-calm-complement: design-strategy, parameter, phase, swatch

Tests: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires, tests/test_production_coverage.py, tests/test_upgrade.py Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-126 — Treat emotional associations as separate candidates

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B05-R007 (B05, 11–12).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-127 — Consider a smaller range of relative lightness

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

References: B05-R009 (B05, 11).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-128 — Review suitability of palette for their needs and preferences

Useful conditional elicitation, but defer additional interview branches until their downstream decisions and scope are specified. Existing preference/room questions overlap only partly; no new implementation credit.

References: B05-R018 (B05, 62).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-129 — Consider compatible options within the same mood; reassess whole palette

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

References: B05-R019 (B05, 63–64).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-130 — Do not impose a universal count; choose according to design objective

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

References: B05-R020 (B05, 64).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-131 — Compare samples against a neutral grey background, then actual surroundings

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B05-R022 (B05, 63).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-132 — Consider deeper wine/burgundy nuances

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B05-R024 (B05, 22).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-133 — Consider muted pink or mauve; confirm occupant preference

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B05-R025 (B05, 24–25).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-134 — Consider peach, apricot, coral or softer orange nuances

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B05-R026 (B05, 28–30).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-135 — Consider pale warm yellow; more vivid yellow for localized impact

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B05-R027 (B05, 32–34).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-136 — Consider tan, clay, brown or terracotta; assess actual materials

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B05-R028 (B05, 36–38).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-137 — Consider subdued blue; distinguish navy from bright/electric blue

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B05-R029 (B05, 40–42).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-138 — Consider mint, foliage green or blue-green; verify nuance

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B05-R030 (B05, 44–46).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-139 — Consider blue-leaning or deep purple as context-dependent options

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B05-R031 (B05, 48–49).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-140 — Consider beige, grey, taupe; distinguish warm and cool undertones

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B05-R032 (B05, 51–52).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-141 — Consider warming contrast or tinted whites where suitable

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B05-R033 (B05, 55–56).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-142 — Consider relief through other colours and review light/contrast

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B05-R034 (B05, 59–61).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-143 — Retrieve candidate palette characteristics; do not guarantee emotional effect

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Merge source traceability into an already appropriate inquiry/evaluation/guard, or share one new advisory with equivalent intent. Do not duplicate recommendation votes. Only listed source branches receive credit.

References: B05-R035 (B05, 65–115).

Inputs/outputs: mood-quiet: candidate, input, parameter, phase, swatch; mood-earthy: candidate, input, phase, swatch; mood-drama: candidate, input, phase, swatch; mood-energy: candidate, input, phase, swatch

Tests: tests/test_acceptance.py, tests/test_engine.py, tests/test_knowledge_completion.py::test_merged_source_links_have_firing_witnesses, tests/test_production_coverage.py Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-144 — Consider brand colours and differentiation as soft constraints; maintain function

Useful conditional elicitation, but defer additional interview branches until their downstream decisions and scope are specified. Existing preference/room questions overlap only partly; no new implementation credit.

References: B05-R036 (B05, 8–10, 62).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-145 — Identify surfaces and objects to illuminate before selecting luminaires

Useful conditional elicitation, but defer additional interview branches until their downstream decisions and scope are specified. Existing preference/room questions overlap only partly; no new implementation credit.

References: B06-R001 (B06, 3–5).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-146 — Assess surface luminance and surroundings, not just incident lux

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B06-R002 (B06, 11–12, 43–44).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-147 — Consider balanced ambient lighting with restrained focal contrast

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B06-R007 (B06, 27–29).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-148 — Consider focal illumination relative to ambient

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B06-R008 (B06, 27–29, 226).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-149 — Consider controlled sparkle; screen for glare

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B06-R009 (B06, 27–29, 53–55).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-150 — Evaluate perimeter and vertical surface illumination

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Implement a scoped practical recommendation from an explicit observation. Qualify appearance claims and preserve alternative treatments; do not add aesthetic votes for advisory text.

References: B06-R010 (B06, 30–32).

Inputs/outputs: spatial-perimeter-lighting: input, phase

Tests: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-151 — Support facial clarity with appropriate general illumination

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B06-R011 (B06, 30).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-152 — Consider selective nonuniform lighting while retaining safe visibility

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B06-R012 (B06, 30–33, 227–229).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-153 — Review interreflection, surface distribution and focal light

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B06-R016 (B06, 44–45); B12-R009 (B12, Ch 15, PDF p. 476).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-154 — Consider grazing light

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B06-R017 (B06, 45–46).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-155 — Consider diffuse frontal wash rather than grazing

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Implement a scoped practical recommendation from an explicit observation. Qualify appearance claims and preserve alternative treatments; do not add aesthetic votes for advisory text.

References: B06-R018 (B06, 46).

Inputs/outputs: diffuse-wall-imperfections: input, phase

Tests: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-156 — Consider diffuse fill to soften excessive shadows

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B06-R019 (B06, 46–49).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-157 — Investigate direction, luminance, area and position, not wattage alone

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B06-R020 (B06, 49–53).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-158 — Flag possible colour distortion; test alternative sources

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B06-R023 (B06, 56–58).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-159 — Request source data; compare samples under spectrally distinct lights

Useful conditional elicitation, but defer additional interview branches until their downstream decisions and scope are specified. Existing preference/room questions overlap only partly; no new implementation credit.

References: B06-R027 (B06, 61).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-160 — Consider warm white with suitable light distribution and quantity

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B06-R028 (B06, 60–61).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-161 — Consider neutral/cooler white as candidate and verify task visibility

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B06-R029 (B06, 60–61).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-162 — Check colour consistency and sample appearance

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B06-R034 (B06, 129–132).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-163 — Consider suitable wallwash/perimeter lighting

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B06-R035 (B06, 209–212).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-164 — Consider task-ambient lighting with adequate local illuminance

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Implement a scoped practical recommendation from an explicit observation. Qualify appearance claims and preserve alternative treatments; do not add aesthetic votes for advisory text.

References: B06-R036 (B06, 214–215).

Inputs/outputs: fixed-task-lighting: input, phase

Tests: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-165 — Consider flexible or general-ambient distribution

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Implement a scoped practical recommendation from an explicit observation. Qualify appearance claims and preserve alternative treatments; do not add aesthetic votes for advisory text.

References: B06-R037 (B06, 214–215).

Inputs/outputs: flexible-task-lighting: input, phase

Tests: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-166 — Flag review of efficiency, brightness and glare; do not automatically reject

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B06-R038 (B06, 236–237).

Inputs/outputs: computer-lrv: input, phase

Tests: tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-167 — Request measurement or photometric calculation before compliance claim

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B06-R039 (B06, 234–247).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-168 — distinguish direct sun from diffuse sky

Useful conditional elicitation, but defer additional interview branches until their downstream decisions and scope are specified. Existing preference/room questions overlap only partly; no new implementation credit.

References: B07-R001 (B07, Different brightness and shadow characteristics; pp. 77–87,100).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-169 — ask for site and occupancy period before predicting solar exposure

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B07-R002 (B07, Sun path depends on location and time; pp. 78–80,100).

Inputs/outputs: east-west-inquiry: input, phase

Tests: tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-170 — assess local obstruction by affected room/window

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Implement a scoped practical recommendation from an explicit observation. Qualify appearance claims and preserve alternative treatments; do not add aesthetic votes for advisory text.

References: B07-R003 (B07, Microclimate varies over site; pp. 90–93).

Inputs/outputs: exterior-obstruction-review: input, phase

Tests: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-171 — assess reflected daylight contribution and potential glare

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Implement a scoped practical recommendation from an explicit observation. Qualify appearance claims and preserve alternative treatments; do not add aesthetic votes for advisory text.

References: B07-R004 (B07, Obstruction can also reflect useful light; pp. 93,204).

Inputs/outputs: bright-exterior-reflection: input, phase

Tests: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-172 — flag possible spectral colour bias and inspect samples in situ

Extended only the explicit branches listed below. Intermediate observations/requirements/strategies, inquiry or evaluation now have native witnesses. Deferred branches and physical validation remain open.

References: B07-R005 (B07, Natural surfaces alter reflected spectrum; pp. 235–236).

Inputs/outputs: exterior-colour-cast: input, phase; exterior-context-review: input, phase; exterior-review-action: design-strategy, phase

Tests: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires, tests/test_production_coverage.py, tests/test_upgrade.py Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-173 — do not apply European seasonal north/south assumptions; use local sun-path evidence

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B07-R007 (B07, Regional solar geometry matters; pp. 23–24,78–80; local adaptation).

Inputs/outputs: local-sun: input, phase

Tests: tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-174 — flag uneven distribution for review

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

References: B07-R011 (B07, Historical good-target ratio below 3; p. 188; do not reject on this alone).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-175 — require matched indoor/outdoor horizontal illuminance under diffuse sky

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B07-R012 (B07, DF = 100 Ei/Eo; p. 148).

Inputs/outputs: validated-daylight-factor: input, parameter, phase

Tests: tests/test_acceptance.py, tests/test_engine.py, tests/test_production_coverage.py Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-176 — do not label simple illuminance ratio a standard diffuse DF

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B07-R013 (B07, Measurement context; pp. 143,148; implementation safeguard).

Inputs/outputs: unvalidated-light-ratio: input, parameter, phase

Tests: tests/test_acceptance.py, tests/test_engine.py, tests/test_production_coverage.py Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-177 — assess width/height, wall reflectance and obstructions

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Implement a scoped practical recommendation from an explicit observation. Qualify appearance claims and preserve alternative treatments; do not add aesthetic votes for advisory text.

References: B07-R014 (B07, Geometry and reflected paths govern performance; pp. 118–125,128).

Inputs/outputs: courtyard-light-path: input, phase

Tests: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-178 — investigate ground-reflected daylight and clerestory opportunities

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B07-R015 (B07, pp. 123–125).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-179 — consider rearrangement before changing palette

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Implement a scoped practical recommendation from an explicit observation. Qualify appearance claims and preserve alternative treatments; do not add aesthetic votes for advisory text.

References: B07-R018 (B07, pp. 128, section 5.1.4).

Inputs/outputs: furniture-daylight-path: input, phase

Tests: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-180 — flag possible colour cast; consider less saturated dominant finish

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

References: B07-R019 (B07, pp. 235–240,247–248).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-181 — consider light matte reveals and contrast grading; assess secondary glare

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B07-R024 (B07, p. 423).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-182 — Match geometry, colour, reflectivity, texture and transmittance of real finishes and furnishings

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B08-R003 (B08, 9, Scale Models / Materials and Construction of the Model).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-183 — Block apertures and check for unintended light transmission or leaks before interpreting measurements

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B08-R004 (B08, 9, Scale Models / Materials and Construction of the Model).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-184 — Use representative actual glazing when assessing transmitted light; otherwise disclose model limitations

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B08-R005 (B08, 9, Scale Models / Materials and Construction of the Model).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-185 — Record sky conditions and monitor changing sky luminance during measurement

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B08-R006 (B08, 9, Scale Models / Real Sky Conditions).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-186 — Choose model detail and scale to suit solar access, room performance or aperture-level question; use full mock-up if necessary

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B08-R008 (B08, 9, Scale Models / Materials and Construction of the Model).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-187 — Distinguish chroma from colorfulness and illumination

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B09-R004 (B09, 87–88, 120–122).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-188 — Flag possible crispening of their difference

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B09-R007 (B09, 114–115).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-189 — Flag possible hue shift; avoid assuming invariant hue

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B09-R009 (B09, 116–117).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-190 — Recheck hue; purity changes may shift perceived hue

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B09-R010 (B09, 117–119).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-191 — Do not assume equal perceived brightness

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B09-R011 (B09, 119–120).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-192 — Check colorfulness in both scenes (Hunt effect)

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B09-R012 (B09, 120–122).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-193 — Check perceived light-dark contrast (Stevens effect)

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B09-R013 (B09, 122–123).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-194 — Ask for data before making quantitative appearance estimates

Useful conditional elicitation, but defer additional interview branches until their downstream decisions and scope are specified. Existing preference/room questions overlap only partly; no new implementation credit.

References: B09-R016 (B09, 134–139).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-195 — Do not interpret it as harmony or accessibility compliance

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Merge source traceability into an already appropriate inquiry/evaluation/guard, or share one new advisory with equivalent intent. Do not duplicate recommendation votes. Only listed source branches receive credit.

References: B09-R018 (B09, 80–82; implementation distinction).

Inputs/outputs: difference-not-harmony: input, phase

Tests: tests/test_knowledge_completion.py::test_merged_source_links_have_firing_witnesses, tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-196 — Allow observer variability; request occupant validation

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B09-R021 (B09, 3–6, 305).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-197 — Require visibility review, not standard photopic appearance modelling

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B09-R022 (B09, 8–10, 275).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-198 — Consider CAT02 with explicit reference white assumptions

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B09-R024 (B09, 181–182, 276).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-199 — Consider CIECAM02 for its defined viewing conditions

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B09-R025 (B09, 266–275).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-200 — Do not report precise CIECAM02 predictions; use qualitative checks

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B09-R026 (B09, 275–276).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-201 — Submit it as a derived fact to the rule engine, not a final design decision

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B09-R028 (B09, 278–298; project architecture).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-202 — request application-specific acceptability threshold or expert assessment

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B10-R006 (B10, 2.16, 2.27–2.35).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-203 — store colour, texture, gloss and translucency separately

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B10-R009 (B10, 14.1).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-204 — assess its translucency with representative thickness and lighting

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B10-R011 (B10, 14.3).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-205 — specify encoding and reference space

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Merge source traceability into an already appropriate inquiry/evaluation/guard, or share one new advisory with equivalent intent. Do not duplicate recommendation votes. Only listed source branches receive credit.

References: B10-R014 (B10, 8.2–8.5, 16.2).

Inputs/outputs: screen-limit: input, phase

Tests: tests/test_knowledge_completion.py::test_merged_source_links_have_firing_witnesses, tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-206 — flag or map preview colours without altering physical colour specification

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B10-R015 (B10, 9.1, 10.3, 16.3–16.4).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-207 — keep subjective preference separate from numerical colour accuracy

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B10-R018 (B10, 13.2, 13.4).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-208 — consider a material-led palette

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B11-R001 (B11, 4–5, 12–15).

Inputs/outputs: material-led-theme: input, phase

Tests: tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-209 — include timber colour as a fixed palette anchor

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B11-R002 (B11, 5, 12–15).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-210 — include actual stone appearance as fixed material

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B11-R003 (B11, 5, 12).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-211 — coordinate proposed finishes with its actual hue and texture

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B11-R004 (B11, 5, 12–15).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-212 — include courtyard finishes and vegetation in visual context

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B11-R005 (B11, 5–11, 13–15).

Inputs/outputs: courtyard-context: input, phase

Tests: tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-213 — consider water appearance as a variable visual accent

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B11-R006 (B11, 13–15).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-214 — evaluate preservation of existing light-dark material contrast

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

References: B11-R007 (B11, 12–15).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-215 — assess palette continuity across visible zones

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B11-R009 (B11, 5, 12–15).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-216 — consider locally sourced materials with actual sample review

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B11-R010 (B11, 5).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-217 — consider restrained primary-colour accents

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B11-R011 (B11, 16).

Inputs/outputs: expressive-theme: input, phase

Tests: tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-218 — consider localized contrasting reveals subject to context

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B11-R012 (B11, 16).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-219 — consider common base palette plus differentiated accents

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B11-R013 (B11, 16).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-220 — evaluate samples under shaded and exposed daylight

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B11-R014 (B11, 5, 12–15).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-221 — do not assign exact historic colours

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

References: B11-R015 (B11, 6–11).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-222 — Consider flat or matte finish; confirm required washability.

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B12-R001 (B12, Ch 11, PDF p. 297, Table 11.1).

Inputs/outputs: uneven-substrate: input, phase; low-contact-finish: input, phase

Tests: tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-223 — Consider eggshell; verify product performance.

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B12-R002 (B12, Ch 11, PDF p. 297, Table 11.1).

Inputs/outputs: moderate-cleaning: input, phase

Tests: tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-224 — Consider satin or semigloss; assess glare, surface defects and touch-up limitations.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B12-R003 (B12, Ch 11, PDF p. 297, Table 11.1).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-225 — Verify compatible primer, undercoat and topcoat and substrate preparation.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B12-R005 (B12, Ch 11, PDF p. 297).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-226 — Flag preparation or repair before finish specification.

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B12-R006 (B12, Ch 11, PDF p. 297).

Inputs/outputs: substrate-repair: input, phase

Tests: tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-227 — Check manufacturer abrasion, stain and cleaning resistance for expected use.

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B12-R010 (B12, Ch 1, PDF pp. 15–16, 27–28).

Inputs/outputs: ask-floor_wear_suitability: input, phase; floor-wear-check: candidate, input, phase; washable-wall-glare-tradeoff: input, phase; frequent-cleaning: input, phase

Tests: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires, tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-228 — Check resistance of product, substrate and installation system to expected exposure.

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B12-R011 (B12, Ch 1, PDF p. 16).

Inputs/outputs: wet-assembly: input, phase

Tests: tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-229 — Flag professional and local-code verification; do not claim compliance.

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B12-R014 (B12, Ch 1, PDF pp. 19–26; proposed unknown policy).

Inputs/outputs: scope-referral: input, phase

Tests: tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-230 — Check tile suitability and abrasion/wear rating for intended use; verify current product data.

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B12-R016 (B12, Ch 13, PDF p. 365, Table 13.2).

Inputs/outputs: tile-wear: input, phase

Tests: tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-231 — Do not assume floor suitability; verify load, wear and slip performance.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

References: B12-R017 (B12, Ch 14, PDF p. 417; Ch 13, PDF p. 365).

Inputs/outputs: For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.

Tests: No executable mapping; no implementation credit. Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-232 — Review stone porosity, sealing and reapplication needs; compare alternatives.

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B12-R018 (B12, Ch 13, PDF pp. 366–368).

Inputs/outputs: stone-maintenance: input, phase

Tests: tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-233 — Verify moisture suitability and acclimation requirements before installation.

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B12-R020 (B12, Ch 7, PDF p. 184).

Inputs/outputs: humid-timber: input, phase

Tests: tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-234 — Check whether proposed coating tends to amber or yellow; compare actual coated samples.

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B12-R021 (B12, Ch 11, PDF pp. 308–310).

Inputs/outputs: coating-yellowing: input, phase

Tests: tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-235 — Check product lightfastness; consider suitable polyester options and verify actual fabric rating.

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B12-R022 (B12, Ch 12, PDF pp. 335–336).

Inputs/outputs: ask-textile_lightfastness: input, phase; sun-textile: input, phase

Tests: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires, tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-236 — Review moisture sensitivity and avoid wet-area leather tiles.

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B12-R023 (B12, Ch 12, PDF pp. 358–360).

Inputs/outputs: wet-leather: input, phase

Tests: tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-237 — Compare life-cycle costs of feasible finish options, including installation, maintenance and replacement.

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B12-R024 (B12, Ch 1, PDF pp. 30–31).

Inputs/outputs: budget-review: input, phase

Tests: tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-238 — Consider acoustically suitable ceiling alternatives and assess their light reflectance separately.

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B12-R025 (B12, Ch 15, PDF pp. 476–477).

Inputs/outputs: acoustic-independent: input, phase

Tests: tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-239 — Consider reduction and reuse before replacement; coordinate new colours with retained finishes.

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B12-R026 (B12, Ch 2, PDF pp. 33–34, 37–38).

Inputs/outputs: reuse-first: input, phase

Tests: tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.

### MR-240 — Consider hard nonabsorbent finishes compatible with wet-area assembly; verify applicable local requirements.

Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

References: B12-R027 (B12, Ch 1, PDF p. 26; Ch 14, PDF p. 417).

Inputs/outputs: bath-finish: input, phase

Tests: tests/test_rules.py::test_rule_witness Validation: Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.
