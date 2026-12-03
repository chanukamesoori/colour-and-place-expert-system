; Source-backed qualitative objectives; numerical proxies remain explicit prototype parameters.
(defrule observe-limited-daylight
 (phase (name infer))
 (input (key daylight_level) (status known) (value low))
 => (assert (contextual-observation (key limited-daylight) (value reported) (rule observe-limited-daylight))))

(defrule derive-brightness-support
 (phase (name infer))
 (contextual-observation (key limited-daylight))
 => (assert (design-requirement (key brightness-support) (criterion-key light-base) (goal light-surfaces) (priority valuable) (rule derive-brightness-support)
 (reason "Reported limited daylight motivates a lighter digital wall/ceiling proposal and lighting review; no actual illuminance or reflectance is inferred."))))

(defrule select-light-surface-strategy
 (phase (name infer))
 (design-requirement (key brightness-support) (priority ?p))
 => (assert (design-strategy (key light-surfaces) (requirement brightness-support) (goal light-wall-and-ceiling) (priority ?p) (rule select-light-surface-strategy))))

(defrule ceiling-light-support
 (phase (name evaluate))
 (design-strategy (key light-surfaces) (priority ?p))
 (swatch (candidate ?id) (surface ceiling) (l ?l))
 (parameter (key light-base-min) (value ?min))
 => (assert (criterion (candidate ?id) (key ceiling-light-support) (surface ceiling) (priority ?p)
 (status (if (>= ?l ?min) then satisfied else unsatisfied)) (rule ceiling-light-support)
 (reason "Reported dimness led to a lighter-surface strategy. This ceiling meets or misses the declared digital L* proxy; physical reflectance and light distribution still require review."))))

(defrule derive-task-restraint
 (phase (name infer))
 (input (key activity) (status known) (value concentration|computer_work))
 => (assert (design-requirement (key task-restraint) (criterion-key task-field) (surface wall) (goal restrained) (priority valuable) (rule derive-task-restraint)
 (reason "Concentration calls for a restrained task field under C06; accent preferences remain distinct and physical comfort needs review."))))

(defrule select-restrained-base
 (phase (name infer))
 (design-requirement (key task-restraint) (priority ?p))
 => (assert (design-strategy (key restrained-task-field) (requirement task-restraint) (surface wall) (goal restrained) (priority ?p) (rule select-restrained-base))))

(defrule evaluate-task-field
 (phase (name evaluate))
 (design-strategy (key restrained-task-field) (priority ?p))
 (swatch (candidate ?id) (surface wall) (c ?c))
 (parameter (key quiet-chroma-max) (value ?max))
 => (assert (criterion (candidate ?id) (key task-field) (surface wall) (tier functional) (priority ?p) (status (if (<= ?c ?max) then satisfied else unsatisfied)) (rule evaluate-task-field)
 (reason "A concentration requirement selects a restrained wall/task-field strategy. Chroma is compared to the declared digital proxy; this does not establish actual visual comfort or glare performance."))))

(defrule task-mood-tradeoff
 (phase (name infer))
 (design-strategy (key restrained-task-field))
 (input (key mood) (status known) (value energetic|dramatic))
 => (assert (advice (key task-mood-tradeoff) (kind conflict) (rule task-mood-tradeoff)
 (text "Keep stimulation in the accent rather than the main task-field wall. Task restraint and your mood preference are evaluated separately; an unresolved physical comfort check cannot be offset by styling."))))

(defrule observe-retained-surface
 (phase (name infer))
 (input (key ?key&retained_wall|retained_ceiling|retained_floor|retained_accent) (scope-id ?surface) (status known) (value ?hex))
 => (assert (contextual-observation (key retained-surface) (surface ?surface) (value ?hex) (rule observe-retained-surface))))

(defrule require-retained-anchor
 (phase (name infer))
 (contextual-observation (key retained-surface) (surface ?surface) (value ?hex))
 => (assert (design-requirement (key retained-anchor) (criterion-key retained-anchor) (surface ?surface) (goal ?hex) (priority hard_client) (rule require-retained-anchor)
 (reason "The user explicitly retains this surface. Preserve the exact digital anchor; this is not a physical material compatibility judgment."))))

(defrule evaluate-retained-anchor
 (phase (name evaluate))
 (design-requirement (key retained-anchor) (surface ?surface) (goal ?hex))
 (swatch (candidate ?id) (surface ?surface) (hex ?actual))
 => (assert (criterion (candidate ?id) (key retained-anchor) (surface ?surface) (priority hard_client) (status (if (eq ?actual ?hex) then satisfied else unsatisfied)) (rule evaluate-retained-anchor)
 (reason "Candidate surface compared directly with the declared retained HEX anchor. Altering it fails the client constraint; matching it does not certify texture, gloss or physical appearance."))))

(defrule select-material-adjacency-review
 (phase (name infer))
 (design-requirement (key retained-anchor) (surface ?surface))
 (input (key retained_material) (status known) (value ?m&~none))
 => (assert (design-strategy (key paired-material-review) (requirement retained-anchor) (surface ?surface) (goal ?m) (priority hard_safety) (rule select-material-adjacency-review))))

(defrule material-review-action
 (phase (name infer))
 (design-strategy (key paired-material-review) (surface ?s) (goal ?m))
 => (assert (advice (key paired-material-review) (surface ?s) (rule material-review-action)
 (text "Review proposed colours beside the retained material with its actual texture and finish in day/evening light. The existing candidate-specific sample gates carry this check; no second evidence vote or HEX-based compatibility pass is added."))))

(defrule derive-spatial-direction
 (phase (name infer))
 (input (key spatial_goal) (status known) (value ?g&wider|narrower|deeper|shorter))
 (input (key spatial_priority) (status ?state) (value ?p))
 => (assert (design-strategy (key spatial-direction) (requirement essential-spatial) (goal ?g)
 (priority (if (eq ?state known) then (canonical-priority ?p) else valuable)) (rule derive-spatial-direction))))

(defrule evaluate-spatial-direction
 (phase (name evaluate))
 (design-strategy (key spatial-direction) (goal ?g) (priority ?p))
 (input (key spatial_priority) (status ?state))
 (swatch (candidate ?id) (surface wall) (l ?wl) (c ?wc) (h ?wh))
 (swatch (candidate ?id) (surface accent) (l ?al) (c ?ac) (h ?ah))
 (parameter (key tone-pale-min) (value ?pale))
 (parameter (key quiet-chroma-max) (value ?quiet))
 (parameter (key relationship-neutral-max) (value ?neutral))
 =>
 (bind ?l (if (or (eq ?g wider) (eq ?g narrower)) then ?wl else ?al))
 (bind ?c (if (or (eq ?g wider) (eq ?g narrower)) then ?wc else ?ac))
 (bind ?h (if (or (eq ?g wider) (eq ?g narrower)) then ?wh else ?ah))
 (bind ?cool (and (> ?h 173) (< ?h 297)))
 (bind ?warm (or (< ?h 97) (> ?h 343)))
 (bind ?status unknown)
 (if (and (eq ?state known) (> ?c ?neutral) (or ?cool ?warm)) then
  (bind ?fits (if (or (eq ?g wider) (eq ?g deeper)) then (and ?cool (>= ?l ?pale) (<= ?c ?quiet)) else ?warm))
  (bind ?status (if ?fits then satisfied else unsatisfied)))
 (assert (criterion (candidate ?id) (key spatial-direction) (priority ?p) (status ?status) (rule evaluate-spatial-direction)
 (reason "Explicit spatial strategy compares the main-wall proxy for side walls, or accent-wall proxy for the end wall: pale/cool for wider/deeper, warm for narrower/shorter. Declared Lab proxies are not geometry thresholds or proof of perceived dimensions. Neutral/intermediate hue, a 3-degree hue boundary band or missing priority remains unknown; actual placement/sample review is required."))))

(defrule calm-accent-strategy
 (phase (name infer))
 (input (key colour_relationship) (status known) (value complementary))
 (input (key mood) (status known) (value serene|mellow))
 => (assert (design-strategy (key controlled-complement) (requirement colour-relationship) (surface accent) (goal softened) (priority optional) (rule calm-accent-strategy))))

(defrule evaluate-calm-complement
 (phase (name evaluate))
 (design-strategy (key controlled-complement) (priority ?p))
 (swatch (candidate ?id) (surface accent) (c ?c) (l ?l))
 (parameter (key quiet-chroma-max) (value ?quiet))
 (parameter (key tone-deep-max) (value ?deep))
 => (assert (criterion (candidate ?id) (key calm-accent) (surface accent) (priority ?p) (status (if (or (<= ?c ?quiet) (<= ?l ?deep)) then satisfied else unsatisfied)) (rule evaluate-calm-complement)
 (reason "For the explicitly calm complementary brief, compare softened or deeper accent nuances. This is a separate accent-allocation objective, not another vote for the same hue relationship or a universal harmony formula."))))

(defrule mood-priority-unresolved
 (phase (name evaluate))
 (candidate (id ?id))
 (input (key mood) (status known) (value ?m&~none))
 (input (key mood_priority) (status ?s&~known))
 => (assert (criterion (candidate ?id) (key mood-fit) (priority optional) (status unknown) (rule mood-priority-unresolved)
 (reason "A mood was supplied but its priority is unresolved. No satisfaction is assigned until that preference is scoped."))))

(defrule shading-review-context
 (phase (name infer))
 (input (key direct_sun) (status known) (value yes))
 (input (key shading) (status known) (value ?shade))
 => (assert (contextual-observation (key sun-review) (value ?shade) (rule shading-review-context))))

(defrule sun-review-strategy
 (phase (name infer))
 (contextual-observation (key sun-review) (value ?shade))
 => (assert (design-strategy (key sun-sample) (requirement sample-review) (goal ?shade) (priority hard_safety) (rule sun-review-strategy))))

(defrule sun-review-action
 (phase (name infer))
 (design-strategy (key sun-sample) (goal ?shade))
 => (assert (advice (key sun-sample) (rule sun-review-action)
 (text (if (eq ?shade none) then "Direct sun with no reported shading: assess exposed samples and investigate shading/glare before specification." else "Direct sun with reported shading: compare samples in both shaded and exposed conditions; shading does not establish glare or material suitability.")))))

(defrule rendering-data-action
 (phase (name infer))
 (input (key cri_ra) (status known) (value ?cri))
 (input (key cct_k) (status known) (value ?cct))
 => (assert (advice (key rendering-data-action) (rule rendering-data-action)
 (text "CCT and CRI are recorded independently. Neither predicts this material's appearance or supplies a sample pass; compare the chosen finishes under the actual source before specification."))))

(defrule exterior-context-review
 (phase (name infer))
 (input (key exterior_reflection) (status known) (value vegetation|coloured_surface))
 => (assert (design-strategy (key exterior-sample) (requirement sample-review) (goal actual-surround) (priority hard_safety) (rule exterior-context-review))))

(defrule exterior-review-action
 (phase (name infer))
 (design-strategy (key exterior-sample))
 => (assert (advice (key exterior-sample) (rule exterior-review-action)
 (text "The recorded vegetation/coloured exterior context requires sample comparison at the actual opening. No colour cast is numerically predicted; day/evening sample evidence must reflect this context."))))

(defrule derive-accent-allocation
 (phase (name infer))
 (input (key mood) (status known) (value energetic))
 => (assert (design-requirement (key accent-allocation) (criterion-key accent-allocation) (surface accent) (goal stronger-than-base) (priority optional) (rule derive-accent-allocation)
 (reason "The explicitly energetic atmosphere suggests exploring stronger accents around a supporting base rather than treating every surface as an equal-area swatch."))))

(defrule select-accent-allocation
 (phase (name infer))
 (design-requirement (key accent-allocation) (priority ?p))
 => (assert (design-strategy (key accent-allocation) (requirement accent-allocation) (surface accent) (goal stronger-than-base) (priority ?p) (rule select-accent-allocation))))

(defrule evaluate-accent-allocation
 (phase (name evaluate))
 (design-strategy (key accent-allocation) (priority ?p))
 (swatch (candidate ?id) (surface wall) (c ?wc))
 (swatch (candidate ?id) (surface accent) (c ?ac))
 => (assert (criterion (candidate ?id) (key accent-allocation) (surface accent) (priority ?p) (status (if (> ?ac ?wc) then satisfied else unsatisfied)) (rule evaluate-accent-allocation)
 (reason "For the requested energetic mood, compare an accent with stronger digital chroma than the main-wall base. Actual visible areas must be reviewed; this relative role heuristic imposes no universal percentage or psychological guarantee."))))
