# Knowledge completion audit — 3 December 2026

All 240 families and their original branches were reviewed. Baseline: 151 application productions; 7 partial, 49 advisory and 184 unimplemented families. This is an implementation disposition audit, not professional validation. The original registry, source records, master family table and original family/source crosswalk remain immutable evidence.

A — implement directly; B — merge with existing reasoning; C — conditional questioning; D — calculation-assisted reasoning; E — requires measured/manufacturer evidence; F — background knowledge; G — deferred due to insufficient case data, representation or validation.

Classification describes the appropriate representation, not automatic completion. Current implementation decisions and test links below control coverage credit. Numeric comparison thresholds are explicit engineering interpretations, never attributed to book pages. CLIPS handles the actual decisions; this file and its JSON are documentation only.

The initial unimplemented-family inventory is included below via `prior_status`. Each entry records meaning, practical relevance, duplication, measurement needs, symbolic suitability, input needs, policy conflicts, exact original citations and verifiability. Unknown facts cannot satisfy a dependent test. All source references preserve their supplied printed/PDF conventions and remain pending independent revalidation.

Classification counts: {"A": 12, "B": 63, "C": 16, "D": 26, "E": 63, "F": 48, "G": 12}.

## MR-001 — Personal preferences override generic mood/style heuristics

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C01, C07; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R001 (B01, 19–21, 28–29): Client associations or preferences conflict with a generic hue association → Prioritize elicited preferences and review alternatives
- B02-R034 (B02, 214–215, 220–221): Client has different priorities than a generic aesthetic heuristic → Reassess alternatives with user requirements; do not override essential safety
- B05-R013 (B05, 14–16): Client reports negative personal associations → Down-rank or exclude the associated colour according to client priority
- B07-R033 (B07, pp. 243–244,423): Colour preferences conflict with generic mood rules → prioritize verified individual/cultural needs subject to functional constraints
- B11-R016 (B11, 4–5, 12, 16): regional style requested but occupant preferences conflict → offer alternatives instead of imposing a fixed Bawa palette

Mapped productions: personal-exclusion. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-002 — Verify individual and cultural colour meanings

Class **C**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Useful conditional elicitation, but defer additional interview branches until their downstream decisions and scope are specified. Existing preference/room questions overlap only partly; no new implementation credit.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Proposed contextual fields: cultural meaning, shared-user priorities, desired message, visual-reference difficulty, site/visit and lighting inventory as appropriate.

Conflicts: apply C07; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R002 (B01, 21, 28): Cultural symbolism matters → Ask users about locally meaningful or unacceptable colours
- B02-R033 (B02, 438–440; 15): Colour symbolism is proposed based on another culture → Verify meaning with the actual users before applying
- B05-R014 (B05, 16): Cultural meaning is important → Ask about local and individual colour associations before selecting
- B05-R015 (B05, 16): Only demographic identity is known → Do not infer an individual's colour preferences from group membership

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-003 — Ask for missing design objectives

Class **B**. Prior: partially_implemented; now: partially_implemented. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C17; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R067 (B01, 77–81): Critical input unknown → Ask targeted follow-up before making dependent recommendation
- B05-R016 (B05, 62): Desired message is unknown → Ask for the intended atmosphere before selecting dominant colours

Mapped productions: ask-room_type, ask-activity, ask-spatial_goal, ask-daylight_level, ask-theme, ask-mood, ask-retained_material, ask-excluded_family, ask-glare, ask-critical_boundary, ask-occupancy_period, ask-local_safety_status, ask-spatial_priority, ask-mood_priority, ask-exclusion_scope, ask-moisture_exposure, ask-cleaning_frequency, ask-substrate_condition, ask-slip_suitability, ask-moisture_suitability, ask-boundary_visibility, ask-finish_washability, ask-window_orientation, ask-direct_sun, ask-shading, ask-cct_k, ask-cri_ra, ask-courtyard_visible, ask-acoustic_suitability, ask-retained_wall, ask-retained_ceiling, ask-retained_floor, ask-retained_accent, explicit-uncertainty, ask-colour_relationship, ask-daylight_obstruction, ask-window_arrangement, ask-exterior_reflection, ask-task_location. Tests/workflow evidence: tests/test_acceptance.py, tests/test_engine.py, tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires, tests/test_knowledge_completion.py::test_merged_source_links_have_firing_witnesses, tests/test_production_coverage.py, tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-004 — Assign supporting and accent roles after dominant choice

Class **D**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Proposed role/area, adjacency, tonal-relationship, visual-weight or palette-size objectives; for MR-174 matched near/far daylight-factor observations.

Conflicts: apply C08; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R012 (B01, 72): Dominant colour chosen → Choose harmonious contrasting secondary colour
- B05-R017 (B05, 62): Dominant colour selected → Select supporting colours and accents to reinforce the intended mood

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-005 — Restrict strong chroma to controlled accent areas when appropriate

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C06; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R013 (B01, 72): Highly saturated accent proposed → Keep its area small
- B05-R023 (B05, 20–22): Energetic red requested → Consider vivid red for selected accents rather than assuming suitability for all surfaces
- B07-R021 (B07, Adaptation of pp. 240,247–248; not a mandatory area ratio): Saturated colour is essential to brief → consider restricted accent area or alternative allocation

Mapped productions: energetic-guidance. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-006 — Allocate and revise visible surface proportions

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C08; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R015 (B01, 72): Same hues in different surface proportions → Reassess atmosphere rather than treating palettes as equivalent
- B03-R009 (B03, 23–24): Palette is selected for an actual room → Determine visible colour areas independently of equal-area book swatches
- B03-R010 (B03, 23–24): A palette is visually unbalanced at proposed areas → Adjust relative colour quantities and compare alternatives
- B03-R013 (B03, 23–24): A catalogue entry is used for interior design → Assign surface roles using B01/B02 rules rather than source swatch order

Mapped productions: surface-proportions. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-007 — Emphasize selected feature through accent contrast

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C06; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R014 (B01, 72, 75): Important feature needs attention → Use distinct accent contrast
- B05-R021 (B05, 9): One element needs emphasis → Consider reserving accent colour for the element; avoid excessive repetition
- B05-R010 (B05, 11): Drama desired at a focal point → Consider larger relative lightness contrast locally

Mapped productions: dramatic-guidance. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-008 — Evaluate warm/cool nuances and undertones

Class **D**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Proposed role/area, adjacency, tonal-relationship, visual-weight or palette-size objectives; for MR-174 matched near/far daylight-factor observations.

Conflicts: apply C07; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B03-R006 (B03, 22): Warm or cool appearance is requested → Assess the specific hue nuance rather than assuming a fixed temperature for the entire hue family
- B05-R008 (B05, 12): Warm/cool character ambiguous → Inspect undertones rather than relying solely on hue family

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-009 — Consider advancing/receding colour effects, not physical change

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C02; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R021 (B01, 67–68): End wall should appear closer → Consider warm bright advancing colour on end wall
- B01-R022 (B01, 67–68): End wall should appear farther away → Consider light cool receding colour
- B01-R026 (B01, 73): Wall intended to feel close or enclosing → Consider warm nuances
- B01-R027 (B01, 73): Wall intended to feel distant → Consider cool nuances
- B05-R012 (B05, 17): Advancing or receding effect requested → Consider warm/cool character and saturation together; verify in context

Mapped productions: deeper-room, shorter-room. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-010 — Record CCT and colour rendering independently

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C10; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R028 (B01, 43–44): Artificial lighting selected → Record CCT and colour rendering separately
- B06-R024 (B06, 58–59): Two sources have equal CCT → Do not infer equal colour rendering; request CRI/SPD and samples
- B06-R025 (B06, 59): Two sources have equal CRI and CCT → Do not assume identical rendering; inspect critical colours

Mapped productions: rendering-independent. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-011 — Test real finishes under intended lighting and context

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C17, C20; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R029 (B01, 43): Colour or material proposed → Test physical samples under intended illumination
- B03-R015 (B03, 22–24; scan limitation): A candidate uses scanned RGB values → Mark values approximate and require actual material/paint sample verification
- B04-R020 (B04, 2–10; B01 lighting/material): A candidate passes harmony and context rules but lacks real material/context review → Label provisional; request actual adjacent samples under relevant lighting and viewing conditions (B01/B02)
- B06-R040 (B06, 247): Final palette and lighting not physically checked → Mark provisional; require actual finishes and intended sources in mock-up
- B07-R028 (B07, pp. 236–242): Colour rendering critical → test material samples under intended illuminants
- B07-R034 (B07, pp. 148,188,240–242; implementation safeguard): Daylight/reflectance data incomplete or palette untested → report provisional result and request measurements or sample check
- B10-R017 (B10, 6.4–6.6, 10, 14–15): final palette is communicated through screen or print → disclose reproduction differences and request actual finish samples
- B12-R028 (B12, Ch 11, PDF pp. 297–298, 308–310; proposed validation application): Colour selection depends on a specific finish or coating → Review the actual finished sample, not a bare substrate or generic screen colour.

Mapped productions: sample-context. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-012 — Investigate direct sunlight glare and suitable shading

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C04, C11; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R032 (B01, 47): Daylight glare present → Consider adjustable shading
- B02-R018 (B02, 311, 314): Daylight causes discomfort or task difficulty → Investigate glare, excess brightness, heat gain and adjustable controls
- B06-R032 (B06, 79–83): Direct sun creates glare or heat gain → Investigate shading while preserving useful daylight
- B07-R006 (B07, Low-angle sunlight is difficult to shade; pp. 111–113): Window faces east or west and receives low-angle sun → investigate suitable shading and glare before palette approval
- B07-R029 (B07, pp. 205, section 7.2): Blinds are usually closed while lights are on → investigate glare/solar gain and alternative shading strategies

Mapped productions: direct-glare, sun-shading. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-013 — Address reflected glare through finish and viewing/light geometry

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C04, C13; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R031 (B01, 46–47): Reflected glare from shiny finish → Consider lower-gloss finish and revise light positioning
- B02-R025 (B02, 337, 342): Glossy materials create reflected glare or confusing images → Consider matte, brushed, frosted or non-reflective alternatives as appropriate
- B06-R021 (B06, 53): Glossy task surface causes reflections → Consider low-gloss finish and reposition lighting
- B06-R022 (B06, 213–214): Glossy retained feature causes reflections → Review reflected field of view and shield/reposition bright sources
- B07-R022 (B07, Figure 6.4, p. 216): Dark glossy finish chosen to reduce glare → do not assume low diffuse reflectance eliminates specular glare
- B07-R023 (B07, pp. 410–413): Bright glossy surface in task reflection path → consider matte surface and reposition task/light
- B07-R030 (B07, pp. 410–415): Screen/task exhibits veiling reflections → change viewing geometry or shading and re-evaluate finishes
- B12-R004 (B12, Ch 11, PDF p. 297, Table 11.1; B06/B08 for glare context): High-sheen wall proposed where glare or imperfections are a concern → Review a lower-sheen alternative and test its actual lighting appearance.

Mapped productions: reflected-glare, dark-gloss, washable-wall-glare-tradeoff. Tests/workflow evidence: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires, tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-014 — Assess actual visual needs and illumination without age assumptions

Class **C**. Prior: not_implemented; now: partially_implemented. Decision: **New scoped mapping**.

Ask about actual functional difficulty, then require scoped review evidence rather than inferring needs from demographics. Complex cases still require qualified review.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: visual_difficulty and referenced visual_review.

Conflicts: apply C01, C17; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R034 (B01, 71, 132): Older users need visual comfort → Assess adequate illumination, glare and contrast
- B02-R014 (B02, 214, 216–219): User is an older adult → Ask about actual functional abilities rather than inferring needs solely from age
- B02-R021 (B02, 336–339): Occupant reports visual impairment or difficulty → Ask about functional problems and review actual lighting and surfaces; refer complex cases to qualified specialists
- B06-R004 (B06, 19–21): Older occupants or reduced visual discrimination reported → Assess task lighting, contrast and glare together

Mapped productions: ask-visual_review, visual-detail-review. Tests/workflow evidence: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires. Real CLIPS regression/witness tests listed.

## MR-015 — Review adaptation at abrupt changes in brightness

Class **A**. Prior: not_implemented; now: advisory_only. Decision: **New scoped mapping**.

Implement a scoped practical recommendation from an explicit observation. Qualify appearance claims and preserve alternative treatments; do not add aesthetic votes for advisory text.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Reported visual difficulty, explicit composition preference, task location, substrate condition, daylight obstruction or exterior/courtyard observations (see rule input inventory).

Conflicts: apply C01, C17; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B02-R027 (B02, 339, 342): User struggles with abrupt light-level changes → Assess more even distribution and task-specific lighting
- B06-R003 (B06, 12, 19–21): Brightness changes sharply between adjoining zones → Review adaptation and safe transitions
- B09-R014 (B09, 134–135, 146–165): Observer moves between differently lit zones → Allow adaptation before judging samples

Mapped productions: adaptation-transition-review. Tests/workflow evidence: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires. Real CLIPS regression/witness tests listed.

## MR-016 — Preserve required boundary visibility before aesthetic blending

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C05; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R016 (B01, 72, 75): Insufficient spatial legibility → Introduce controlled hue, saturation or brightness contrast
- B04-R019 (B04, 7–8; B02 accessibility): Contextual blending or softer boundaries conflicts with required visibility of a step, door, control or other critical feature → Prioritize physical/functional visibility review (B02) and revise or reject decorative option
- B05-R006 (B05, 13): Monotone palette obscures essential boundaries → Add suitable contrast in colour or texture; check visibility
- B06-R013 (B06, 33): Navigation visibility is poor → Increase usable visibility before preserving a dim aesthetic

Mapped productions: boundary-first. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-017 — Evaluate colour together with substrate, finish and texture

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C08, C15; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R035 (B01, 50, 55): Surface substrate or texture changes → Reassess same colour on the actual substrate and finish
- B01-R037 (B01, 50, 55): Material and palette contribute competing impressions → Assess material and colour as a combined visual and sensory system
- B02-R003 (B02, 98–101): Theme has been selected → Evaluate colour together with texture, form, scale, material and function
- B03-R007 (B03, 22–23): Colourant will be applied to a different substrate → Request material-specific sample assessment
- B10-R007 (B10, 2.15, 14.1): two materials have different gloss or texture → compare total material appearance as well as colour difference
- B10-R008 (B10, 2.15): finish is textured → assess lightness variations and texture in representative samples
- B12-R019 (B12, Ch 7, PDF pp. 184–185; solid wood properties section): Wood is retained or proposed as a dominant material → Evaluate actual grain, species, stain and natural colour variation.

Mapped productions: retained-timber. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-018 — Review representative larger swatches in context

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C17, C20; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B03-R011 (B03, 23–24): Colour moves from a small swatch to a large surface → Test a larger sample before final acceptance
- B07-R020 (B07, Area changes perceived strength; pp. 240,244–246): Colour is selected from small swatch for large wall → require larger sample in intended location
- B09-R015 (B09, Introduction xxi, 134–139): Paint chip approved away from installation → Require larger in-context sample under planned light

Mapped productions: large-samples. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-019 — Evaluate adjacent colours and backgrounds

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C17, C20; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B04-R001 (B04, 9–10): Same nominal colour appears in different surrounds → Assess each context independently; retain identical nominal colour identifiers
- B04-R002 (B04, 2, 9–10): Adjacent background changes → Re-evaluate foreground appearance and palette suitability
- B04-R004 (B04, 2, 9–10): Foreground/background hues or lightness differ substantially → Flag possible contextual contrast and request paired sample comparison
- B04-R005 (B04, 9–10): A surface candidate is evaluated only as an isolated swatch → Request a view alongside its actual neighbouring finishes
- B05-R011 (B05, 12): Small swatch surrounded by a large colour mass → Evaluate with actual surrounding colours
- B07-R031 (B07, pp. 225–226,244–248): Colour appearance varies strongly across visual field → assess adjacent colours and adaptation before matching
- B09-R005 (B09, 113–114): Adjacent background changes → Re-evaluate perceived colour and contrast
- B09-R006 (B09, 113): Same colour is used on dark and light backgrounds → Flag potential simultaneous lightness contrast

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-020 — Assess fine patterns at representative viewing distance

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C17, C20; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B04-R015 (B04, 8): Fine repeated patterns are present → Evaluate overall perceived colour at intended viewing distances, not isolated motifs alone
- B04-R017 (B04, 8): Pattern scale or viewing distance changes → Repeat review for optical blending or visual differentiation
- B09-R008 (B09, 115): Fine repeated textile pattern is evaluated → Assess at intended viewing distance for spreading

Mapped productions: fine-pattern, distance-review. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-021 — Reject or revise essential-constraint violations and explain

Class **B**. Prior: partially_implemented; now: partially_implemented. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C01, C17; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B02-R011 (B02, 215, 220–221): Candidate fails an essential requirement → Eliminate or revise the candidate; retain the reason
- B03-R016 (B03, 18–24; B02 prioritization): A catalogue candidate conflicts with an essential functional or accessibility constraint → Revise colour allocation or reject the candidate; explain the conflict
- B12-R013 (B12, Ch 1, PDF pp. 19–26; proposed hard gate): Candidate finish is known to fail applicable mandatory safety requirement → Exclude candidate from feasible recommendations; explain the unmet requirement.

Mapped productions: essential-failure-support, safety-failure-support. Tests/workflow evidence: tests/test_acceptance.py. Real CLIPS regression/witness tests listed.

## MR-022 — Generate feasible alternatives before selection

Class **B**. Prior: partially_implemented; now: partially_implemented. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C17; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B02-R010 (B02, 215): Design problem has multiple feasible solutions → Generate several alternatives before narrowing the set
- B08-R007 (B08, 11, The Morphological Box): Several independent design choices are adjustable → Generate alternatives using a morphological matrix of parameter variants, then filter incompatible combinations

Mapped productions: select-champion. Tests/workflow evidence: tests/test_acceptance.py, tests/test_engine.py, tests/test_production_coverage.py. Real CLIPS regression/witness tests listed.

## MR-023 — Evaluate both daylight and electric lighting scenes

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C10; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B02-R017 (B02, 312): Daylight and electric light both contribute → Assess integration of artificial lighting and daylight controls
- B07-R026 (B07, pp. 240–242): Daylight supplemented by electric lighting → assess light distribution and colour compatibility
- B07-R027 (B07, p. 240; design adaptation): Same room used during day and after dark → consider separate adjustable scenes and test palette in both

Mapped productions: two-scenes. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-024 — Assess distribution, window geometry and deep-room daylight

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C11; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B02-R016 (B02, 312): Single-sided daylight is poorly distributed and redesign is possible → Consider bilateral or multi-sided daylight strategies
- B06-R030 (B06, 74–75): Daylight depth inadequate with single-sided window → Assess window-head height, depth, reflectance and supplemental lighting
- B06-R031 (B06, 74–78): Daylight distribution uneven → Evaluate higher/bilateral openings, light shelves or supplementary light
- B07-R008 (B07, Preliminary heuristic, not compliance; pp. 105–106,188): Single-sided room depth exceeds 2 × window-head height → flag potential deep-zone daylight deficit
- B07-R009 (B07, IRC important away from windows; pp. 143–146,235): Deep-plan zone has limited sky access → assess internally reflected light and supplementary illumination
- B07-R010 (B07, Uniformity improved through distributed openings and reflective finishes; p. 188): Daylight varies sharply between near and far zones → assess window arrangement and reflectance pathways

Mapped productions: deep-room, uneven-daylight. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-025 — Review tinted glazing under actual transmitted light

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C11; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B06-R033 (B06, 83): Tinted glazing present → Assess daylight appearance through actual glazing
- B07-R025 (B07, Table 6.2, p. 241): Glazing is tinted or coated → test colour under actual transmitted daylight; request product data

Mapped productions: tinted-glazing. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-026 — Review dark or low-reflectance surfaces and lighting

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C03, C12; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B06-R014 (B06, 43–45): Large dark low-reflectance surfaces and dim appearance → Consider lighter finishes or revised lighting distribution
- B07-R016 (B07, Refurbishment reflection pathways; section 5.1.4): Existing dark side walls in cellular sidelit office → consider higher-reflectance matte finishes, with glare check
- B11-R008 (B11, 9–15): dark roof and shaded interior appear dim → investigate lighter wall finish and supplemental lighting
- B09-R003 (B09, 86–87): White wall appears dim → Assess illumination before changing nominal colour lightness
- B12-R008 (B12, Ch 14, PDF p. 416): Light distribution is inadequate and walls are dark → Consider a lighter higher-reflectance wall finish; verify actual LRV.

Mapped productions: dim-light-review. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-027 — Assess ceiling reflection and obstructions

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C03, C12; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B06-R015 (B06, 43–45, 236): Indirect lighting is planned → Check ceiling and wall reflectance before palette approval
- B07-R017 (B07, section 5.1.4): Wide or open-plan room depends on ceiling reflection → assess ceiling reflectance and overhead obstructions

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-028 — Test potential metamerism under relevant illuminants

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C10; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B06-R026 (B06, 61): Colour match changes between scenes → Flag possible metamerism and seek robust material pairing
- B09-R020 (B09, 304–305): Two materials match in one light but mismatch in another → Flag potential illuminant metamerism and test both materials

Mapped productions: metamerism-review. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-029 — Record measurement conditions for meaningful comparison

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C09, C17; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B09-R002 (B09, 138–139): Colorimetric measurements are supplied → Record illuminant, observer and measurement geometry
- B10-R001 (B10, 1.5–1.6, 2.4–2.6): physical colour data are acquired → record illuminant, observer and measurement geometry
- B10-R002 (B10, 1.6): physical measurements differ in geometry → flag comparison as conditional
- B10-R005 (B10, 2.14): a colour difference metric is used across differing viewing conditions → mark result conditional and request matched-condition samples

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-030 — Use common-reference colour distance with appropriate metric

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C09, C17; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B09-R017 (B09, 78–82): Colours compared numerically in one viewing condition → Use common-reference CIELAB and an appropriate difference metric
- B09-R023 (B09, 193–194, 276): Only basic common-reference colour ranking is required → Use CIELAB baseline
- B10-R003 (B10, 2.17–2.19): colour difference is needed for similar finishes under common reference conditions → prefer CIEDE2000 for small colour differences
- B10-R004 (B10, 2.13): colour comparison concerns saturated or near-neutral colours → avoid interpreting equal Euclidean Lab distances as equal perceived differences

Mapped productions: difference-not-harmony. Tests/workflow evidence: tests/test_knowledge_completion.py::test_merged_source_links_have_firing_witnesses, tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-031 — Do not infer exact material spectra or finish from digital colours

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C09, C20; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B09-R001 (B09, 53–82, 139): Colour is supplied only as HEX → Treat as digital preview; do not infer physical spectrum or exact paint
- B09-R019 (B09, 139, 304–306): Cross-illuminant prediction requested with only scanned RGB → Block physical prediction; request spectral data or scene-specific measurements
- B09-R027 (B09, 316–324): Digital preview is presented as exact physical finish → Disclose device gamut, calibration and viewing-condition limitations
- B10-R013 (B10, 14.1, 15.2): only a single colour coordinate is available → prohibit claims of physically accurate gloss or directional rendering
- B10-R016 (B10, 4.5–4.10, 5.3): physical colour is inferred from an uncalibrated photograph → mark approximate, never measured
- B12-R007 (B12, Ch 11, PDF pp. 297–298, Fig. 11.2; B09/B10 for digital limitation): Only digital colour is available and actual paint LRV is needed → Request manufacturer LRV or measurement; do not equate HEX with physical reflectance.

Mapped productions: screen-limit. Tests/workflow evidence: tests/test_knowledge_completion.py::test_merged_source_links_have_firing_witnesses, tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-032 — Model directional reflection only with appropriate optical data

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C04, C20; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B08-R001 (B08, 4, Surface Photometry Characterisation / Selection of Appropriate Materials): Material selected for daylight reflection → Assess total reflectance and directional reflection pattern independently
- B10-R010 (B10, 14.2.3, 15.2): illumination or viewpoint changes for glossy material → reassess highlights and apparent gloss
- B10-R012 (B10, 15.2–15.4): material rendering requires directional appearance and sufficient measurement data exist → consider a BRDF-based model

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-033 — Avoid unsupported physiological or thermal colour claims

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C18; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R006 (B01, 24): Colour claimed to produce lasting medical effect → Do not make physiological treatment claims
- B07-R032 (B07, p. 244; distinguish solar absorption from subjective warmth): User requests warm colour to increase actual room temperature → explain perceived colour association is not a physical thermal solution

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-034 — Limit distraction during demanding concentration tasks

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C06; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R046 (B01, 105): Long-duration office work → Keep large surfaces in direct field of view similar in brightness, allow stronger contrast outside it
- B01-R051 (B01, 108): Exhausting rapidly changing tasks → Consider quieter colours and avoid harsh contrasts
- B02-R007 (B02, 121): Intense hues are proposed for small individual work areas → Request occupant feedback; offer less saturated alternatives
- B06-R005 (B06, 22–23): Complex concentration task → Prefer restrained environmental stimulation

Mapped productions: task-focus. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-035 — Introduce controlled variation for monotonous work

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C06; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R048 (B01, 107–108): Repetitive monotonous work → Consider lively controlled colour variation
- B06-R006 (B06, 23, 33–35): Routine task and monotonous surroundings → Consider moderate variation

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-036 — Consider task-background brightness balance

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C01, C17; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R033 (B01, 47, 71): Extreme light-dark contrast within direct field of vision → Reduce excessive luminance differences
- B01-R042 (B01, 93): Teaching board in direct visual field → Avoid excessive brightness contrast between board and surroundings
- B08-R002 (B08, 2, Visual Comfort Requirements): Task and dark surroundings have substantial luminance differences → Review task-background and remote-surface luminance balance; historical 3:1 adjacent and 10:1 remote guidelines are review triggers, not universal compliance thresholds

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-037 — Identify common preferences and allow personal zones

Class **C**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Useful conditional elicitation, but defer additional interview branches until their downstream decisions and scope are specified. Existing preference/room questions overlap only partly; no new implementation credit.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Proposed contextual fields: cultural meaning, shared-user priorities, desired message, visual-reference difficulty, site/visit and lighting inventory as appropriate.

Conflicts: apply C07; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R003 (B01, 145–146): Users occupy a shared home → Identify common preferences and allow personal zones

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-038 — Analyse shared user requirements rather than designer taste

Class **C**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Useful conditional elicitation, but defer additional interview branches until their downstream decisions and scope are specified. Existing preference/room questions overlap only partly; no new implementation credit.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Proposed contextual fields: cultural meaning, shared-user priorities, desired message, visual-reference difficulty, site/visit and lighting inventory as appropriate.

Conflicts: apply C07; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R004 (B01, 70–71): Public building serves diverse users → Analyse shared user requirements rather than designer taste

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-039 — Prefer subtle stimulation over intense large-area colour

Class **D**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Proposed role/area, adjacency, tonal-relationship, visual-weight or palette-size objectives; for MR-174 matched near/far daylight-factor observations.

Conflicts: apply C06; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R005 (B01, 21, 72–73): Long exposure to a colour scheme → Prefer subtle stimulation over intense large-area colour

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-040 — Reduce pattern complexity or saturation

Class **D**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Proposed role/area, adjacency, tonal-relationship, visual-weight or palette-size objectives; for MR-174 matched near/far daylight-factor observations.

Conflicts: apply C06; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R007 (B01, 22–23, 71): Large intense colours plus chaotic patterns → Reduce pattern complexity or saturation

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-041 — Introduce controlled variation or texture

Class **D**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Proposed role/area, adjacency, tonal-relationship, visual-weight or palette-size objectives; for MR-174 matched near/far daylight-factor observations.

Conflicts: apply C06; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R008 (B01, 23, 71–72): Monotone achromatic scheme with low visual variety → Introduce controlled variation or texture

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-042 — Use more restrained colour treatment

Class **D**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Proposed role/area, adjacency, tonal-relationship, visual-weight or palette-size objectives; for MR-174 matched near/far daylight-factor observations.

Conflicts: apply C06; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R009 (B01, 72): Large surface or varied architectural form → Use more restrained colour treatment

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-043 — Consider stronger contrasts subject to visual comfort

Class **D**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Proposed role/area, adjacency, tonal-relationship, visual-weight or palette-size objectives; for MR-174 matched near/far daylight-factor observations.

Conflicts: apply C03, C06; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R010 (B01, 73): Short-duration space and desire for strong stimulation → Consider stronger contrasts subject to visual comfort

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-044 — Choose a dominant colour that establishes atmosphere without excessive stimulation

Class **D**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Proposed role/area, adjacency, tonal-relationship, visual-weight or palette-size objectives; for MR-174 matched near/far daylight-factor observations.

Conflicts: apply C03; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R011 (B01, 72): Selecting predominant surface colour → Choose a dominant colour that establishes atmosphere without excessive stimulation

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-045 — Prefer ceiling lighter than adjacent walls

Class **B**. Prior: partially_implemented; now: partially_implemented. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C02; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R017 (B01, 68, 73): Low ceiling and desired higher appearance → Prefer ceiling lighter than adjacent walls

Mapped productions: ceiling-higher, opposite-goals, ceiling-higher-fit. Tests/workflow evidence: tests/test_acceptance.py, tests/test_engine.py, tests/test_knowledge_completion.py::test_merged_source_links_have_firing_witnesses, tests/test_production_coverage.py, tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-046 — Consider a darker ceiling relative to walls

Class **B**. Prior: partially_implemented; now: partially_implemented. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C02; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R018 (B01, 67, 73): Ceiling should appear lower → Consider a darker ceiling relative to walls

Mapped productions: ceiling-lower, opposite-goals, ceiling-lower-fit. Tests/workflow evidence: tests/test_acceptance.py, tests/test_engine.py, tests/test_knowledge_completion.py::test_merged_source_links_have_firing_witnesses, tests/test_production_coverage.py, tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-047 — Consider pale cool side walls; assess all surfaces together

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C02; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R019 (B01, 67–68): Room should appear wider → Consider pale cool side walls; assess all surfaces together

Mapped productions: wider-room. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-048 — Consider warmer advancing side walls

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C02; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R020 (B01, 67–68): Room should appear narrower → Consider warmer advancing side walls

Mapped productions: narrower-room. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-049 — Consider ceiling lighter than walls and floor darker than walls

Class **B**. Prior: advisory_only; now: partially_implemented. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C02; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R023 (B01, 73): General residential scheme seeks grounded natural brightness order → Consider ceiling lighter than walls and floor darker than walls

Mapped productions: grounded-room, grounded-balance-fit. Tests/workflow evidence: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires, tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-050 — Reconsider floor brightness and material

Class **D**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Proposed role/area, adjacency, tonal-relationship, visual-weight or palette-size objectives; for MR-174 matched near/far daylight-factor observations.

Conflicts: apply C02; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R024 (B01, 73): Floor lighter than walls and grounded impression desired → Reconsider floor brightness and material

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-051 — Consider higher relative lightness; compare surrounding surfaces

Class **D**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Proposed role/area, adjacency, tonal-relationship, visual-weight or palette-size objectives; for MR-174 matched near/far daylight-factor observations.

Conflicts: apply C02; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R025 (B01, 68): Perceived visual weight should be reduced → Consider higher relative lightness; compare surrounding surfaces

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-052 — Review luminaire position and glare protection

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C04; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R030 (B01, 46–47): Direct glare present → Review luminaire position and glare protection

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-053 — Consider finish that preserves its visible character

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C08, C15; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R036 (B01, 75): Natural material texture is valued → Consider finish that preserves its visible character

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-054 — Review safety and environmental suitability

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C01, C16; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R038 (B01, 75): Material or coating selection → Review safety and environmental suitability
- B12-R012 (B12, Ch 1, PDF p. 27; Ch 2, PDF pp. 32–33; Ch 11, PDF p. 299): Indoor air quality is a priority or coatings are specified → Check VOC/emissions documentation and suitable installation conditions.

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-055 — Differentiate zones using consistent visual cues

Class **G**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Defer: present single-room representation or source/application validation is insufficient for the specialized decision. Do not extrapolate home/office heuristics to clinical, public or multi-zone specifications.

Relevance: Specialized/outside current scope. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Independent functional zones, specialist occupancy/clinical brief, food-display assessment or validated semantic-differential workflow.

Conflicts: apply C05; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R039 (B01, 75, 93): Multiple functional zones are hard to distinguish → Differentiate zones using consistent visual cues

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-056 — Preserve visibility and do not dilute safety-colour meaning; verify applicable current standards

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C01, C05; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R040 (B01, 111, 113): Safety signs present → Preserve visibility and do not dilute safety-colour meaning; verify applicable current standards

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-057 — Balance warm bright nuances and cooler contrasts, avoid distracting patterns

Class **G**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Defer: present single-room representation or source/application validation is insufficient for the specialized decision. Do not extrapolate home/office heuristics to clinical, public or multi-zone specifications.

Relevance: Specialized/outside current scope. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Independent functional zones, specialist occupancy/clinical brief, food-display assessment or validated semantic-differential workflow.

Conflicts: apply C06; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R041 (B01, 93): Classroom for sustained study → Balance warm bright nuances and cooler contrasts, avoid distracting patterns

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-058 — Aim for calming and refreshing impression distinct from classrooms

Class **G**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Defer: present single-room representation or source/application validation is insufficient for the specialized decision. Do not extrapolate home/office heuristics to clinical, public or multi-zone specifications.

Relevance: Specialized/outside current scope. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Independent functional zones, specialist occupancy/clinical brief, food-display assessment or validated semantic-differential workflow.

Conflicts: apply C06; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R043 (B01, 94): Staffroom for recovery → Aim for calming and refreshing impression distinct from classrooms

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-059 — Aim for dynamic activity and perceived ease, balance thermal impressions

Class **G**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Defer: present single-room representation or source/application validation is insufficient for the specialized decision. Do not extrapolate home/office heuristics to clinical, public or multi-zone specifications.

Relevance: Specialized/outside current scope. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Independent functional zones, specialist occupancy/clinical brief, food-display assessment or validated semantic-differential workflow.

Conflicts: apply C06, C18; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R044 (B01, 95): Indoor sports space → Aim for dynamic activity and perceived ease, balance thermal impressions

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-060 — Coordinate varied lighting and tactile materials without excessive visual disturbance

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C06; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R045 (B01, 97): Space for restorative sensory experiences → Coordinate varied lighting and tactile materials without excessive visual disturbance

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-061 — Assess historical reflectance reference ranges: ceiling 70–85%, walls 50–65%, floor 20–40%, work surfaces 20–50%; matt to silk matt

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C12; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R047 (B01, 105): Computer workstation → Assess historical reflectance reference ranges: ceiling 70–85%, walls 50–65%, floor 20–40%, work surfaces 20–50%; matt to silk matt

Mapped productions: computer-lrv. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-062 — Consider cool blue/blue-green nuances for perceived compensation; correct heat physically

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C18; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R049 (B01, 107–108): Hot work environment → Consider cool blue/blue-green nuances for perceived compensation; correct heat physically

Mapped productions: thermal-hot. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-063 — Consider warm orange-red or brown nuances for perceived compensation; correct cold physically

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C18; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R050 (B01, 107–108): Cold work environment → Consider warm orange-red or brown nuances for perceived compensation; correct cold physically

Mapped productions: thermal-cold. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-064 — Consider a visually engaging ceiling lighter than walls

Class **G**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Defer: present single-room representation or source/application validation is insufficient for the specialized decision. Do not extrapolate home/office heuristics to clinical, public or multi-zone specifications.

Relevance: Specialized/outside current scope. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Independent functional zones, specialist occupancy/clinical brief, food-display assessment or validated semantic-differential workflow.

Conflicts: apply C03, C19; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R052 (B01, 119): Patient spends prolonged time in bed → Consider a visually engaging ceiling lighter than walls

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-065 — Avoid saturated reflecting surfaces and assess colour rendering

Class **G**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Defer: present single-room representation or source/application validation is insufficient for the specialized decision. Do not extrapolate home/office heuristics to clinical, public or multi-zone specifications.

Relevance: Specialized/outside current scope. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Independent functional zones, specialist occupancy/clinical brief, food-display assessment or validated semantic-differential workflow.

Conflicts: apply C19; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R053 (B01, 119, 121): Visual diagnosis depends on skin appearance → Avoid saturated reflecting surfaces and assess colour rendering

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-066 — Use balanced warm/cool nuances; avoid dominant pure saturated signal hues and clinical monotony

Class **G**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Defer: present single-room representation or source/application validation is insufficient for the specialized decision. Do not extrapolate home/office heuristics to clinical, public or multi-zone specifications.

Relevance: Specialized/outside current scope. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Independent functional zones, specialist occupancy/clinical brief, food-display assessment or validated semantic-differential workflow.

Conflicts: apply C06, C19; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R054 (B01, 127–128): Long-term residential care → Use balanced warm/cool nuances; avoid dominant pure saturated signal hues and clinical monotony

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-067 — Consider subtle sensory stimulation, natural materials and connection to nature

Class **G**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Defer: present single-room representation or source/application validation is insufficient for the specialized decision. Do not extrapolate home/office heuristics to clinical, public or multi-zone specifications.

Relevance: Specialized/outside current scope. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Independent functional zones, specialist occupancy/clinical brief, food-display assessment or validated semantic-differential workflow.

Conflicts: apply C19; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R055 (B01, 137): Hospice atmosphere needs intimacy and comfort → Consider subtle sensory stimulation, natural materials and connection to nature

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-068 — Avoid large distracting stair patterns and distinguish step boundaries

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C05, C19; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R056 (B01, 132): Older occupants use stairs → Avoid large distracting stair patterns and distinguish step boundaries

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-069 — Prefer matt glare-free appearance; independently assess slip resistance

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C04, C14; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R057 (B01, 132): Older occupants and polished flooring → Prefer matt glare-free appearance; independently assess slip resistance
- B12-R015 (B12, Ch 1, PDF p. 28; Ch 13, PDF pp. 365–368): Walking surface is polished or may be wet → Verify product-specific slip resistance in intended conditions; consider honed or textured alternatives without assuming safety.

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-070 — Increase meaningful figure-ground distinction and differentiate functional areas

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C05, C19; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R058 (B01, 132–133): Older occupants need to recognize objects and routes → Increase meaningful figure-ground distinction and differentiate functional areas

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-071 — Consider moderately stronger colour accents

Class **G**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Defer: present single-room representation or source/application validation is insufficient for the specialized decision. Do not extrapolate home/office heuristics to clinical, public or multi-zone specifications.

Relevance: Specialized/outside current scope. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Independent functional zones, specialist occupancy/clinical brief, food-display assessment or validated semantic-differential workflow.

Conflicts: apply C06; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R059 (B01, 142): Desired sociable restaurant atmosphere → Consider moderately stronger colour accents

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-072 — Choose restrained colour nuances and materials

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C03, C06; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R060 (B01, 142): Desired elegant and quiet atmosphere → Choose restrained colour nuances and materials

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-073 — Consider sea-associated cool nuances, based on client preference

Class **G**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Defer: present single-room representation or source/application validation is insufficient for the specialized decision. Do not extrapolate home/office heuristics to clinical, public or multi-zone specifications.

Relevance: Specialized/outside current scope. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Independent functional zones, specialist occupancy/clinical brief, food-display assessment or validated semantic-differential workflow.

Conflicts: apply C01, C17; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R061 (B01, 142): Seafood concept and desired freshness → Consider sea-associated cool nuances, based on client preference

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-074 — Consider warm red/orange/yellow or fresh greens; test food and skin appearance

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C06; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R062 (B01, 143): Dining palette intended to support food presentation → Consider warm red/orange/yellow or fresh greens; test food and skin appearance

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-075 — Consider blue-green accents and complementary contrasts

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C06; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R063 (B01, 143): Food display needs contrasting background → Consider blue-green accents and complementary contrasts

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-076 — Consider differentiated lighting around tables and accent lighting

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C01, C17; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R064 (B01, 143): Flat lighting or lack of intimacy → Consider differentiated lighting around tables and accent lighting

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-077 — Assess occupant wishes, room use and relationships between rooms rather than generic style prescription

Class **C**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Useful conditional elicitation, but defer additional interview branches until their downstream decisions and scope are specified. Existing preference/room questions overlap only partly; no new implementation credit.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Proposed contextual fields: cultural meaning, shared-user priorities, desired message, visual-reference difficulty, site/visit and lighting inventory as appropriate.

Conflicts: apply C07; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R065 (B01, 145–146): Living space colour concept requested → Assess occupant wishes, room use and relationships between rooms rather than generic style prescription

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-078 — Use seven-point semantic differential to record existing and desired impressions

Class **G**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Defer: present single-room representation or source/application validation is insufficient for the specialized decision. Do not extrapolate home/office heuristics to clinical, public or multi-zone specifications.

Relevance: Specialized/outside current scope. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Independent functional zones, specialist occupancy/clinical brief, food-display assessment or validated semantic-differential workflow.

Conflicts: apply C07, C17; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R066 (B01, 77–81): Existing room assessment or target atmosphere requested → Use seven-point semantic differential to record existing and desired impressions

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-079 — Prepare surface/material schedule and seek user acceptance before finalization

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C17; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B01-R068 (B01, 78–81): Concept palette selected → Prepare surface/material schedule and seek user acceptance before finalization

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-080 — Offer visual references or a sketch-based preference exercise

Class **C**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Useful conditional elicitation, but defer additional interview branches until their downstream decisions and scope are specified. Existing preference/room questions overlap only partly; no new implementation credit.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Proposed contextual fields: cultural meaning, shared-user priorities, desired message, visual-reference difficulty, site/visit and lighting inventory as appropriate.

Conflicts: apply C07; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B02-R001 (B02, 13–14): Client struggles to describe desired atmosphere verbally → Offer visual references or a sketch-based preference exercise

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-081 — Investigate local material character, light, climate and cultural history

Class **C**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Useful conditional elicitation, but defer additional interview branches until their downstream decisions and scope are specified. Existing preference/room questions overlap only partly; no new implementation credit.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Proposed contextual fields: cultural meaning, shared-user priorities, desired message, visual-reference difficulty, site/visit and lighting inventory as appropriate.

Conflicts: apply C07; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B02-R002 (B02, 15): Regional identity is requested → Investigate local material character, light, climate and cultural history

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-082 — Consider richer colour and texture combinations, subject to visual comfort and user feedback

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C06; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B02-R004 (B02, 100–101): Intended ambience is deliberately expressive → Consider richer colour and texture combinations, subject to visual comfort and user feedback

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-083 — Ask what meaning the designer and occupants want to convey

Class **C**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Useful conditional elicitation, but defer additional interview branches until their downstream decisions and scope are specified. Existing preference/room questions overlap only partly; no new implementation credit.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Proposed contextual fields: cultural meaning, shared-user priorities, desired message, visual-reference difficulty, site/visit and lighting inventory as appropriate.

Conflicts: apply C07; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B02-R005 (B02, 99–101): A design is intended to communicate a concept → Ask what meaning the designer and occupants want to convey

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-084 — Evaluate separate palettes for each zone

Class **G**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Defer: present single-room representation or source/application validation is insufficient for the specialized decision. Do not extrapolate home/office heuristics to clinical, public or multi-zone specifications.

Relevance: Specialized/outside current scope. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Independent functional zones, specialist occupancy/clinical brief, food-display assessment or validated semantic-differential workflow.

Conflicts: apply C06; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B02-R006 (B02, 121–122): Shared activity zones and focused work zones differ → Evaluate separate palettes for each zone

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-085 — Consider a restrained architectural base with flexible personal accents

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C06; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B02-R008 (B02, 122–123): Occupants want to personalize workspaces → Consider a restrained architectural base with flexible personal accents

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-086 — Translate organizational values into a coherent design rather than relying on literal symbols alone

Class **C**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Useful conditional elicitation, but defer additional interview branches until their downstream decisions and scope are specified. Existing preference/room questions overlap only partly; no new implementation credit.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Proposed contextual fields: cultural meaning, shared-user priorities, desired message, visual-reference difficulty, site/visit and lighting inventory as appropriate.

Conflicts: apply C06; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B02-R009 (B02, 121–123): Brand identity is required → Translate organizational values into a coherent design rather than relying on literal symbols alone

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-087 — Elicit essential, valuable and optional requirements

Class **B**. Prior: not_implemented; now: partially_implemented. Decision: **New scoped mapping**.

Merge source traceability into an already appropriate inquiry/evaluation/guard, or share one new advisory with equivalent intent. Do not duplicate recommendation votes. Only listed source branches receive credit.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing priorities, retained-surface fields, mood, digital comparison context; visual_difficulty for fine-detail review.

Conflicts: apply C01, C17; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B02-R012 (B02, 220–221): User priorities are unclear → Elicit essential, valuable and optional requirements

Mapped productions: ask-spatial_priority, ask-mood_priority, ask-composition_priority. Tests/workflow evidence: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires, tests/test_knowledge_completion.py::test_merged_source_links_have_firing_witnesses, tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-088 — Compare their relative importance and explain the chosen trade-off

Class **B**. Prior: not_implemented; now: advisory_only. Decision: **New scoped mapping**.

Merge source traceability into an already appropriate inquiry/evaluation/guard, or share one new advisory with equivalent intent. Do not duplicate recommendation votes. Only listed source branches receive credit.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing priorities, retained-surface fields, mood, digital comparison context; visual_difficulty for fine-detail review.

Conflicts: apply C01, C17; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B02-R013 (B02, 220–221): Requirements conflict → Compare their relative importance and explain the chosen trade-off

Mapped productions: opposite-goals. Tests/workflow evidence: tests/test_knowledge_completion.py::test_merged_source_links_have_firing_witnesses, tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-089 — Record daylight variation by time, season and context

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C11; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B02-R015 (B02, 313): Daylight conditions are being assessed → Record daylight variation by time, season and context

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-090 — Assess task size, illumination and contrast together

Class **B**. Prior: not_implemented; now: advisory_only. Decision: **New scoped mapping**.

Merge source traceability into an already appropriate inquiry/evaluation/guard, or share one new advisory with equivalent intent. Do not duplicate recommendation votes. Only listed source branches receive credit.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing priorities, retained-surface fields, mood, digital comparison context; visual_difficulty for fine-detail review.

Conflicts: apply C01, C17; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B02-R019 (B02, 312–313): Visual task requires fine detail → Assess task size, illumination and contrast together

Mapped productions: visual-detail-review. Tests/workflow evidence: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires. Real CLIPS regression/witness tests listed.

## MR-091 — Preserve access and view where compatible with comfort and task performance

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C11; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B02-R020 (B02, 314): Daylight access is desired → Preserve access and view where compatible with comfort and task performance

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-092 — Consider visually distinguishable fixture and background colours

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C05; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B02-R022 (B02, 337–338): Fixture blends with background and boundary recognition is important → Consider visually distinguishable fixture and background colours

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-093 — Introduce appropriate contrast and check on-site visibility

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C05; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B02-R023 (B02, 341–342): Wall-floor boundary is difficult to recognize → Introduce appropriate contrast and check on-site visibility

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-094 — Flag transition for visibility and safety review

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C05; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B02-R024 (B02, 338): Step or change of floor level is difficult to see → Flag transition for visibility and safety review

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-095 — Review surface reflectance and lighting distribution before indiscriminately reducing daylight

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C04; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B02-R026 (B02, 341–343): Light-sensitive user experiences excessive reflected brightness → Review surface reflectance and lighting distribution before indiscriminately reducing daylight

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-096 — Consider contrasting switch plates

Class **A**. Prior: not_implemented; now: advisory_only. Decision: **New scoped mapping**.

Implement a scoped practical recommendation from an explicit observation. Qualify appearance claims and preserve alternative treatments; do not add aesthetic votes for advisory text.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Reported visual difficulty, explicit composition preference, task location, substrate condition, daylight obstruction or exterior/courtyard observations (see rule input inventory).

Conflicts: apply C05; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B02-R028 (B02, 342): Light switches blend into walls and are hard to locate → Consider contrasting switch plates

Mapped productions: controls-visibility-review. Tests/workflow evidence: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires. Real CLIPS regression/witness tests listed.

## MR-097 — Consider contrast and low-reflection finish; flag professional safety review

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C05, C14, C19; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B02-R029 (B02, 342): Bathroom fixture or bench is hard to distinguish from adjacent surfaces → Consider contrast and low-reflection finish; flag professional safety review

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-098 — Record windows, lighting, floor, walls, furnishings, edges, colour/contrast, obstacles and visit conditions

Class **C**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Useful conditional elicitation, but defer additional interview branches until their downstream decisions and scope are specified. Existing preference/room questions overlap only partly; no new implementation credit.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Proposed contextual fields: cultural meaning, shared-user priorities, desired message, visual-reference difficulty, site/visit and lighting inventory as appropriate.

Conflicts: apply C17; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B02-R030 (B02, 338, Fig. 19.1): Renovating existing room for visual needs → Record windows, lighting, floor, walls, furnishings, edges, colour/contrast, obstacles and visit conditions

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-099 — Consider a restrained background that highlights them

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C07; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B02-R031 (B02, 439, Table 25.2): Culturally meaningful objects or textiles are intended focal features → Consider a restrained background that highlights them

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-100 — Explore meaningful local patterns, art and materials rather than imposing a stock ethnic palette

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C07; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B02-R032 (B02, 438–440, Tables 25.1–25.3): User seeks contemporary expression of tradition → Explore meaningful local patterns, art and materials rather than imposing a stock ethnic palette

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-101 — Consider palettes with related tone characteristics, without requiring identical hue

Class **D**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Proposed role/area, adjacency, tonal-relationship, visual-weight or palette-size objectives; for MR-174 matched near/far daylight-factor observations.

Conflicts: apply C01, C17; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B03-R001 (B03, 20–21): Similar tonal composition desired → Consider palettes with related tone characteristics, without requiring identical hue

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-102 — Consider combinations with distinct tonal characteristics

Class **D**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Proposed role/area, adjacency, tonal-relationship, visual-weight or palette-size objectives; for MR-174 matched near/far daylight-factor observations.

Conflicts: apply C01, C17; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B03-R002 (B03, 20–21): Contrasting tonal composition desired → Consider combinations with distinct tonal characteristics

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-103 — Select candidates matching the relevant tonal tendency

Class **D**. Prior: not_implemented; now: partially_implemented. Decision: **New scoped mapping**.

Use versioned digital comparison parameters in CLIPS for an explicitly requested tendency. Neutral hues and threshold boundaries remain unknown. Numeric cutoffs are prototype interpretations, not cited standards.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: tone_goal / colour_relationship / composition_priority; candidate wall and accent sRGB-derived L*, C*, hue.

Conflicts: apply C01, C17; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B03-R003 (B03, 20–21): A bright, dark, pale or deep tonal objective is specified → Select candidates matching the relevant tonal tendency

Mapped productions: tone-objective-fit. Tests/workflow evidence: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires. Real CLIPS regression/witness tests listed.

## MR-104 — Permit variation in lightness and intensity

Class **D**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Proposed role/area, adjacency, tonal-relationship, visual-weight or palette-size objectives; for MR-174 matched near/far daylight-factor observations.

Conflicts: apply C01, C17; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B03-R004 (B03, 20–21): Mixed tonal composition desired → Permit variation in lightness and intensity

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-105 — Allow designer-reviewed alternatives rather than rejecting all unconventional combinations

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C01, C17; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B03-R005 (B03, 18–21): Conventional harmony categories do not meet the design objective → Allow designer-reviewed alternatives rather than rejecting all unconventional combinations

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-106 — Evaluate appearance separately for each medium

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C08, C20; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B03-R008 (B03, 22–23): Transparent and opaque finishes are being compared → Evaluate appearance separately for each medium

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-107 — Retrieve records of matching palette size; preserve source ID

Class **D**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Proposed role/area, adjacency, tonal-relationship, visual-weight or palette-size objectives; for MR-174 matched near/far daylight-factor observations.

Conflicts: apply C08; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B03-R012 (B03, 12, 26–257): Two, three or four candidate colours are requested → Retrieve records of matching palette size; preserve source ID

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-108 — Consider it as a candidate subject to other design requirements

Class **D**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Proposed role/area, adjacency, tonal-relationship, visual-weight or palette-size objectives; for MR-174 matched near/far daylight-factor observations.

Conflicts: apply C08; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B03-R014 (B03, 22–24): A source combination contains a fixed material-compatible colour → Consider it as a candidate subject to other design requirements

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-109 — Do not merge nominal identities; compare against a common surround

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C09; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B04-R003 (B04, 2): Two different samples appear similar → Do not merge nominal identities; compare against a common surround

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-110 — Ask for adjacent wall, ceiling, floor or furniture colours as applicable

Class **B**. Prior: not_implemented; now: partially_implemented. Decision: **New scoped mapping**.

Merge source traceability into an already appropriate inquiry/evaluation/guard, or share one new advisory with equivalent intent. Do not duplicate recommendation votes. Only listed source branches receive credit.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing priorities, retained-surface fields, mood, digital comparison context; visual_difficulty for fine-detail review.

Conflicts: apply C17; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B04-R006 (B04, 9–10): Surrounding colour data is unknown → Ask for adjacent wall, ceiling, floor or furniture colours as applicable

Mapped productions: ask-retained_wall, ask-retained_ceiling, ask-retained_floor, ask-retained_accent. Tests/workflow evidence: tests/test_knowledge_completion.py::test_merged_source_links_have_firing_witnesses, tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-111 — Flag possible transient after-image; review viewing sequence if relevant

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C20; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B04-R007 (B04, 3): A strongly coloured field is viewed for a sustained period before a neutral field → Flag possible transient after-image; review viewing sequence if relevant

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-112 — Distinguish after-image review from simultaneous adjacency review; avoid changing nominal colour automatically

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C20; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B04-R008 (B04, 3): Observer reports an apparent colour change after shifting gaze → Distinguish after-image review from simultaneous adjacency review; avoid changing nominal colour automatically

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-113 — Do not treat additive RGB arithmetic as a paint mixing formula; request actual pigment/finish samples

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C09; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B04-R009 (B04, 5–6): User requests a physical pigment mixture from digital colour values → Do not treat additive RGB arithmetic as a paint mixing formula; request actual pigment/finish samples

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-114 — Use an appropriate additive-light model if sufficient data exist, rather than a pigment model

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C09; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B04-R010 (B04, 5–6): Projected light colours are mixed → Use an appropriate additive-light model if sufficient data exist, rather than a pigment model

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-115 — Consider an intermediate-looking colour and overlap geometry; compare visual alternatives

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C05, C20; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B04-R011 (B04, 4–5, 13): An apparent transparent overlay is desired using opaque colours → Consider an intermediate-looking colour and overlap geometry; compare visual alternatives

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-116 — Reassess balance against both parents, rather than assuming a numerical midpoint

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C20; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B04-R012 (B04, 6–7): A perceived mixture is adjusted toward one parent colour → Reassess balance against both parents, rather than assuming a numerical midpoint

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-117 — Explore intermediate colours and softer perceived boundaries where function permits

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C05, C20; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B04-R013 (B04, 7–8): A continuous/connected visual reading is desired → Explore intermediate colours and softer perceived boundaries where function permits

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-118 — Compare stronger boundaries and alternative colour placement

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C05, C20; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B04-R014 (B04, 7–8, 12): A visually separated or layered appearance is desired → Compare stronger boundaries and alternative colour placement

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-119 — Re-evaluate the entire pattern appearance before acceptance

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C20; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B04-R016 (B04, 8, 11): One recurring colour in a pattern is changed → Re-evaluate the entire pattern appearance before acceptance

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-120 — Compare arrangements of overlapping forms and intermediate colour boundaries; label effect perceptual

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C20; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B04-R018 (B04, 6–8, 12–13): A decorative depth or layering illusion is proposed → Compare arrangements of overlapping forms and intermediate colour boundaries; label effect perceptual

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-121 — Consider a restricted neutral value range; maintain task contrast

Class **D**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Proposed role/area, adjacency, tonal-relationship, visual-weight or palette-size objectives; for MR-174 matched near/far daylight-factor observations.

Conflicts: apply C05; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B05-R001 (B05, 11, 13): Quiet restrained atmosphere desired → Consider a restricted neutral value range; maintain task contrast

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-122 — Consider monochromatic hues with value/intensity variation

Class **D**. Prior: not_implemented; now: partially_implemented. Decision: **New scoped mapping**.

Use versioned digital comparison parameters in CLIPS for an explicitly requested tendency. Neutral hues and threshold boundaries remain unknown. Numeric cutoffs are prototype interpretations, not cited standards.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: tone_goal / colour_relationship / composition_priority; candidate wall and accent sRGB-derived L*, C*, hue.

Conflicts: apply C05; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B05-R002 (B05, 13): Subtle variation within one family desired → Consider monochromatic hues with value/intensity variation

Mapped productions: colour-relationship-fit. Tests/workflow evidence: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires. Real CLIPS regression/witness tests listed.

## MR-123 — Consider analogous families

Class **D**. Prior: not_implemented; now: partially_implemented. Decision: **New scoped mapping**.

Use versioned digital comparison parameters in CLIPS for an explicitly requested tendency. Neutral hues and threshold boundaries remain unknown. Numeric cutoffs are prototype interpretations, not cited standards.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: tone_goal / colour_relationship / composition_priority; candidate wall and accent sRGB-derived L*, C*, hue.

Conflicts: apply C01, C17; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B05-R003 (B05, 13): Related colour variation desired → Consider analogous families

Mapped productions: colour-relationship-fit. Tests/workflow evidence: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires. Real CLIPS regression/witness tests listed.

## MR-124 — Consider complementary pairs with sufficient contrast

Class **D**. Prior: not_implemented; now: partially_implemented. Decision: **New scoped mapping**.

Use versioned digital comparison parameters in CLIPS for an explicitly requested tendency. Neutral hues and threshold boundaries remain unknown. Numeric cutoffs are prototype interpretations, not cited standards.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: tone_goal / colour_relationship / composition_priority; candidate wall and accent sRGB-derived L*, C*, hue.

Conflicts: apply C06; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B05-R004 (B05, 13): Strong focal impact desired → Consider complementary pairs with sufficient contrast

Mapped productions: colour-relationship-fit. Tests/workflow evidence: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires. Real CLIPS regression/witness tests listed.

## MR-125 — Consider softened or deeper complementary nuances

Class **A**. Prior: not_implemented; now: advisory_only. Decision: **New scoped mapping**.

Implement a scoped practical recommendation from an explicit observation. Qualify appearance claims and preserve alternative treatments; do not add aesthetic votes for advisory text.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Reported visual difficulty, explicit composition preference, task location, substrate condition, daylight obstruction or exterior/courtyard observations (see rule input inventory).

Conflicts: apply C05, C06; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B05-R005 (B05, 13): Complementary harmony desired but calm atmosphere required → Consider softened or deeper complementary nuances

Mapped productions: calm-complementary-allocation. Tests/workflow evidence: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires. Real CLIPS regression/witness tests listed.

## MR-126 — Treat emotional associations as separate candidates

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C06, C07; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B05-R007 (B05, 11–12): Two shades of one hue differ in value or saturation → Treat emotional associations as separate candidates

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-127 — Consider a smaller range of relative lightness

Class **D**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Proposed role/area, adjacency, tonal-relationship, visual-weight or palette-size objectives; for MR-174 matched near/far daylight-factor observations.

Conflicts: apply C03, C05, C06; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B05-R009 (B05, 11): Calm restrained look desired → Consider a smaller range of relative lightness

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-128 — Review suitability of palette for their needs and preferences

Class **C**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Useful conditional elicitation, but defer additional interview branches until their downstream decisions and scope are specified. Existing preference/room questions overlap only partly; no new implementation credit.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Proposed contextual fields: cultural meaning, shared-user priorities, desired message, visual-reference difficulty, site/visit and lighting inventory as appropriate.

Conflicts: apply C07; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B05-R018 (B05, 62): Target occupants identified → Review suitability of palette for their needs and preferences

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-129 — Consider compatible options within the same mood; reassess whole palette

Class **D**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Proposed role/area, adjacency, tonal-relationship, visual-weight or palette-size objectives; for MR-174 matched near/far daylight-factor observations.

Conflicts: apply C08; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B05-R019 (B05, 63–64): Additional colours requested → Consider compatible options within the same mood; reassess whole palette

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-130 — Do not impose a universal count; choose according to design objective

Class **D**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Proposed role/area, adjacency, tonal-relationship, visual-weight or palette-size objectives; for MR-174 matched near/far daylight-factor observations.

Conflicts: apply C08; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B05-R020 (B05, 64): Palette size unspecified → Do not impose a universal count; choose according to design objective

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-131 — Compare samples against a neutral grey background, then actual surroundings

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C09, C17; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B05-R022 (B05, 63): Colour matching comparison requested → Compare samples against a neutral grey background, then actual surroundings

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-132 — Consider deeper wine/burgundy nuances

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C07; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B05-R024 (B05, 22): Refined red requested → Consider deeper wine/burgundy nuances

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-133 — Consider muted pink or mauve; confirm occupant preference

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C07; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B05-R025 (B05, 24–25): Soft romantic pink desired → Consider muted pink or mauve; confirm occupant preference

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-134 — Consider peach, apricot, coral or softer orange nuances

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C07; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B05-R026 (B05, 28–30): Friendly warmth desired → Consider peach, apricot, coral or softer orange nuances

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-135 — Consider pale warm yellow; more vivid yellow for localized impact

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C07; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B05-R027 (B05, 32–34): Cheerful atmosphere desired → Consider pale warm yellow; more vivid yellow for localized impact

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-136 — Consider tan, clay, brown or terracotta; assess actual materials

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C07; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B05-R028 (B05, 36–38): Grounded earthy identity desired → Consider tan, clay, brown or terracotta; assess actual materials

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-137 — Consider subdued blue; distinguish navy from bright/electric blue

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C07; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B05-R029 (B05, 40–42): Trust or quiet associated with blue → Consider subdued blue; distinguish navy from bright/electric blue

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-138 — Consider mint, foliage green or blue-green; verify nuance

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C07; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B05-R030 (B05, 44–46): Fresh natural atmosphere desired → Consider mint, foliage green or blue-green; verify nuance

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-139 — Consider blue-leaning or deep purple as context-dependent options

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C07; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B05-R031 (B05, 48–49): Contemplative or regal character desired → Consider blue-leaning or deep purple as context-dependent options

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-140 — Consider beige, grey, taupe; distinguish warm and cool undertones

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C07; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B05-R032 (B05, 51–52): Timeless neutral atmosphere desired → Consider beige, grey, taupe; distinguish warm and cool undertones

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-141 — Consider warming contrast or tinted whites where suitable

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C07; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B05-R033 (B05, 55–56): White interior feels stark and unwelcoming → Consider warming contrast or tinted whites where suitable

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-142 — Consider relief through other colours and review light/contrast

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C03; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B05-R034 (B05, 59–61): Black-heavy interior feels oppressive → Consider relief through other colours and review light/contrast

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-143 — Retrieve candidate palette characteristics; do not guarantee emotional effect

Class **B**. Prior: not_implemented; now: partially_implemented. Decision: **New scoped mapping**.

Merge source traceability into an already appropriate inquiry/evaluation/guard, or share one new advisory with equivalent intent. Do not duplicate recommendation votes. Only listed source branches receive credit.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing priorities, retained-surface fields, mood, digital comparison context; visual_difficulty for fine-detail review.

Conflicts: apply C07; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B05-R035 (B05, 65–115): Desired atmosphere matches a named mood profile → Retrieve candidate palette characteristics; do not guarantee emotional effect

Mapped productions: mood-quiet, mood-earthy, mood-drama, mood-energy. Tests/workflow evidence: tests/test_acceptance.py, tests/test_engine.py, tests/test_knowledge_completion.py::test_merged_source_links_have_firing_witnesses, tests/test_production_coverage.py. Real CLIPS regression/witness tests listed.

## MR-144 — Consider brand colours and differentiation as soft constraints; maintain function

Class **C**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Useful conditional elicitation, but defer additional interview branches until their downstream decisions and scope are specified. Existing preference/room questions overlap only partly; no new implementation credit.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Proposed contextual fields: cultural meaning, shared-user priorities, desired message, visual-reference difficulty, site/visit and lighting inventory as appropriate.

Conflicts: apply C06; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B05-R036 (B05, 8–10, 62): Commercial client has a defined brand message → Consider brand colours and differentiation as soft constraints; maintain function

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-145 — Identify surfaces and objects to illuminate before selecting luminaires

Class **C**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Useful conditional elicitation, but defer additional interview branches until their downstream decisions and scope are specified. Existing preference/room questions overlap only partly; no new implementation credit.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Proposed contextual fields: cultural meaning, shared-user priorities, desired message, visual-reference difficulty, site/visit and lighting inventory as appropriate.

Conflicts: apply C10; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B06-R001 (B06, 3–5): Lighting design not established → Identify surfaces and objects to illuminate before selecting luminaires

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-146 — Assess surface luminance and surroundings, not just incident lux

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C03; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B06-R002 (B06, 11–12, 43–44): User wants brighter appearance → Assess surface luminance and surroundings, not just incident lux

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-147 — Consider balanced ambient lighting with restrained focal contrast

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C03; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B06-R007 (B06, 27–29): Desired atmosphere is quiet → Consider balanced ambient lighting with restrained focal contrast

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-148 — Consider focal illumination relative to ambient

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C01, C17; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B06-R008 (B06, 27–29, 226): Feature requires visual emphasis → Consider focal illumination relative to ambient

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-149 — Consider controlled sparkle; screen for glare

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C03; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B06-R009 (B06, 27–29, 53–55): Festive or decorative highlights desired → Consider controlled sparkle; screen for glare

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-150 — Evaluate perimeter and vertical surface illumination

Class **A**. Prior: not_implemented; now: advisory_only. Decision: **New scoped mapping**.

Implement a scoped practical recommendation from an explicit observation. Qualify appearance claims and preserve alternative treatments; do not add aesthetic votes for advisory text.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Reported visual difficulty, explicit composition preference, task location, substrate condition, daylight obstruction or exterior/courtyard observations (see rule input inventory).

Conflicts: apply C03; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B06-R010 (B06, 30–32): Room should appear larger → Evaluate perimeter and vertical surface illumination

Mapped productions: spatial-perimeter-lighting. Tests/workflow evidence: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires. Real CLIPS regression/witness tests listed.

## MR-151 — Support facial clarity with appropriate general illumination

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C01, C17; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B06-R011 (B06, 30): Public interaction is desired → Support facial clarity with appropriate general illumination

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-152 — Consider selective nonuniform lighting while retaining safe visibility

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C03; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B06-R012 (B06, 30–33, 227–229): Intimacy is desired → Consider selective nonuniform lighting while retaining safe visibility

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-153 — Review interreflection, surface distribution and focal light

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C03; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B06-R016 (B06, 44–45): Large light surfaces reduce intended dramatic contrast → Review interreflection, surface distribution and focal light
- B12-R009 (B12, Ch 15, PDF p. 476): Indirect lighting is planned using ceiling as reflector → Assess ceiling reflectance, surface smoothness and obstructions.

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-154 — Consider grazing light

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C20; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B06-R017 (B06, 45–46): Rough material texture should be emphasized → Consider grazing light

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-155 — Consider diffuse frontal wash rather than grazing

Class **A**. Prior: not_implemented; now: advisory_only. Decision: **New scoped mapping**.

Implement a scoped practical recommendation from an explicit observation. Qualify appearance claims and preserve alternative treatments; do not add aesthetic votes for advisory text.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Reported visual difficulty, explicit composition preference, task location, substrate condition, daylight obstruction or exterior/courtyard observations (see rule input inventory).

Conflicts: apply C20; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B06-R018 (B06, 46): Smooth wall imperfections should be minimized → Consider diffuse frontal wash rather than grazing

Mapped productions: diffuse-wall-imperfections. Tests/workflow evidence: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires. Real CLIPS regression/witness tests listed.

## MR-156 — Consider diffuse fill to soften excessive shadows

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C20; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B06-R019 (B06, 46–49): Fine surface detail must be visible → Consider diffuse fill to soften excessive shadows

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-157 — Investigate direction, luminance, area and position, not wattage alone

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C04; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B06-R020 (B06, 49–53): Glare reported → Investigate direction, luminance, area and position, not wattage alone

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-158 — Flag possible colour distortion; test alternative sources

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C10; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B06-R023 (B06, 56–58): Source spectrum lacks wavelengths important to a material → Flag possible colour distortion; test alternative sources

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-159 — Request source data; compare samples under spectrally distinct lights

Class **C**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Useful conditional elicitation, but defer additional interview branches until their downstream decisions and scope are specified. Existing preference/room questions overlap only partly; no new implementation credit.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Proposed contextual fields: cultural meaning, shared-user priorities, desired message, visual-reference difficulty, site/visit and lighting inventory as appropriate.

Conflicts: apply C10; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B06-R027 (B06, 61): Lighting is unknown → Request source data; compare samples under spectrally distinct lights

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-160 — Consider warm white with suitable light distribution and quantity

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C03, C10; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B06-R028 (B06, 60–61): Warm relaxed atmosphere desired → Consider warm white with suitable light distribution and quantity

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-161 — Consider neutral/cooler white as candidate and verify task visibility

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C03, C10; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B06-R029 (B06, 60–61): Visual clarity desired → Consider neutral/cooler white as candidate and verify task visibility

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-162 — Check colour consistency and sample appearance

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C10; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B06-R034 (B06, 129–132): Multiple LED luminaires illuminate adjacent surfaces → Check colour consistency and sample appearance

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-163 — Consider suitable wallwash/perimeter lighting

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C01, C17; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B06-R035 (B06, 209–212): Walls look patchy due to unintended downlight scallops → Consider suitable wallwash/perimeter lighting

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-164 — Consider task-ambient lighting with adequate local illuminance

Class **A**. Prior: not_implemented; now: advisory_only. Decision: **New scoped mapping**.

Implement a scoped practical recommendation from an explicit observation. Qualify appearance claims and preserve alternative treatments; do not add aesthetic votes for advisory text.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Reported visual difficulty, explicit composition preference, task location, substrate condition, daylight obstruction or exterior/courtyard observations (see rule input inventory).

Conflicts: apply C01, C17; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B06-R036 (B06, 214–215): Fixed detailed task location → Consider task-ambient lighting with adequate local illuminance

Mapped productions: fixed-task-lighting. Tests/workflow evidence: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires. Real CLIPS regression/witness tests listed.

## MR-165 — Consider flexible or general-ambient distribution

Class **A**. Prior: not_implemented; now: advisory_only. Decision: **New scoped mapping**.

Implement a scoped practical recommendation from an explicit observation. Qualify appearance claims and preserve alternative treatments; do not add aesthetic votes for advisory text.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Reported visual difficulty, explicit composition preference, task location, substrate condition, daylight obstruction or exterior/courtyard observations (see rule input inventory).

Conflicts: apply C01, C17; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B06-R037 (B06, 214–215): Task location changes frequently → Consider flexible or general-ambient distribution

Mapped productions: flexible-task-lighting. Tests/workflow evidence: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires. Real CLIPS regression/witness tests listed.

## MR-166 — Flag review of efficiency, brightness and glare; do not automatically reject

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C04, C12; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B06-R038 (B06, 236–237): Task-oriented room surface reflectance outside source guideline → Flag review of efficiency, brightness and glare; do not automatically reject

Mapped productions: computer-lrv. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-167 — Request measurement or photometric calculation before compliance claim

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C17; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B06-R039 (B06, 234–247): Task illuminance unknown or unverified → Request measurement or photometric calculation before compliance claim

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-168 — distinguish direct sun from diffuse sky

Class **C**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Useful conditional elicitation, but defer additional interview branches until their downstream decisions and scope are specified. Existing preference/room questions overlap only partly; no new implementation credit.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Proposed contextual fields: cultural meaning, shared-user priorities, desired message, visual-reference difficulty, site/visit and lighting inventory as appropriate.

Conflicts: apply C11; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B07-R001 (B07, Different brightness and shadow characteristics; pp. 77–87,100): Daylight assessed → distinguish direct sun from diffuse sky

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-169 — ask for site and occupancy period before predicting solar exposure

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C11; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B07-R002 (B07, Sun path depends on location and time; pp. 78–80,100): Orientation known but time or latitude unknown → ask for site and occupancy period before predicting solar exposure

Mapped productions: east-west-inquiry. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-170 — assess local obstruction by affected room/window

Class **A**. Prior: not_implemented; now: advisory_only. Decision: **New scoped mapping**.

Implement a scoped practical recommendation from an explicit observation. Qualify appearance claims and preserve alternative treatments; do not add aesthetic votes for advisory text.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Reported visual difficulty, explicit composition preference, task location, substrate condition, daylight obstruction or exterior/courtyard observations (see rule input inventory).

Conflicts: apply C11; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B07-R003 (B07, Microclimate varies over site; pp. 90–93): Nearby buildings or trees obscure sky → assess local obstruction by affected room/window

Mapped productions: exterior-obstruction-review. Tests/workflow evidence: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires. Real CLIPS regression/witness tests listed.

## MR-171 — assess reflected daylight contribution and potential glare

Class **A**. Prior: not_implemented; now: advisory_only. Decision: **New scoped mapping**.

Implement a scoped practical recommendation from an explicit observation. Qualify appearance claims and preserve alternative treatments; do not add aesthetic votes for advisory text.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Reported visual difficulty, explicit composition preference, task location, substrate condition, daylight obstruction or exterior/courtyard observations (see rule input inventory).

Conflicts: apply C04, C11; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B07-R004 (B07, Obstruction can also reflect useful light; pp. 93,204): Bright exterior wall is visible → assess reflected daylight contribution and potential glare

Mapped productions: bright-exterior-reflection. Tests/workflow evidence: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires. Real CLIPS regression/witness tests listed.

## MR-172 — flag possible spectral colour bias and inspect samples in situ

Class **A**. Prior: not_implemented; now: advisory_only. Decision: **New scoped mapping**.

Implement a scoped practical recommendation from an explicit observation. Qualify appearance claims and preserve alternative treatments; do not add aesthetic votes for advisory text.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Reported visual difficulty, explicit composition preference, task location, substrate condition, daylight obstruction or exterior/courtyard observations (see rule input inventory).

Conflicts: apply C11; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B07-R005 (B07, Natural surfaces alter reflected spectrum; pp. 235–236): Vegetation or coloured exterior surface reflects into room → flag possible spectral colour bias and inspect samples in situ

Mapped productions: exterior-colour-cast. Tests/workflow evidence: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires. Real CLIPS regression/witness tests listed.

## MR-173 — do not apply European seasonal north/south assumptions; use local sun-path evidence

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C11; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B07-R007 (B07, Regional solar geometry matters; pp. 23–24,78–80; local adaptation): Tropical site → do not apply European seasonal north/south assumptions; use local sun-path evidence

Mapped productions: local-sun. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-174 — flag uneven distribution for review

Class **D**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Proposed role/area, adjacency, tonal-relationship, visual-weight or palette-size objectives; for MR-174 matched near/far daylight-factor observations.

Conflicts: apply C11; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B07-R011 (B07, Historical good-target ratio below 3; p. 188; do not reject on this alone): Sidelit brightest-half / darkest-half average DF ratio >=3 → flag uneven distribution for review

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-175 — require matched indoor/outdoor horizontal illuminance under diffuse sky

Class **B**. Prior: partially_implemented; now: partially_implemented. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C11; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B07-R012 (B07, DF = 100 Ei/Eo; p. 148): Daylight factor is requested → require matched indoor/outdoor horizontal illuminance under diffuse sky

Mapped productions: validated-daylight-factor. Tests/workflow evidence: tests/test_acceptance.py, tests/test_engine.py, tests/test_production_coverage.py. Real CLIPS regression/witness tests listed.

## MR-176 — do not label simple illuminance ratio a standard diffuse DF

Class **B**. Prior: partially_implemented; now: partially_implemented. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C11; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B07-R013 (B07, Measurement context; pp. 143,148; implementation safeguard): Outdoor light is direct sun or electric lighting is on → do not label simple illuminance ratio a standard diffuse DF

Mapped productions: unvalidated-light-ratio. Tests/workflow evidence: tests/test_acceptance.py, tests/test_engine.py, tests/test_production_coverage.py. Real CLIPS regression/witness tests listed.

## MR-177 — assess width/height, wall reflectance and obstructions

Class **A**. Prior: not_implemented; now: advisory_only. Decision: **New scoped mapping**.

Implement a scoped practical recommendation from an explicit observation. Qualify appearance claims and preserve alternative treatments; do not add aesthetic votes for advisory text.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Reported visual difficulty, explicit composition preference, task location, substrate condition, daylight obstruction or exterior/courtyard observations (see rule input inventory).

Conflicts: apply C11; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B07-R014 (B07, Geometry and reflected paths govern performance; pp. 118–125,128): Courtyard/lightwell supplies daylight → assess width/height, wall reflectance and obstructions

Mapped productions: courtyard-light-path. Tests/workflow evidence: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires. Real CLIPS regression/witness tests listed.

## MR-178 — investigate ground-reflected daylight and clerestory opportunities

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C11; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B07-R015 (B07, pp. 123–125): Cloister shades adjoining openings → investigate ground-reflected daylight and clerestory opportunities

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-179 — consider rearrangement before changing palette

Class **A**. Prior: not_implemented; now: advisory_only. Decision: **New scoped mapping**.

Implement a scoped practical recommendation from an explicit observation. Qualify appearance claims and preserve alternative treatments; do not add aesthetic votes for advisory text.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Reported visual difficulty, explicit composition preference, task location, substrate condition, daylight obstruction or exterior/courtyard observations (see rule input inventory).

Conflicts: apply C11; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B07-R018 (B07, pp. 128, section 5.1.4): Internal furniture intercepts useful daylight → consider rearrangement before changing palette

Mapped productions: furniture-daylight-path. Tests/workflow evidence: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires. Real CLIPS regression/witness tests listed.

## MR-180 — flag possible colour cast; consider less saturated dominant finish

Class **D**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Proposed role/area, adjacency, tonal-relationship, visual-weight or palette-size objectives; for MR-174 matched near/far daylight-factor observations.

Conflicts: apply C11; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B07-R019 (B07, pp. 235–240,247–248): Large reflecting surface has strong chroma → flag possible colour cast; consider less saturated dominant finish

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-181 — consider light matte reveals and contrast grading; assess secondary glare

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C03, C04; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B07-R024 (B07, p. 423): Highly contrasting window edges cause discomfort → consider light matte reveals and contrast grading; assess secondary glare

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-182 — Match geometry, colour, reflectivity, texture and transmittance of real finishes and furnishings

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C17, C20; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B08-R003 (B08, 9, Scale Models / Materials and Construction of the Model): Physical scale model is used to compare colour alternatives → Match geometry, colour, reflectivity, texture and transmittance of real finishes and furnishings

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-183 — Block apertures and check for unintended light transmission or leaks before interpreting measurements

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C17, C20; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B08-R004 (B08, 9, Scale Models / Materials and Construction of the Model): Physical model has opaque surfaces or joints → Block apertures and check for unintended light transmission or leaks before interpreting measurements

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-184 — Use representative actual glazing when assessing transmitted light; otherwise disclose model limitations

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C11, C17, C20; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B08-R005 (B08, 9, Scale Models / Materials and Construction of the Model): Model has tinted, semi-reflective or prismatic glazing → Use representative actual glazing when assessing transmitted light; otherwise disclose model limitations

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-185 — Record sky conditions and monitor changing sky luminance during measurement

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C11, C17, C20; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B08-R006 (B08, 9, Scale Models / Real Sky Conditions): Quantitative physical daylight model is tested under real sky → Record sky conditions and monitor changing sky luminance during measurement

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-186 — Choose model detail and scale to suit solar access, room performance or aperture-level question; use full mock-up if necessary

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C17, C20; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B08-R008 (B08, 9, Scale Models / Materials and Construction of the Model): Daylight validation model is proposed → Choose model detail and scale to suit solar access, room performance or aperture-level question; use full mock-up if necessary

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-187 — Distinguish chroma from colorfulness and illumination

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C09; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B09-R004 (B09, 87–88, 120–122): User requests more vivid appearance → Distinguish chroma from colorfulness and illumination

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-188 — Flag possible crispening of their difference

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C09; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B09-R007 (B09, 114–115): Two similar finishes are viewed against a similar background → Flag possible crispening of their difference

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-189 — Flag possible hue shift; avoid assuming invariant hue

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C09; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B09-R009 (B09, 116–117): Lighting luminance differs across scenes → Flag possible hue shift; avoid assuming invariant hue

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-190 — Recheck hue; purity changes may shift perceived hue

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C09; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B09-R010 (B09, 117–119): Colour is lightened or diluted → Recheck hue; purity changes may shift perceived hue

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-191 — Do not assume equal perceived brightness

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C09; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B09-R011 (B09, 119–120): Equally luminous colours differ in chroma → Do not assume equal perceived brightness

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-192 — Check colorfulness in both scenes (Hunt effect)

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C09; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B09-R012 (B09, 120–122): Bright daylight and dim scene both matter → Check colorfulness in both scenes (Hunt effect)

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-193 — Check perceived light-dark contrast (Stevens effect)

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C09; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B09-R013 (B09, 122–123): Lighting level changes significantly → Check perceived light-dark contrast (Stevens effect)

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-194 — Ask for data before making quantitative appearance estimates

Class **C**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Useful conditional elicitation, but defer additional interview branches until their downstream decisions and scope are specified. Existing preference/room questions overlap only partly; no new implementation credit.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Proposed contextual fields: cultural meaning, shared-user priorities, desired message, visual-reference difficulty, site/visit and lighting inventory as appropriate.

Conflicts: apply C09; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B09-R016 (B09, 134–139): Background or surround unknown → Ask for data before making quantitative appearance estimates

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-195 — Do not interpret it as harmony or accessibility compliance

Class **B**. Prior: not_implemented; now: advisory_only. Decision: **New scoped mapping**.

Merge source traceability into an already appropriate inquiry/evaluation/guard, or share one new advisory with equivalent intent. Do not duplicate recommendation votes. Only listed source branches receive credit.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing priorities, retained-surface fields, mood, digital comparison context; visual_difficulty for fine-detail review.

Conflicts: apply C09; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B09-R018 (B09, 80–82; implementation distinction): Delta E is used as similarity measure → Do not interpret it as harmony or accessibility compliance

Mapped productions: difference-not-harmony. Tests/workflow evidence: tests/test_knowledge_completion.py::test_merged_source_links_have_firing_witnesses, tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-196 — Allow observer variability; request occupant validation

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C07; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B09-R021 (B09, 3–6, 305): Different observers report differing matches → Allow observer variability; request occupant validation

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-197 — Require visibility review, not standard photopic appearance modelling

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C20; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B09-R022 (B09, 8–10, 275): Colour differentiation is critical and illumination is very dim → Require visibility review, not standard photopic appearance modelling

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-198 — Consider CAT02 with explicit reference white assumptions

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C09; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B09-R024 (B09, 181–182, 276): CIELAB inadequate and corresponding-colour transform needed → Consider CAT02 with explicit reference white assumptions

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-199 — Consider CIECAM02 for its defined viewing conditions

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C09, C20; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B09-R025 (B09, 266–275): Full appearance modelling is justified and required inputs available → Consider CIECAM02 for its defined viewing conditions

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-200 — Do not report precise CIECAM02 predictions; use qualitative checks

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C09, C20; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B09-R026 (B09, 275–276): CIECAM02 inputs unavailable or rod contribution significant → Do not report precise CIECAM02 predictions; use qualitative checks

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-201 — Submit it as a derived fact to the rule engine, not a final design decision

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C09; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B09-R028 (B09, 278–298; project architecture): Numerical appearance result is available → Submit it as a derived fact to the rule engine, not a final design decision

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-202 — request application-specific acceptability threshold or expert assessment

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C09; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B10-R006 (B10, 2.16, 2.27–2.35): colour tolerance is needed → request application-specific acceptability threshold or expert assessment

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-203 — store colour, texture, gloss and translucency separately

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C08; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B10-R009 (B10, 14.1): material is evaluated → store colour, texture, gloss and translucency separately

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-204 — assess its translucency with representative thickness and lighting

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C20; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B10-R011 (B10, 14.3): material transmits or scatters light → assess its translucency with representative thickness and lighting

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-205 — specify encoding and reference space

Class **B**. Prior: not_implemented; now: advisory_only. Decision: **New scoped mapping**.

Merge source traceability into an already appropriate inquiry/evaluation/guard, or share one new advisory with equivalent intent. Do not duplicate recommendation votes. Only listed source branches receive credit.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing priorities, retained-surface fields, mood, digital comparison context; visual_difficulty for fine-detail review.

Conflicts: apply C09; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B10-R014 (B10, 8.2–8.5, 16.2): digital preview uses RGB → specify encoding and reference space

Mapped productions: screen-limit. Tests/workflow evidence: tests/test_knowledge_completion.py::test_merged_source_links_have_firing_witnesses, tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-206 — flag or map preview colours without altering physical colour specification

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C09, C20; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B10-R015 (B10, 9.1, 10.3, 16.3–16.4): palette is outside target display gamut → flag or map preview colours without altering physical colour specification

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-207 — keep subjective preference separate from numerical colour accuracy

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C07, C09; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B10-R018 (B10, 13.2, 13.4): two palettes are ranked by client preference → keep subjective preference separate from numerical colour accuracy

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-208 — consider a material-led palette

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C07, C08; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B11-R001 (B11, 4–5, 12–15): Bawa-inspired theme requested → consider a material-led palette

Mapped productions: material-led-theme. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-209 — include timber colour as a fixed palette anchor

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C08; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B11-R002 (B11, 5, 12–15): timber columns and roof structure retained → include timber colour as a fixed palette anchor

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-210 — include actual stone appearance as fixed material

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C08; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B11-R003 (B11, 5, 12): natural granite bases retained → include actual stone appearance as fixed material

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-211 — coordinate proposed finishes with its actual hue and texture

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C08; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B11-R004 (B11, 5, 12–15): local clay roof or paving is visually prominent → coordinate proposed finishes with its actual hue and texture

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-212 — include courtyard finishes and vegetation in visual context

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C08; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B11-R005 (B11, 5–11, 13–15): courtyard is visible from interior → include courtyard finishes and vegetation in visual context

Mapped productions: courtyard-context. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-213 — consider water appearance as a variable visual accent

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C08; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B11-R006 (B11, 13–15): pool visible from interior → consider water appearance as a variable visual accent

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-214 — evaluate preservation of existing light-dark material contrast

Class **D**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Proposed role/area, adjacency, tonal-relationship, visual-weight or palette-size objectives; for MR-174 matched near/far daylight-factor observations.

Conflicts: apply C08; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B11-R007 (B11, 12–15): dark exposed rafters and lighter walls present → evaluate preservation of existing light-dark material contrast

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-215 — assess palette continuity across visible zones

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C08; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B11-R009 (B11, 5, 12–15): courtyard and verandah connect rooms → assess palette continuity across visible zones

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-216 — consider locally sourced materials with actual sample review

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C08, C16; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B11-R010 (B11, 5): tropical theme and local craftsmanship desired → consider locally sourced materials with actual sample review

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-217 — consider restrained primary-colour accents

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C07; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B11-R011 (B11, 16): client wants tropical modernism with vivid identity → consider restrained primary-colour accents

Mapped productions: expressive-theme. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-218 — consider localized contrasting reveals subject to context

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C08; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B11-R012 (B11, 16): architectural openings need emphasis → consider localized contrasting reveals subject to context

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-219 — consider common base palette plus differentiated accents

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C08; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B11-R013 (B11, 16): adjacent rooms require distinct identities → consider common base palette plus differentiated accents

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-220 — evaluate samples under shaded and exposed daylight

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C11; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B11-R014 (B11, 5, 12–15): deep eaves or verandah shade the room → evaluate samples under shaded and exposed daylight

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-221 — do not assign exact historic colours

Class **F**. Prior: not_implemented; now: not_implemented. Decision: **Background; no executable credit**.

Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.

Conflicts: apply C08, C20; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B11-R015 (B11, 6–11): only monochrome architectural images available → do not assign exact historic colours

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-222 — Consider flat or matte finish; confirm required washability.

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C04, C13; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B12-R001 (B12, Ch 11, PDF p. 297, Table 11.1): Low-contact painted surface with minor imperfections → Consider flat or matte finish; confirm required washability.

Mapped productions: uneven-substrate, low-contact-finish. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-223 — Consider eggshell; verify product performance.

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C04, C13; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B12-R002 (B12, Ch 11, PDF p. 297, Table 11.1): Residential wall needs some washability and easy touch-up → Consider eggshell; verify product performance.

Mapped productions: moderate-cleaning. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-224 — Consider satin or semigloss; assess glare, surface defects and touch-up limitations.

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C04, C13; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B12-R003 (B12, Ch 11, PDF p. 297, Table 11.1): Trim requires frequent cleaning → Consider satin or semigloss; assess glare, surface defects and touch-up limitations.

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-225 — Verify compatible primer, undercoat and topcoat and substrate preparation.

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C15; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B12-R005 (B12, Ch 11, PDF p. 297): Paint system selected for a substrate → Verify compatible primer, undercoat and topcoat and substrate preparation.

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-226 — Flag preparation or repair before finish specification.

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C15; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B12-R006 (B12, Ch 11, PDF p. 297): Substrate is loose or degraded → Flag preparation or repair before finish specification.

Mapped productions: substrate-repair. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-227 — Check manufacturer abrasion, stain and cleaning resistance for expected use.

Class **B**. Prior: advisory_only; now: partially_implemented. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C13, C16; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B12-R010 (B12, Ch 1, PDF pp. 15–16, 27–28): Finish exposed to repeated cleaning or heavy traffic → Check manufacturer abrasion, stain and cleaning resistance for expected use.

Mapped productions: frequent-cleaning, ask-floor_wear_suitability, washable-wall-glare-tradeoff, floor-wear-check. Tests/workflow evidence: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires, tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-228 — Check resistance of product, substrate and installation system to expected exposure.

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C14, C15; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B12-R011 (B12, Ch 1, PDF p. 16): Finish exposed to moisture or cleaning chemicals → Check resistance of product, substrate and installation system to expected exposure.

Mapped productions: wet-assembly. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-229 — Flag professional and local-code verification; do not claim compliance.

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C01, C14, C19; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B12-R014 (B12, Ch 1, PDF pp. 19–26; proposed unknown policy): Mandatory finish safety or occupancy requirements are unknown → Flag professional and local-code verification; do not claim compliance.

Mapped productions: scope-referral. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-230 — Check tile suitability and abrasion/wear rating for intended use; verify current product data.

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C14; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B12-R016 (B12, Ch 13, PDF p. 365, Table 13.2): Floor tile is proposed for a high-traffic location → Check tile suitability and abrasion/wear rating for intended use; verify current product data.

Mapped productions: tile-wear. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-231 — Do not assume floor suitability; verify load, wear and slip performance.

Class **E**. Prior: not_implemented; now: not_implemented. Decision: **Deferred; no executable credit**.

Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Related rules do not establish equivalence; preserve distinct trigger and outcome. Measurement needs: Required before physical conclusion. Symbolic representation: Deferred or background; source text is not executable.

Inputs: Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.

Conflicts: apply C14; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B12-R017 (B12, Ch 14, PDF p. 417; Ch 13, PDF p. 365): Decorative wall tile is proposed for flooring → Do not assume floor suitability; verify load, wear and slip performance.

Mapped productions: None. Tests/workflow evidence: None. No verified implementation; a future test must exercise the original trigger, negative context and unknown facts.

## MR-232 — Review stone porosity, sealing and reapplication needs; compare alternatives.

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C14; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B12-R018 (B12, Ch 13, PDF pp. 366–368): Stone finish is chosen for a stain-prone or low-maintenance location → Review stone porosity, sealing and reapplication needs; compare alternatives.

Mapped productions: stone-maintenance. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-233 — Verify moisture suitability and acclimation requirements before installation.

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C14; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B12-R020 (B12, Ch 7, PDF p. 184): Wood flooring is proposed in variable humidity → Verify moisture suitability and acclimation requirements before installation.

Mapped productions: humid-timber. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-234 — Check whether proposed coating tends to amber or yellow; compare actual coated samples.

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C15; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B12-R021 (B12, Ch 11, PDF pp. 308–310): Pale wood finish or stable colour is important → Check whether proposed coating tends to amber or yellow; compare actual coated samples.

Mapped productions: coating-yellowing. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-235 — Check product lightfastness; consider suitable polyester options and verify actual fabric rating.

Class **B**. Prior: advisory_only; now: partially_implemented. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C15; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B12-R022 (B12, Ch 12, PDF pp. 335–336): Sun-exposed textile is being selected → Check product lightfastness; consider suitable polyester options and verify actual fabric rating.

Mapped productions: sun-textile, ask-textile_lightfastness. Tests/workflow evidence: tests/test_knowledge_completion.py, tests/test_knowledge_completion.py::test_every_new_production_fires, tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-236 — Review moisture sensitivity and avoid wet-area leather tiles.

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C14; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B12-R023 (B12, Ch 12, PDF pp. 358–360): Upholstery or flooring made of leather is proposed in humid/wet conditions → Review moisture sensitivity and avoid wet-area leather tiles.

Mapped productions: wet-leather. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-237 — Compare life-cycle costs of feasible finish options, including installation, maintenance and replacement.

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C16; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B12-R024 (B12, Ch 1, PDF pp. 30–31): Budget is constrained or maintenance is costly → Compare life-cycle costs of feasible finish options, including installation, maintenance and replacement.

Mapped productions: budget-review. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-238 — Consider acoustically suitable ceiling alternatives and assess their light reflectance separately.

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C16; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B12-R025 (B12, Ch 15, PDF pp. 476–477): Sound absorption is essential and hard reflective ceiling finish is proposed → Consider acoustically suitable ceiling alternatives and assess their light reflectance separately.

Mapped productions: acoustic-independent. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-239 — Consider reduction and reuse before replacement; coordinate new colours with retained finishes.

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C08, C16; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B12-R026 (B12, Ch 2, PDF pp. 33–34, 37–38): Renovation has a sustainability goal and existing materials are serviceable → Consider reduction and reuse before replacement; coordinate new colours with retained finishes.

Mapped productions: reuse-first. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

## MR-240 — Consider hard nonabsorbent finishes compatible with wet-area assembly; verify applicable local requirements.

Class **B**. Prior: advisory_only; now: advisory_only. Decision: **Retained/extended scoped mapping**.

Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.

Relevance: Relevant, conditional on the original branch triggers. Duplication: Merge only explicit linked triggers; no duplicate criterion vote. Measurement needs: No invented physical measurement; any digital metrics remain approximate. Symbolic representation: Explicit implemented productions.

Inputs: Existing scoped inputs; see executable rule inventory.

Conflicts: apply C14; C01 hard constraints and C17 unknown/dedup semantics remain global.

- B12-R027 (B12, Ch 1, PDF p. 26; Ch 14, PDF p. 417): Wet shower or bath surface needs a finish → Consider hard nonabsorbent finishes compatible with wet-area assembly; verify applicable local requirements.

Mapped productions: bath-finish. Tests/workflow evidence: tests/test_rules.py::test_rule_witness. Real CLIPS regression/witness tests listed.

