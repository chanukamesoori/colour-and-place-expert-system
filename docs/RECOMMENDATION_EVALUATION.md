# Recommendation evaluation

**Audit date:** 3 December 2026. **Scope:** existing offline prototype; application code, CLIPS rules, knowledge evidence and tests were not changed. New experiments and raw outputs are in [artifacts/deep-audit](../artifacts/deep-audit/).

**Evidence labels:** **Verified** means inspected implementation plus a reproducible check where stated; **Measured** means an observed execution on this machine; **Hypothesis** is a plausible explanation requiring further testing; **Recommendation** is proposed work, not an implemented feature; **Unverified** identifies a limit of this audit. Passing a test or matching a digital heuristic does not establish professional interior-design suitability.

## Method and interpretation

**Measured:** eight fictional briefs were submitted to the actual CLIPS engine against the complete 2,067-schedule pool (348 source parents plus three generated parents). The briefs intentionally contain no real product verification, measurement, professional approval or physical sample outcome. Supplied retained HEX values are fictional digital anchors. For each initial brief, an independent follow-up interview repeatedly answered the CLIPS-selected question with explicit unknown until no new question remained. Thus the sequences below are actual dynamic follow-ups to prefilled briefs, not claims about an end-user session starting empty. Initial ranked outputs are saved before those unknown responses. Eight matched variants test sensitivity; additional synthetic counterexamples isolate semantics.

Source: [audit_cases.py](../artifacts/deep-audit/audit_cases.py), per-case JSON summaries and gzipped complete results/native traces. One fresh Python process per main/variant run. Times are single local observations, not percentiles or a multi-user benchmark.

## Results at a glance

| Case | Engine seconds | Firings | Provisional / rejected | Selected parents | Further questions |
| --- | --- | --- | --- | --- | --- |
| C1 | 7.159 | 43432 | 2067 / 0 | B03-P003, B03-P007, B03-P008 | 9 |
| C2 | 5.742 | 39298 | 2067 / 0 | B03-P001, B03-P002, B03-P003 | 11 |
| C3 | 7.224 | 43435 | 2067 / 0 | B03-P003, B03-P004, B03-P005 | 10 |
| C4 | 5.470 | 39296 | 2067 / 0 | B03-P001, B03-P002, B03-P003 | 9 |
| C5 | 11.986 | 55845 | 2067 / 0 | B03-P001, B03-P002, B03-P003 | 14 |
| C6 | 5.402 | 39301 | 2067 / 0 | B03-P003, B03-P004, B03-P007 | 9 |
| C7 | 20.567 | 64578 | 1692 / 375 | B03-P162, B03-P176, B03-P238 | 10 |
| C8 | 9.412 | 45498 | 0 / 2067 | None | 11 |

## C1 — Small bedroom, limited daylight

**Inputs:** `room_type=bedroom`, `activity=resting`, `room_length_m=3`, `room_width_m=3`, `ceiling_height_m=2.4`, `daylight_level=low`, `spatial_goal=wider`, `spatial_priority=valuable`, `theme=contemporary`, `mood=serene`, `mood_priority=valuable`, `retained_material=none`.

**Actual follow-up order** (each answered unknown): `preferred_family` → `excluded_family` → `glare` → `critical_boundary` → `occupancy_period` → `local_safety_status` → `daylight_obstruction` → `window_arrangement` → `window_orientation`.

**Measured surface assignments:**

| Rank / candidate | Wall | Ceiling | Floor | Accent | State; valuable/optional; known/total |
| --- | --- | --- | --- | --- | --- |
| 1 / B03-P003-V1-0008 | #CCC298 | #9C4919 | #9C4919 | #CCC298 | provisional; 2/0; 2/6 |
| 2 / B03-P007-V1-0024 | #95A9AC | #D25616 | #D25616 | #95A9AC | provisional; 2/0; 2/6 |
| 3 / B03-P008-V2-0030 | #A19AC4 | #A55227 | #A55227 | #A19AC4 | provisional; 2/0; 2/6 |

**Native firings:** `missing-local_safety_status` × 1, `missing-critical_boundary` × 1, `dim-light-review` × 1, `spatial-perimeter-lighting` × 1, `wider-room` × 1, `serene-guidance` × 1, `screen-limit` × 1, `sample-context` × 1, `large-samples` × 1, `surface-proportions` × 1, `difference-not-harmony` × 1, `explicit-uncertainty` × 1, `sample-day` × 2067, `sample-evening` × 2067, `local-safety` × 2067, `boundary-screen-unknown` × 2067, `classify-neutral` × 1618, `classify-red` × 1498, `classify-orange` × 834, `classify-yellow` × 1071, `classify-green` × 477, `classify-blue` × 1555, `classify-purple` × 399, `classify-ambiguous` × 816, `light-base` × 2067, `mood-quiet` × 2067, `assurance-limited` × 2067. The complete ordered native trace and phase agendas are retained in [C1-small-dim-bedroom-result.json.gz](../artifacts/deep-audit/C1-small-dim-bedroom-result.json.gz).

**First alternative’s satisfied soft criteria:** `light-base` (valuable, `light-base`), `mood-fit` (valuable, `mood-quiet`). **Unresolved mandatory criteria:** `sample-review`/day, `sample-review`/evening, `local-safety`/all, `boundary-screen`/all.

**Assessment:** Low daylight and the serene goal affect wall-based criteria. Room dimensions do not participate in inference; wider-room emits advice only. The first alternative uses #CCC298 walls with #9C4919 on both ceiling and floor. This is not a physical brightness finding; it exposes how a light-wall pass leaves a strongly coloured ceiling unconstrained. A 3×3×2.4 m room and an 8×8×4 m variant produce the identical shortlist.

**Explanations and question relevance:** The explanations truthfully cite light-base and quiet-mood criteria but do not establish that the whole room feels wider or brighter. Follow-ups about obstruction and window arrangement are relevant; entering the three general dimensions currently adds no decision value.

**Evidence:** [C1-small-dim-bedroom.json](../artifacts/deep-audit/C1-small-dim-bedroom.json).

## C2 — Luxury living room with dark timber furniture

**Inputs:** `room_type=living_room`, `activity=socializing`, `theme=luxury`, `mood=dramatic`, `mood_priority=optional`, `daylight_level=moderate`, `retained_material=timber`, `retained_accent=#30251C`.

**Actual follow-up order** (each answered unknown): `spatial_goal` → `preferred_family` → `excluded_family` → `glare` → `critical_boundary` → `occupancy_period` → `local_safety_status` → `window_orientation` → `retained_ceiling` → `retained_floor` → `retained_wall`.

**Measured surface assignments:**

| Rank / candidate | Wall | Ceiling | Floor | Accent | State; valuable/optional; known/total |
| --- | --- | --- | --- | --- | --- |
| 1 / B03-P001-V1-0000 | #CD3C0B | #0B75A3 | #0B75A3 | #30251C | provisional; 0/1; 1/5 |
| 2 / B03-P002-V2-0006 | #F17B06 | #162145 | #162145 | #30251C | provisional; 0/1; 1/5 |
| 3 / B03-P003-V1-0008 | #CCC298 | #9C4919 | #9C4919 | #30251C | provisional; 0/1; 1/5 |

**Native firings:** `missing-local_safety_status` × 1, `missing-critical_boundary` × 1, `retained-timber` × 1, `dramatic-guidance` × 1, `screen-limit` × 1, `sample-context` × 1, `large-samples` × 1, `surface-proportions` × 1, `difference-not-harmony` × 1, `explicit-uncertainty` × 1, `sample-day` × 2067, `sample-evening` × 2067, `local-safety` × 2067, `boundary-screen-unknown` × 2067, `classify-neutral` × 1452, `classify-red` × 1070, `classify-orange` × 2663, `classify-yellow` × 765, `classify-green` × 340, `classify-blue` × 1110, `classify-purple` × 285, `classify-ambiguous` × 583, `mood-drama` × 2067, `assurance-limited` × 2067. The complete ordered native trace and phase agendas are retained in [C2-luxury-timber-result.json.gz](../artifacts/deep-audit/C2-luxury-timber-result.json.gz).

**First alternative’s satisfied soft criteria:** `mood-fit` (optional, `mood-drama`). **Unresolved mandatory criteria:** `sample-review`/day, `sample-review`/evening, `local-safety`/all, `boundary-screen`/all.

**Assessment:** The retained furniture proxy #30251C is preserved as the accent role. The first proposal has #CD3C0B wall and #0B75A3 ceiling/floor. Luxury and contemporary yield the same shortlist when all other inputs are held constant. The style name has no operative luxury-fit predicate here; dramatic mood supplies the score. A furniture proxy also colours other accent objects in the preview.

**Explanations and question relevance:** The explanation establishes dramatic contrast and retention, not luxury or timber compatibility. Asking for all other retained surfaces may be unnecessary if only furniture is retained. Ask for an explicit surface inventory rather than assuming every surface needs an anchor.

**Evidence:** [C2-luxury-timber.json](../artifacts/deep-audit/C2-luxury-timber.json).

## C3 — Tropical Sri Lankan home with terracotta floor

**Inputs:** `room_type=living_room`, `activity=socializing`, `theme=tropical_natural`, `mood=earthy`, `mood_priority=valuable`, `daylight_level=moderate`, `retained_material=terracotta`, `retained_floor=#A45F43`, `courtyard_visible=yes`, `window_arrangement=courtyard`, `exterior_reflection=vegetation`, `window_orientation=E`, `direct_sun=yes`, `shading=fixed`.

**Actual follow-up order** (each answered unknown): `spatial_goal` → `preferred_family` → `excluded_family` → `glare` → `critical_boundary` → `occupancy_period` → `local_safety_status` → `retained_accent` → `retained_ceiling` → `retained_wall`.

**Measured surface assignments:**

| Rank / candidate | Wall | Ceiling | Floor | Accent | State; valuable/optional; known/total |
| --- | --- | --- | --- | --- | --- |
| 1 / B03-P003-V1-0008 | #CCC298 | #9C4919 | #A45F43 | #CCC298 | provisional; 1/1; 2/6 |
| 2 / B03-P004-V2-0014 | #A28552 | #361948 | #A45F43 | #A28552 | provisional; 1/1; 2/6 |
| 3 / B03-P005-V1-0016 | #2C501F | #0F2C55 | #A45F43 | #2C501F | provisional; 1/1; 2/6 |

**Native firings:** `missing-local_safety_status` × 1, `missing-critical_boundary` × 1, `courtyard-light-path` × 1, `east-west-inquiry` × 1, `sun-shading` × 1, `exterior-colour-cast` × 1, `courtyard-context` × 1, `material-led-theme` × 1, `screen-limit` × 1, `sample-context` × 1, `large-samples` × 1, `surface-proportions` × 1, `difference-not-harmony` × 1, `explicit-uncertainty` × 1, `sample-day` × 2067, `sample-evening` × 2067, `local-safety` × 2067, `boundary-screen-unknown` × 2067, `classify-neutral` × 1451, `classify-red` × 1070, `classify-orange` × 595, `classify-yellow` × 765, `classify-green` × 341, `classify-blue` × 1111, `classify-purple` × 285, `classify-ambiguous` × 2650, `mood-earthy` × 2067, `theme-natural` × 2067, `assurance-limited` × 2067. The complete ordered native trace and phase agendas are retained in [C3-tropical-terracotta-result.json.gz](../artifacts/deep-audit/C3-tropical-terracotta-result.json.gz).

**First alternative’s satisfied soft criteria:** `mood-fit` (valuable, `mood-earthy`), `theme-fit` (optional, `theme-natural`). **Unresolved mandatory criteria:** `sample-review`/day, `sample-review`/evening, `local-safety`/all, `boundary-screen`/all.

**Assessment:** Every selected floor retains #A45F43. Tropical-natural and earthy predicates influence ranking and courtyard/vegetation facts trigger contextual advice. This is real local-context behavior, but copying the floor HEX does not evaluate texture, undertone, adjacency or physical reflected colour. Shading is recorded with no downstream consumer.

**Explanations and question relevance:** The explanations can substantiate earthy/theme matches and retained floor. They cannot substantiate material compatibility or a quantitative courtyard daylight result. Ask direct sun from actual exposure, and retain sample review under shaded/exposed scenes. Other retained-surface questions should depend on what actually remains.

**Evidence:** [C3-tropical-terracotta.json](../artifacts/deep-audit/C3-tropical-terracotta.json).

## C4 — Narrow room with essential perceived-width objective

**Inputs:** `room_type=living_room`, `activity=socializing`, `theme=contemporary`, `daylight_level=moderate`, `room_length_m=6`, `room_width_m=2`, `shape=rectangular`, `spatial_goal=wider`, `spatial_priority=essential`.

**Actual follow-up order** (each answered unknown): `mood` → `retained_material` → `preferred_family` → `excluded_family` → `glare` → `critical_boundary` → `occupancy_period` → `local_safety_status` → `window_orientation`.

**Measured surface assignments:**

| Rank / candidate | Wall | Ceiling | Floor | Accent | State; valuable/optional; known/total |
| --- | --- | --- | --- | --- | --- |
| 1 / B03-P001-V1-0000 | #CD3C0B | #0B75A3 | #0B75A3 | #CD3C0B | provisional; 0/0; 0/5 |
| 2 / B03-P002-V1-0004 | #162145 | #F17B06 | #F17B06 | #162145 | provisional; 0/0; 0/5 |
| 3 / B03-P003-V1-0008 | #CCC298 | #9C4919 | #9C4919 | #CCC298 | provisional; 0/0; 0/5 |

**Native firings:** `missing-local_safety_status` × 1, `missing-critical_boundary` × 1, `spatial-perimeter-lighting` × 1, `wider-room` × 1, `screen-limit` × 1, `sample-context` × 1, `large-samples` × 1, `surface-proportions` × 1, `difference-not-harmony` × 1, `explicit-uncertainty` × 1, `sample-day` × 2067, `sample-evening` × 2067, `local-safety` × 2067, `boundary-screen-unknown` × 2067, `classify-neutral` × 1618, `classify-red` × 1498, `classify-orange` × 834, `classify-yellow` × 1071, `classify-green` × 477, `classify-blue` × 1555, `classify-purple` × 399, `classify-ambiguous` × 816, `mood-missing` × 2067, `assurance-insufficient` × 2067. The complete ordered native trace and phase agendas are retained in [C4-narrow-essential-width-result.json.gz](../artifacts/deep-audit/C4-narrow-essential-width-result.json.gz).

**First alternative’s satisfied soft criteria:** None. **Unresolved mandatory criteria:** `sample-review`/day, `sample-review`/evening, `local-safety`/all, `boundary-screen`/all.

**Assessment:** All 2,067 schedules tie at zero soft satisfaction. The first three catalogue arrangements are selected provisionally, exactly as with no width goal or with the opposite narrower goal. No criterion represents essential width. This is a verified semantic correctness defect, beyond subjective taste; a separate isolated probe can reach eligible while the goal remains unassessed.

**Explanations and question relevance:** Wider-room advice is visible, but selection does not implement it. Geometry is one wall role, so end/side-wall differentiation is impossible. Explain the unsupported essential objective and collect/revise only client-changeable requirements; do not imply it has been checked.

**Evidence:** [C4-narrow-essential-width.json](../artifacts/deep-audit/C4-narrow-essential-width.json).

## C5 — Bathroom with moisture and slip requirements

**Inputs:** `room_type=bathroom`, `activity=mixed`, `theme=contemporary`, `daylight_level=moderate`, `floor_material=tile`, `moisture_exposure=wet`, `gloss=matte`, `cleaning_frequency=frequent`.

**Actual follow-up order** (each answered unknown): `moisture_suitability` → `slip_suitability` → `finish_washability` → `spatial_goal` → `mood` → `retained_material` → `preferred_family` → `excluded_family` → `glare` → `critical_boundary` → `occupancy_period` → `local_safety_status` → `substrate_condition` → `window_orientation`.

**Measured surface assignments:**

| Rank / candidate | Wall | Ceiling | Floor | Accent | State; valuable/optional; known/total |
| --- | --- | --- | --- | --- | --- |
| 1 / B03-P001-V1-0000 | #CD3C0B | #0B75A3 | #0B75A3 | #CD3C0B | provisional; 0/0; 0/8 |
| 2 / B03-P002-V1-0004 | #162145 | #F17B06 | #F17B06 | #162145 | provisional; 0/0; 0/8 |
| 3 / B03-P003-V1-0008 | #CCC298 | #9C4919 | #9C4919 | #CCC298 | provisional; 0/0; 0/8 |

**Native firings:** `wet-assembly` × 1, `bath-finish` × 1, `missing-local_safety_status` × 1, `missing-critical_boundary` × 1, `missing-slip_suitability` × 2, `missing-moisture_suitability` × 2, `missing-finish_washability` × 1, `frequent-cleaning` × 1, `screen-limit` × 1, `sample-context` × 1, `large-samples` × 1, `surface-proportions` × 1, `difference-not-harmony` × 1, `explicit-uncertainty` × 1, `sample-day` × 2067, `sample-evening` × 2067, `wet-slip` × 4134, `wet-assembly-check` × 4134, `washability-check` × 2067, `local-safety` × 2067, `boundary-screen-unknown` × 2067, `classify-neutral` × 1618, `classify-red` × 1498, `classify-orange` × 834, `classify-yellow` × 1071, `classify-green` × 477, `classify-blue` × 1555, `classify-purple` × 399, `classify-ambiguous` × 816, `mood-missing` × 2067, `assurance-insufficient` × 2067. The complete ordered native trace and phase agendas are retained in [C5-wet-bathroom-result.json.gz](../artifacts/deep-audit/C5-wet-bathroom-result.json.gz).

**First alternative’s satisfied soft criteria:** None. **Unresolved mandatory criteria:** `sample-review`/day, `sample-review`/evening, `wet-slip`/all, `wet-assembly-check`/all, `washability-check`/all, `local-safety`/all, `boundary-screen`/all.

**Assessment:** All schedules remain provisional: no supplied product evidence, no physical sample evidence. Matte appearance does not pass slip suitability. Supplying unsuitable slip evidence in V7 rejects all 2,067 schedules. This protective behavior works. However the initial three concepts tie at zero fit and are the same as the narrow-room/basic-brief cases.

**Explanations and question relevance:** Moisture, slip and washability questions are justified for specification. The fourteen unanswered follow-ups mix those with concept preferences. A concept stage should show unresolved gates clearly while allowing pending professional checks without presenting an unverified finish as suitable. No proposal was professionally assessed in this audit.

**Evidence:** [C5-wet-bathroom.json](../artifacts/deep-audit/C5-wet-bathroom.json).

## C6 — Office requiring concentration and visual comfort

**Inputs:** `room_type=office`, `activity=computer_work`, `theme=contemporary`, `daylight_level=moderate`, `mood=serene`, `mood_priority=valuable`, `glare=both`, `task_location=fixed`, `occupancy_period=day_and_evening`.

**Actual follow-up order** (each answered unknown): `spatial_goal` → `retained_material` → `preferred_family` → `excluded_family` → `critical_boundary` → `visual_difficulty` → `local_safety_status` → `window_orientation` → `cct_k`.

**Measured surface assignments:**

| Rank / candidate | Wall | Ceiling | Floor | Accent | State; valuable/optional; known/total |
| --- | --- | --- | --- | --- | --- |
| 1 / B03-P003-V1-0008 | #CCC298 | #9C4919 | #9C4919 | #CCC298 | provisional; 1/0; 1/5 |
| 2 / B03-P004-V2-0014 | #A28552 | #361948 | #361948 | #A28552 | provisional; 1/0; 1/5 |
| 3 / B03-P007-V1-0024 | #95A9AC | #D25616 | #D25616 | #95A9AC | provisional; 1/0; 1/5 |

**Native firings:** `missing-local_safety_status` × 1, `missing-critical_boundary` × 1, `task-focus` × 1, `fixed-task-lighting` × 1, `direct-glare` × 1, `reflected-glare` × 1, `two-scenes` × 1, `computer-lrv` × 1, `serene-guidance` × 1, `screen-limit` × 1, `sample-context` × 1, `large-samples` × 1, `surface-proportions` × 1, `difference-not-harmony` × 1, `explicit-uncertainty` × 1, `sample-day` × 2067, `sample-evening` × 2067, `local-safety` × 2067, `boundary-screen-unknown` × 2067, `classify-neutral` × 1618, `classify-red` × 1498, `classify-orange` × 834, `classify-yellow` × 1071, `classify-green` × 477, `classify-blue` × 1555, `classify-purple` × 399, `classify-ambiguous` × 816, `mood-quiet` × 2067, `assurance-limited` × 2067. The complete ordered native trace and phase agendas are retained in [C6-concentration-office-result.json.gz](../artifacts/deep-audit/C6-concentration-office-result.json.gz).

**First alternative’s satisfied soft criteria:** `mood-fit` (valuable, `mood-quiet`). **Unresolved mandatory criteria:** `sample-review`/day, `sample-review`/evening, `local-safety`/all, `boundary-screen`/all.

**Assessment:** Serene mood changes ranking; computer work, glare and fixed task position produce advice. Changing computer_work to resting leaves the shortlist unchanged. Changing mood to energetic changes it. A separate two-candidate concentration probe ranks a saturated proposal above a restrained proposal because task-focus remains advice. This identifies missing task/preference reconciliation under C06, not proof that vivid offices are universally unsuitable.

**Explanations and question relevance:** Explanation text and task guidance coexist without identifying their unresolved trade-off. CCT triggers rendering guidance and a CRI question, but CRI itself has no reasoning consumer. Ask actual task/background/glare observations before technical lamp values that cannot alter an outcome.

**Evidence:** [C6-concentration-office.json](../artifacts/deep-audit/C6-concentration-office.json).

## C7 — Tropical theme, disliked green, preferred purple

**Inputs:** `room_type=living_room`, `theme=tropical_natural`, `daylight_level=moderate`, `mood=earthy`, `mood_priority=optional`, `excluded_family=green`, `exclusion_scope=changeable`, `preferred_family=purple`.

**Actual follow-up order** (each answered unknown): `activity` → `spatial_goal` → `retained_material` → `glare` → `critical_boundary` → `occupancy_period` → `local_safety_status` → `window_orientation` → `courtyard_visible` → `colour_relationship`.

**Measured surface assignments:**

| Rank / candidate | Wall | Ceiling | Floor | Accent | State; valuable/optional; known/total |
| --- | --- | --- | --- | --- | --- |
| 1 / B03-P162-V1-0726 | #6F7450 | #B2435D | #B2435D | #9F68AA | provisional; 0/3; 6/11 |
| 2 / B03-P176-V3-0814 | #CDBAB3 | #6FADBE | #6FADBE | #CCB1C5 | provisional; 0/3; 6/11 |
| 3 / B03-P238-V3-1186 | #B88A66 | #8A8F93 | #8A8F93 | #361239 | provisional; 0/3; 7/11 |

**Native firings:** `missing-local_safety_status` × 1, `missing-critical_boundary` × 1, `personal-exclusion` × 1, `material-led-theme` × 1, `screen-limit` × 1, `sample-context` × 1, `large-samples` × 1, `surface-proportions` × 1, `difference-not-harmony` × 1, `explicit-uncertainty` × 1, `sample-day` × 2067, `sample-evening` × 2067, `local-safety` × 2067, `boundary-screen-unknown` × 2067, `classify-neutral` × 1618, `classify-red` × 1498, `classify-orange` × 834, `classify-yellow` × 1071, `classify-green` × 477, `classify-blue` × 1555, `classify-purple` × 399, `classify-ambiguous` × 816, `exclusion-check` × 8268, `preferred-colour-fit` × 2067, `mood-earthy` × 2067, `theme-natural` × 2067, `essential-failure-support` × 477, `assurance-limited` × 2067. The complete ordered native trace and phase agendas are retained in [C7-theme-disliked-green-result.json.gz](../artifacts/deep-audit/C7-theme-disliked-green-result.json.gz).

**First alternative’s satisfied soft criteria:** `preferred-family` (optional, `preferred-colour-fit`), `mood-fit` (optional, `mood-earthy`), `theme-fit` (optional, `theme-natural`). **Unresolved mandatory criteria:** `sample-review`/day, `sample-review`/evening, `local-safety`/all, `boundary-screen`/all, `essential-exclusion`/all.

**Assessment:** 375 schedules are rejected by known exclusions; 1,692 remain provisional. Selected parents are 162, 176 and 238, proving deeper catalogue entries can win. Their known evidence differs. Some hue classifications remain ambiguous near the documented boundary bands; provisional is not a guarantee that the client will perceive every swatch as non-green.

**Explanations and question relevance:** Preference and exclusion facts do affect inference. The first wall #6F7450 can be perceived as olive, but the proper audit conclusion is uncertain classification requiring user review, not a fabricated hue-rule failure. Explain ambiguous exclusions explicitly and show direct client approval; evidence completeness currently does not break tied soft scores.

**Evidence:** [C7-theme-disliked-green.json](../artifacts/deep-audit/C7-theme-disliked-green.json).

## C8 — Conflicting essential objectives

**Inputs:** `room_type=living_room`, `theme=luxury`, `daylight_level=low`, `spatial_goal=higher_and_lower`, `spatial_priority=essential`, `mood=dramatic`, `mood_priority=valuable`.

**Actual follow-up order** (each answered unknown): `activity` → `retained_material` → `preferred_family` → `excluded_family` → `glare` → `critical_boundary` → `occupancy_period` → `local_safety_status` → `daylight_obstruction` → `window_arrangement` → `window_orientation`.

**Measured:** no selected schedule.

**Native firings:** `opposite-goals` × 1, `missing-local_safety_status` × 1, `missing-critical_boundary` × 1, `dim-light-review` × 1, `dark-luxury` × 1, `dramatic-guidance` × 1, `screen-limit` × 1, `sample-context` × 1, `large-samples` × 1, `surface-proportions` × 1, `difference-not-harmony` × 1, `explicit-uncertainty` × 1, `sample-day` × 2067, `sample-evening` × 2067, `local-safety` × 2067, `boundary-screen-unknown` × 2067, `classify-neutral` × 1618, `classify-red` × 1498, `classify-orange` × 834, `classify-yellow` × 1071, `classify-green` × 477, `classify-blue` × 1555, `classify-purple` × 399, `classify-ambiguous` × 816, `spatial-conflict` × 2067, `light-base` × 2067, `mood-drama` × 2067, `essential-failure-support` × 2067, `assurance-limited` × 2067. The complete ordered native trace and phase agendas are retained in [C8-opposed-essential-goals-result.json.gz](../artifacts/deep-audit/C8-opposed-essential-goals-result.json.gz).

**Assessment:** Higher and lower on the same ceiling produces conflict advice and rejects all 2,067 schedules. There is no selected alternative: a correct failure to find a feasible concept under the encoded contradictory goal. The interview can nevertheless continue through eleven unrelated unknown follow-ups.

**Explanations and question relevance:** The recommendation page returns early with generic no-palette guidance, hiding the specific conflict/recovery route from this page. Explain the opposing requirement and offer revision of that client-changeable objective immediately. Never offer to waive safety. A scored compromise must not silently satisfy contradictory essentials.

**Evidence:** [C8-opposed-essential-goals.json](../artifacts/deep-audit/C8-opposed-essential-goals.json).

## Sensitivity, catalogue use and false rejection

**Verified:** the “same neutral palette for everything” hypothesis is not supported. The catalogue includes saturated red, blue and orange combinations, and C7 selects much later parents. The problem is coarse discrimination and deterministic catalogue-order ties, not a universal neutral-only filter. C4, C5 and V8 select identical first parents despite very different briefs; C1/C2/C3/C6 have hundreds of tied highest-scoring schedules. The first qualifying arrangement gets preference; parent/signature deduplication gives variety of IDs, not necessarily meaningful design alternatives.

| Comparison | Observed shortlist result | Interpretation |
| --- | --- | --- |
| C1 vs V1: room dimensions | Identical | Dimensions are collected but unused. |
| C4 vs V2/V3: wider / none / narrower | Identical | Essential width is missing from criteria; advice does not rank. |
| C2 vs V4: luxury / contemporary | Identical | No corresponding luxury fit in this context. |
| C6 vs V5: computer work / resting | Identical | Activity changes advice, not the evaluated shortlist here. |
| C6 vs V6: serene / energetic | Different | Mood digital heuristics are operative. |
| C5 vs V7: unknown / unsuitable slip | Three provisional / none | Known safety failure correctly rejects every schedule. |
| C4/C5 vs V8 basic brief | Identical first three | Zero-score concepts have little substantiated design fit. |

**Verified generator counterexample:** for one artificial source palette `[#222222,#999999,#FFFFFF]`, all six cyclic/ivory arrangements fail the essential grounded criterion. An omitted permutation using exactly those same colours—wall `#999999`, ceiling `#FFFFFF`, floor `#222222`, accent `#999999`—is selected provisionally by CLIPS. This does not prove the complete catalogue has no feasible option; it proves the current bounded enumerator can unnecessarily exclude feasible arrangements from a given parent. See `enumeration_gap` in [probes.json](../artifacts/deep-audit/probes.json) and the two native enumeration traces.

**Unverified:** aesthetic acceptance, perceived spaciousness, comfort and cultural appropriateness require independent occupant/domain review and physical samples. No designer scoring, human preference study or physical-room outcome is reported here. A correct digital threshold is not evidence for those outcomes.

**Recommendation:** evaluate reviewed pairs of alternatives on unseen briefs; track essential-objective representation, suitability judgments with actual evidence, user preference alignment and explanation comprehension separately from rule-firing coverage. Do not train or tune thresholds solely to make these eight audit cases look pleasing.
