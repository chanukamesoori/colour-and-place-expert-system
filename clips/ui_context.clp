; Explicit UI evidence projections and optional preference; no source-prose compilation.

(defrule missing-visual_review
 (declare (salience 100)) (phase (name infer))
 (input (key visual_difficulty) (status known) (value fine_detail|locating_controls|adapting))
 (input (key visual_review) (status ?s&~known))
 => (assert (information-gap (key visual_review) (surface boundary) (rule missing-visual_review)
  (reason "The reported functional visual difficulty has no documented review outcome. A skipped or pending review cannot be treated as suitable."))))

(defrule missing-floor_wear_suitability
 (declare (salience 100)) (phase (name infer))
 (input (key traffic_level) (status known) (value high))
 (input (key floor_wear_suitability) (status ?s&~known))
 => (assert (information-gap (key floor_wear_suitability) (surface floor) (rule missing-floor_wear_suitability)
  (reason "The proposed floor's suitability for reported high traffic is unresolved. Record actual wear/cleaning evidence; no default approval is provided."))))
(defrule missing-local_safety_status
 (declare (salience 100))
 (phase (name infer))
 (input (key room_type) (status known))
 (input (key local_safety_status) (status ?s&~known))
 => (assert (information-gap (key local_safety_status) (surface room) (rule missing-local_safety_status) (reason "Applicable material safety and suitability evidence is unresolved."))))

(defrule missing-critical_boundary
 (declare (salience 100))
 (phase (name infer))
 (input (key room_type) (status known))
 (input (key critical_boundary) (status ?s&~known))
 => (assert (information-gap (key critical_boundary) (surface room) (rule missing-critical_boundary) (reason "The need for a critical boundary visibility check is unresolved."))))

(defrule missing-slip_suitability
 (declare (salience 100))
 (phase (name infer))
 (or (input (key room_type) (status known) (value bathroom)) (input (key moisture_exposure) (status known) (value wet|splash)))
 (input (key slip_suitability) (status ?s&~known))
 => (assert (information-gap (key slip_suitability) (surface floor) (rule missing-slip_suitability) (reason "Actual wet-floor slip evidence is missing; gloss or texture cannot establish safety."))))

(defrule missing-moisture_suitability
 (declare (salience 100))
 (phase (name infer))
 (or (input (key room_type) (status known) (value bathroom)) (input (key moisture_exposure) (status known) (value wet|splash)) (and (input (key floor_material) (status known) (value timber)) (input (key moisture_exposure) (status known) (value humid))))
 (input (key moisture_suitability) (status ?s&~known))
 => (assert (information-gap (key moisture_suitability) (surface floor) (rule missing-moisture_suitability) (reason "The product, substrate and wet-use assembly still need documented suitability."))))

(defrule missing-boundary_visibility
 (declare (salience 100))
 (phase (name infer))
 (input (key critical_boundary) (status known) (value yes))
 (input (key boundary_visibility) (status ?s&~known))
 => (assert (information-gap (key boundary_visibility) (surface boundary) (rule missing-boundary_visibility) (reason "An identified critical boundary needs actual visibility evidence."))))

(defrule missing-finish_washability
 (declare (salience 100))
 (phase (name infer))
 (input (key cleaning_frequency) (status known) (value frequent))
 (input (key finish_washability) (status ?s&~known))
 => (assert (information-gap (key finish_washability) (surface wall) (rule missing-finish_washability) (reason "Frequent wall cleaning requires documented washability."))))

(defrule missing-acoustic_suitability
 (declare (salience 100))
 (phase (name infer))
 (input (key acoustic_requirement) (status known) (value essential))
 (input (key acoustic_suitability) (status ?s&~known))
 => (assert (information-gap (key acoustic_suitability) (surface ceiling) (rule missing-acoustic_suitability) (reason "Essential sound absorption performance needs documented evidence."))))

(defrule ask-preferred_family
 (declare (salience 100))
 (phase (name elicit))
 (input (key room_type) (status known))
 (input (key preferred_family) (status unknown) (supplied no))
 => (assert (question-request (key preferred_family) (priority 845) (rule ask-preferred_family) (reason "An explicit optional colour preference is more specific than a generic theme association; essential constraints remain separate."))))

(defrule preferred-colour-fit
 (declare (salience 40))
 (phase (name evaluate))
 (input (key preferred_family) (status known) (value ?preferred&~none))
 (candidate (id ?id))
 (hue (candidate ?id) (surface wall) (family ?wall))
 (hue (candidate ?id) (surface accent) (family ?accent))
 => (assert (criterion (candidate ?id) (key preferred-family) (priority optional)
 (status (if (or (eq ?preferred ?wall) (eq ?preferred ?accent)) then satisfied else (if (or (eq ?wall ambiguous) (eq ?accent ambiguous)) then unknown else unsatisfied)))
 (rule preferred-colour-fit) (reason "Optional client colour preference compared with the wall and accent using the stated digital hue vocabulary. Essential constraints dominate; ambiguous categories remain unresolved."))))
