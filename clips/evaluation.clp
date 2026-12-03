; Authored explicit productions; see executable_rule_map.json.

(defrule visual-needs-check
 (declare (salience 200)) (phase (name evaluate))
 (candidate (id ?id))
 (input (key visual_difficulty) (status known) (value fine_detail|locating_controls|adapting))
 (input (key visual_review) (status ?s) (value ?v))
 => (assert (criterion (candidate ?id) (key visual-needs) (surface boundary) (priority hard_safety)
  (status (if (and (eq ?s known) (eq ?v verified_suitable)) then satisfied else (if (and (eq ?s known) (eq ?v unsuitable)) then unsatisfied else unknown)))
  (rule visual-needs-check) (reason "The explicitly reported functional visual difficulty requires actual review under the adopted C05 safeguard. Missing/pending evidence keeps every colour concept provisional; reported unsuitability rejects the current specification. Aesthetic preference cannot offset it, and documentation is not authenticated by this prototype."))))

(defrule floor-wear-check
 (declare (salience 200)) (phase (name evaluate))
 (candidate (id ?id))
 (input (key traffic_level) (status known) (value high))
 (input (key floor_wear_suitability) (status ?s) (value ?v))
 => (assert (criterion (candidate ?id) (key floor-wear) (surface floor) (priority hard_safety)
  (status (if (and (eq ?s known) (eq ?v verified_suitable)) then satisfied else (if (and (eq ?s known) (eq ?v unsuitable)) then unsatisfied else unknown)))
  (rule floor-wear-check) (reason "Reported high traffic requires documented wear/cleaning suitability of the proposed floor, independently of colour and sheen. Unknown is provisional; known failure excludes the current finish specification. There is no product catalogue to infer a verified replacement."))))

(defrule sample-day
 (declare (salience 200))
 (phase (name evaluate))
 (candidate (id ?id))
 (not (review (candidate ?id) (scene day)))
 =>
 (assert (criterion (candidate ?id) (key sample-review) (surface room) (scene day) (priority hard_safety) (status unknown) (rule sample-day) (reason "No recorded candidate-specific physical sample review for this scene."))))

(defrule sample-day-recorded
 (declare (salience 200))
 (phase (name evaluate))
 (candidate (id ?id))
 (review (candidate ?id) (scene day) (status ?s))
 =>
 (assert (criterion (candidate ?id) (key sample-review) (surface room) (scene day) (priority hard_safety) (status ?s) (rule sample-day-recorded) (reason "Recorded physical sample review for this candidate and scene; see evidence reference."))))

(defrule sample-evening
 (declare (salience 200))
 (phase (name evaluate))
 (candidate (id ?id))
 (not (review (candidate ?id) (scene evening)))
 =>
 (assert (criterion (candidate ?id) (key sample-review) (surface room) (scene evening) (priority hard_safety) (status unknown) (rule sample-evening) (reason "No recorded candidate-specific physical sample review for this scene."))))

(defrule sample-evening-recorded
 (declare (salience 200))
 (phase (name evaluate))
 (candidate (id ?id))
 (review (candidate ?id) (scene evening) (status ?s))
 =>
 (assert (criterion (candidate ?id) (key sample-review) (surface room) (scene evening) (priority hard_safety) (status ?s) (rule sample-evening-recorded) (reason "Recorded physical sample review for this candidate and scene; see evidence reference."))))

(defrule wet-slip
 (declare (salience 200))
 (phase (name evaluate))
 (candidate (id ?id))
 (or (input (key room_type) (scope room) (scope-id room) (status known) (value bathroom)) (input (key moisture_exposure) (scope surface) (scope-id floor) (status known) (value wet|splash)))
 (input (key slip_suitability) (scope surface) (scope-id floor) (status ?state) (value ?v))
 =>
 (assert (criterion (candidate ?id) (key wet-slip) (surface floor) (scene all) (priority hard_safety) (status (if (and (eq ?state known) (eq ?v verified_suitable)) then satisfied else (if (and (eq ?state known) (eq ?v unsuitable)) then unsatisfied else unknown))) (rule wet-slip) (reason "Required actual suitability check; unknown evidence cannot pass. See scoped input and reference."))))

(defrule wet-assembly-check
 (declare (salience 200))
 (phase (name evaluate))
 (candidate (id ?id))
 (or (input (key room_type) (scope room) (scope-id room) (status known) (value bathroom)) (input (key moisture_exposure) (scope surface) (scope-id floor) (status known) (value wet|splash)) (and (input (key floor_material) (status known) (value timber)) (input (key moisture_exposure) (status known) (value humid))))
 (input (key moisture_suitability) (scope surface) (scope-id floor) (status ?state) (value ?v))
 =>
 (assert (criterion (candidate ?id) (key wet-assembly-check) (surface floor) (scene all) (priority hard_safety) (status (if (and (eq ?state known) (eq ?v verified_suitable)) then satisfied else (if (and (eq ?state known) (eq ?v unsuitable)) then unsatisfied else unknown))) (rule wet-assembly-check) (reason "Required actual suitability check; unknown evidence cannot pass. See scoped input and reference."))))

(defrule visibility-check
 (declare (salience 200))
 (phase (name evaluate))
 (candidate (id ?id))
 (input (key critical_boundary) (scope room) (scope-id room) (status known) (value yes))
 (input (key boundary_visibility) (scope surface) (scope-id boundary) (status ?state) (value ?v))
 =>
 (assert (criterion (candidate ?id) (key visibility-check) (surface boundary) (scene all) (priority hard_safety) (status (if (and (eq ?state known) (eq ?v verified_suitable)) then satisfied else (if (and (eq ?state known) (eq ?v unsuitable)) then unsatisfied else unknown))) (rule visibility-check) (reason "Required actual suitability check; unknown evidence cannot pass. See scoped input and reference."))))

(defrule washability-check
 (declare (salience 200))
 (phase (name evaluate))
 (candidate (id ?id))
 (input (key cleaning_frequency) (scope surface) (scope-id wall) (status known) (value frequent))
 (input (key finish_washability) (scope surface) (scope-id wall) (status ?state) (value ?v))
 =>
 (assert (criterion (candidate ?id) (key washability-check) (surface wall) (scene all) (priority hard_safety) (status (if (and (eq ?state known) (eq ?v verified_suitable)) then satisfied else (if (and (eq ?state known) (eq ?v unsuitable)) then unsatisfied else unknown))) (rule washability-check) (reason "Required actual suitability check; unknown evidence cannot pass. See scoped input and reference."))))

(defrule acoustic-check
 (declare (salience 200))
 (phase (name evaluate))
 (candidate (id ?id))
 (input (key acoustic_requirement) (scope room) (scope-id room) (status known) (value essential))
 (input (key acoustic_suitability) (scope surface) (scope-id ceiling) (status ?state) (value ?v))
 =>
 (assert (criterion (candidate ?id) (key acoustic-check) (surface ceiling) (scene all) (priority hard_safety) (status (if (and (eq ?state known) (eq ?v verified_suitable)) then satisfied else (if (and (eq ?state known) (eq ?v unsuitable)) then unsatisfied else unknown))) (rule acoustic-check) (reason "Required actual suitability check; unknown evidence cannot pass. See scoped input and reference."))))

(defrule local-safety
 (declare (salience 200))
 (phase (name evaluate))
 (candidate (id ?id))
 
 (input (key local_safety_status) (scope room) (scope-id room) (status ?state) (value ?v))
 =>
 (assert (criterion (candidate ?id) (key local-safety) (surface room) (scene all) (priority hard_safety) (status (if (and (eq ?state known) (eq ?v verified_suitable)) then satisfied else (if (and (eq ?state known) (eq ?v unsuitable)) then unsatisfied else unknown))) (rule local-safety) (reason "Required actual suitability check; unknown evidence cannot pass. See scoped input and reference."))))

(defrule substrate-gate
 (declare (salience 200))
 (phase (name evaluate))
 (candidate (id ?id))
 (input (key substrate_condition) (scope surface) (scope-id wall) (status known) (value degraded))
 =>
 (assert (criterion (candidate ?id) (key substrate-ready) (surface wall) (scene all) (priority hard_safety) (status unknown) (rule substrate-gate) (reason "Degraded substrate requires repair and verification before final specification."))))

(defrule outside-scope
 (declare (salience 200))
 (phase (name evaluate))
 (candidate (id ?id))
 (input (key room_type) (scope room) (scope-id room) (status known) (value healthcare|public|other))
 =>
 (assert (criterion (candidate ?id) (key professional-scope) (surface room) (scene all) (priority hard_safety) (status unknown) (rule outside-scope) (reason "Complex use is concept-only pending qualified professional review."))))

(defrule leather-gate
 (declare (salience 200))
 (phase (name evaluate))
 (candidate (id ?id))
 (input (key floor_material) (scope surface) (scope-id floor) (status known) (value leather))
 (input (key moisture_exposure) (scope surface) (scope-id floor) (status known) (value wet))
 =>
 (assert (criterion (candidate ?id) (key wet-leather) (surface floor) (scene all) (priority hard_safety) (status unsatisfied) (rule leather-gate) (reason "Wet-area leather is excluded by the adopted prototype policy."))))

(defrule ceiling-higher-fit
 (declare (salience 40))
 (phase (name evaluate))
 (candidate (id ?id))
 (input (key spatial_goal) (scope room) (scope-id room) (status known) (value higher))
 (input (key spatial_priority) (scope room) (scope-id room) (status known) (value ?priority))
 
 (swatch (candidate ?id) (surface ceiling) (l ?c))
 (swatch (candidate ?id) (surface wall) (l ?w))
 =>
 (assert (criterion (candidate ?id) (key ceiling-direction) (surface ceiling) (scene all) (priority (if (eq ?priority essential) then hard_client else ?priority)) (status (if (> ?c ?w) then satisfied else unsatisfied)) (rule ceiling-higher-fit) (reason "Relative digital ceiling/wall lightness implements the chosen perceptual direction; not a physical dimension claim."))))

(defrule ceiling-lower-fit
 (declare (salience 40))
 (phase (name evaluate))
 (candidate (id ?id))
 (input (key spatial_goal) (scope room) (scope-id room) (status known) (value lower))
 (input (key spatial_priority) (scope room) (scope-id room) (status known) (value ?priority))
 
 (swatch (candidate ?id) (surface ceiling) (l ?c))
 (swatch (candidate ?id) (surface wall) (l ?w))
 =>
 (assert (criterion (candidate ?id) (key ceiling-direction) (surface ceiling) (scene all) (priority (if (eq ?priority essential) then hard_client else ?priority)) (status (if (< ?c ?w) then satisfied else unsatisfied)) (rule ceiling-lower-fit) (reason "Relative digital ceiling/wall lightness implements the chosen perceptual direction; not a physical dimension claim."))))

(defrule spatial-conflict
 (declare (salience 100))
 (phase (name evaluate))
 (candidate (id ?id))
 (input (key spatial_goal) (scope room) (scope-id room) (status known) (value higher_and_lower))
 (input (key spatial_priority) (scope room) (scope-id room) (status known) (value ?p))
 =>
 (assert (criterion (candidate ?id) (key ceiling-direction) (surface ceiling) (scene all) (priority (if (eq ?p essential) then hard_client else ?p)) (status (if (eq ?p essential) then unsatisfied else unknown)) (rule spatial-conflict) (reason "Opposing goals on one ceiling require a revised goal or priority; safety cannot be waived."))))

(defrule spatial-priority-missing
 (declare (salience 40))
 (phase (name evaluate))
 (candidate (id ?id))
 (input (key spatial_goal) (scope room) (scope-id room) (status known) (value higher|lower|higher_and_lower))
 (input (key spatial_priority) (scope room) (scope-id room) (status ?s&~known))
 =>
 (assert (criterion (candidate ?id) (key ceiling-direction) (surface ceiling) (scene all) (priority valuable) (status unknown) (rule spatial-priority-missing) (reason "Specify the spatial goal priority before ranking this criterion."))))

(defrule light-base
 (declare (salience 40))
 (phase (name evaluate))
 (candidate (id ?id))
 (design-strategy (key light-surfaces))
 (swatch (candidate ?id) (surface wall) (l ?l))
 (parameter (key light-base-min) (value ?min))
 =>
 (assert (criterion (candidate ?id) (key light-base) (surface room) (scene all) (priority valuable) (status (if (>= ?l ?min) then satisfied else unsatisfied)) (rule light-base) (reason "A light digital wall base is a valuable prototype design response to reported dimness; actual lighting and LRV still need review."))))

(defrule mood-quiet
 (declare (salience 40))
 (phase (name evaluate))
 (candidate (id ?id))
 (input (key mood) (scope room) (scope-id room) (status known) (value serene|mellow))
 (input (key mood_priority) (scope room) (scope-id room) (status known) (value ?p))
 (swatch (candidate ?id) (surface wall) (c ?c) (l ?l))
 (parameter (key quiet-chroma-max) (value ?max))
 =>
 (assert (criterion (candidate ?id) (key mood-fit) (surface room) (scene all) (priority ?p) (status (if (and (<= ?c ?max) (>= ?l 50)) then satisfied else unsatisfied)) (rule mood-quiet) (reason "Proposed quiet-base mapping: restrained digital chroma and moderate/light base; no psychological guarantee."))))

(defrule mood-earthy
 (declare (salience 40))
 (phase (name evaluate))
 (candidate (id ?id))
 (input (key mood) (scope room) (scope-id room) (status known) (value earthy))
 (input (key mood_priority) (scope room) (scope-id room) (status known) (value ?p))
 (swatch (candidate ?id) (surface wall) (h ?h) (c ?c))
 =>
 (assert (criterion (candidate ?id) (key mood-fit) (surface room) (scene all) (priority ?p) (status (if (and (> ?c 8) (>= ?h 35) (<= ?h 170)) then satisfied else unsatisfied)) (rule mood-earthy) (reason "Proposed earthy mapping uses warm/green digital hue sectors; actual preference takes precedence."))))

(defrule mood-drama
 (declare (salience 40))
 (phase (name evaluate))
 (candidate (id ?id))
 (input (key mood) (scope room) (scope-id room) (status known) (value dramatic))
 (input (key mood_priority) (scope room) (scope-id room) (status known) (value ?p))
 (swatch (candidate ?id) (surface wall) (l ?w))
 (swatch (candidate ?id) (surface accent) (l ?a))
 =>
 (assert (criterion (candidate ?id) (key mood-fit) (surface room) (scene all) (priority ?p) (status (if (>= (abs (- ?w ?a)) 30) then satisfied else unsatisfied)) (rule mood-drama) (reason "Proposed dramatic accent mapping: digital L* difference of at least 30; a heuristic, not a standard."))))

(defrule mood-energy
 (declare (salience 40))
 (phase (name evaluate))
 (candidate (id ?id))
 (input (key mood) (scope room) (scope-id room) (status known) (value energetic))
 (input (key mood_priority) (scope room) (scope-id room) (status known) (value ?p))
 (swatch (candidate ?id) (surface accent) (c ?c))
 =>
 (assert (criterion (candidate ?id) (key mood-fit) (surface room) (scene all) (priority ?p) (status (if (>= ?c 40) then satisfied else unsatisfied)) (rule mood-energy) (reason "Proposed energetic accent mapping uses chroma >=40; not a prediction of emotion."))))

(defrule mood-missing
 (declare (salience 40))
 (phase (name evaluate))
 (candidate (id ?id))
 (input (key mood) (scope room) (scope-id room) (status ?s&~known))
 =>
 (assert (criterion (candidate ?id) (key mood-fit) (surface room) (scene all) (priority optional) (status unknown) (rule mood-missing) (reason "Desired atmosphere is unresolved; unknown contributes no satisfaction."))))

(defrule theme-natural
 (declare (salience 40))
 (phase (name evaluate))
 (candidate (id ?id))
 (input (key theme) (scope room) (scope-id room) (status known) (value tropical_natural|tropical_courtyard|rustic))
 (swatch (candidate ?id) (surface wall) (c ?c))
 =>
 (assert (criterion (candidate ?id) (key theme-fit) (surface room) (scene all) (priority optional) (status (if (<= ?c 35) then satisfied else unsatisfied)) (rule theme-natural) (reason "Proposed material-led theme proxy checks restrained digital wall chroma. Retained anchors and physical samples are evaluated separately; this rule does not establish material compatibility."))))

(defrule theme-expressive
 (declare (salience 40))
 (phase (name evaluate))
 (candidate (id ?id))
 (input (key theme) (scope room) (scope-id room) (status known) (value tropical_expressive))
 (swatch (candidate ?id) (surface accent) (c ?c))
 =>
 (assert (criterion (candidate ?id) (key theme-fit) (surface room) (scene all) (priority optional) (status (if (>= ?c 40) then satisfied else unsatisfied)) (rule theme-expressive) (reason "Proposed expressive theme mapping offers vivid accents; no exact historical colour specification."))))

(defrule exclusion-check
 (declare (salience 150))
 (phase (name evaluate))
 (candidate (id ?id))
 (input (key excluded_family) (scope room) (scope-id room) (status known) (value ?f))
 (input (key exclusion_scope) (scope room) (scope-id room) (status known) (value ?scope))
 (test (neq ?f none))
 (hue (candidate ?id) (surface ?s) (family ?actual))
 (swatch (candidate ?id) (surface ?s) (retained ?retained))
 (test (or (eq ?scope all) (eq ?retained no)))
 =>
 (assert (criterion (candidate ?id) (key essential-exclusion) (surface ?s) (scene all) (priority hard_client) (status (if (eq ?actual ambiguous) then unknown else (if (eq ?f ?actual) then unsatisfied else satisfied))) (rule exclusion-check) (reason "User-confirmed essential exclusion evaluated against proposed digital hue categories. Near a hue boundary the result is unknown: confirm the actual colour category or compare a different candidate. Retained conflict requires revising client scope or retention, never silent recolouring."))))

(defrule exclusion-scope-missing
 (declare (salience 150))
 (phase (name evaluate))
 (candidate (id ?id))
 (input (key excluded_family) (scope room) (scope-id room) (status known) (value ?f&~none))
 (input (key exclusion_scope) (scope room) (scope-id room) (status ?s&~known))
 =>
 (assert (criterion (candidate ?id) (key essential-exclusion) (surface room) (scene all) (priority hard_client) (status unknown) (rule exclusion-scope-missing) (reason "Essential exclusion scope is unknown; clarify retained versus changeable surfaces."))))

(defrule boundary-screen-unknown
 (declare (salience 200)) (phase (name evaluate)) (candidate (id ?id))
 (input (key critical_boundary) (status ?s&~known))
 => (assert (criterion (candidate ?id) (key boundary-screen) (priority hard_safety) (status unknown) (rule boundary-screen-unknown) (reason "The need for a critical boundary review has not been established."))))

(defrule essential-failure-support
 (phase (name evaluate))
 (criterion (candidate ?id) (key ?key) (surface ?surface) (scene ?scene) (priority hard_safety|hard_client) (status unsatisfied))
 => (assert (support (candidate ?id) (key ?key) (surface ?surface) (scene ?scene) (source B02-R011) (rule essential-failure-support))))

(defrule safety-failure-support
 (phase (name evaluate))
 (criterion (candidate ?id) (key ?key) (surface ?surface) (scene ?scene) (priority hard_safety) (status unsatisfied))
 => (assert (support (candidate ?id) (key ?key) (surface ?surface) (scene ?scene) (source B12-R013) (rule safety-failure-support))))
