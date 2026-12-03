; Authored explicit productions; see executable_rule_map.json.

(defrule ask-colour_relationship
 (declare (salience 100)) (phase (name elicit))
 (input (key preferred_family) (status known) (value ?f&~none))
 (input (key colour_relationship) (status unknown) (supplied no))
 => (assert (question-request (key colour_relationship) (priority 620) (rule ask-colour_relationship)
  (reason "An explicit preferred colour can be explored with related, opposing or freely chosen accents. This is optional; no formula guarantees harmony."))))

(defrule ask-composition_priority
 (declare (salience 100)) (phase (name elicit))
 (or (input (key colour_relationship) (status known) (value monochromatic|analogous|complementary))
     (input (key tone_goal) (status known) (value bright|dark|pale|deep)))
 (input (key composition_priority) (status unknown) (supplied no))
 => (assert (question-request (key composition_priority) (priority 790) (rule ask-composition_priority)
  (reason "Record the relative importance of the stated colour/tone preference before comparing it. These soft heuristics cannot override essential constraints."))))

(defrule ask-daylight_obstruction
 (declare (salience 100)) (phase (name elicit))
 (input (key daylight_level) (status known) (value low))
 (input (key daylight_obstruction) (status unknown) (supplied no))
 => (assert (question-request (key daylight_obstruction) (priority 700) (rule ask-daylight_obstruction)
  (reason "Blocked light may need furniture or site review before a palette change. Report only observed obstructions; no measurement is assumed."))))

(defrule ask-window_arrangement
 (declare (salience 100)) (phase (name elicit))
 (input (key daylight_level) (status known) (value low))
 (input (key window_arrangement) (status unknown) (supplied no))
 => (assert (question-request (key window_arrangement) (priority 690) (rule ask-window_arrangement)
  (reason "Opening arrangement determines whether a single-sided depth screen or courtyard review applies. No geometry is guessed."))))

(defrule ask-exterior_reflection
 (declare (salience 100)) (phase (name elicit))
 (input (key courtyard_visible) (status known) (value yes))
 (input (key exterior_reflection) (status unknown) (supplied no))
 => (assert (question-request (key exterior_reflection) (priority 610) (rule ask-exterior_reflection)
  (reason "A visible courtyard may reflect useful or coloured light. Ask what actually reflects into the room before giving specific context advice."))))

(defrule ask-task_location
 (declare (salience 100)) (phase (name elicit))
 (input (key activity) (status known) (value reading|computer_work|concentration))
 (input (key task_location) (status unknown) (supplied no))
 => (assert (question-request (key task_location) (priority 710) (rule ask-task_location)
  (reason "A fixed task can use targeted task lighting; moving tasks need flexible distribution. Task type alone does not establish its location."))))

(defrule ask-visual_difficulty
 (declare (salience 100)) (phase (name elicit))
 (input (key activity) (status known) (value reading|computer_work|concentration))
 (input (key visual_difficulty) (status unknown) (supplied no))
 => (assert (question-request (key visual_difficulty) (priority 815) (rule ask-visual_difficulty)
  (reason "Ask about actual visual difficulties in the task rather than inferring them from age, identity or colour preference."))))

(defrule ask-visual_review
 (declare (salience 100)) (phase (name elicit))
 (input (key visual_difficulty) (status known) (value fine_detail|locating_controls|adapting))
 (input (key visual_review) (status unknown) (supplied no))
 => (assert (question-request (key visual_review) (critical yes) (priority 986) (rule ask-visual_review)
  (reason "The reported functional visual difficulty needs assessment under actual use and lighting. Screen contrast or a preferred hue cannot verify it."))))

(defrule ask-floor_wear_suitability
 (declare (salience 100)) (phase (name elicit))
 (input (key traffic_level) (status known) (value high))
 (input (key floor_wear_suitability) (status unknown) (supplied no))
 => (assert (question-request (key floor_wear_suitability) (critical yes) (priority 975) (rule ask-floor_wear_suitability)
  (reason "High traffic requires product-specific wear and cleaning suitability. A palette, sheen or generic material name is not performance evidence."))))

(defrule ask-textile_lightfastness
 (declare (salience 100)) (phase (name elicit))
 (input (key direct_sun) (status known) (value yes))
 (input (key textiles_present) (status known) (value yes))
 (input (key lightfastness_status) (status unknown) (supplied no))
 => (assert (question-request (key lightfastness_status) (priority 660) (rule ask-textile_lightfastness)
  (reason "Confirmed sun-exposed textiles need actual product lightfastness evidence; no fibre is automatically suitable."))))

(defrule ask-room_type
 (declare (salience 100))
 (phase (name elicit))
 
 (input (key room_type) (scope room) (scope-id room) (status unknown) (supplied no))
 
 =>
 (assert (question-request (key room_type) (priority 1000) (rule ask-room_type) (reason "Room use determines which functional and safety questions apply."))))

(defrule ask-activity
 (declare (salience 100))
 (phase (name elicit))
 (input (key room_type) (scope room) (scope-id room) (status known) (value ?room))
 (input (key activity) (scope room) (scope-id room) (status unknown) (supplied no))
 (test (neq ?room unknown))
 =>
 (assert (question-request (key activity) (priority 900) (rule ask-activity) (reason "This input determines applicable requirements; unknown remains unresolved."))))

(defrule ask-spatial_goal
 (declare (salience 100))
 (phase (name elicit))
 (input (key room_type) (scope room) (scope-id room) (status known) (value ?room))
 (input (key spatial_goal) (scope room) (scope-id room) (status unknown) (supplied no))
 (test (neq ?room unknown))
 =>
 (assert (question-request (key spatial_goal) (priority 890) (rule ask-spatial_goal) (reason "This input determines applicable requirements; unknown remains unresolved."))))

(defrule ask-daylight_level
 (declare (salience 100))
 (phase (name elicit))
 (input (key room_type) (scope room) (scope-id room) (status known) (value ?room))
 (input (key daylight_level) (scope room) (scope-id room) (status unknown) (supplied no))
 (test (neq ?room unknown))
 =>
 (assert (question-request (key daylight_level) (priority 880) (rule ask-daylight_level) (reason "This input determines applicable requirements; unknown remains unresolved."))))

(defrule ask-theme
 (declare (salience 100))
 (phase (name elicit))
 (input (key room_type) (scope room) (scope-id room) (status known) (value ?room))
 (input (key theme) (scope room) (scope-id room) (status unknown) (supplied no))
 (test (neq ?room unknown))
 =>
 (assert (question-request (key theme) (priority 870) (rule ask-theme) (reason "This input determines applicable requirements; unknown remains unresolved."))))

(defrule ask-mood
 (declare (salience 100))
 (phase (name elicit))
 (input (key room_type) (scope room) (scope-id room) (status known) (value ?room))
 (input (key mood) (scope room) (scope-id room) (status unknown) (supplied no))
 (test (neq ?room unknown))
 =>
 (assert (question-request (key mood) (priority 860) (rule ask-mood) (reason "This input determines applicable requirements; unknown remains unresolved."))))

(defrule ask-retained_material
 (declare (salience 100))
 (phase (name elicit))
 (input (key room_type) (scope room) (scope-id room) (status known) (value ?room))
 (input (key retained_material) (scope room) (scope-id room) (status unknown) (supplied no))
 (test (neq ?room unknown))
 =>
 (assert (question-request (key retained_material) (priority 850) (rule ask-retained_material) (reason "This input determines applicable requirements; unknown remains unresolved."))))

(defrule ask-excluded_family
 (declare (salience 100))
 (phase (name elicit))
 (input (key room_type) (scope room) (scope-id room) (status known) (value ?room))
 (input (key excluded_family) (scope room) (scope-id room) (status unknown) (supplied no))
 (test (neq ?room unknown))
 =>
 (assert (question-request (key excluded_family) (priority 840) (rule ask-excluded_family) (reason "This input determines applicable requirements; unknown remains unresolved."))))

(defrule ask-glare
 (declare (salience 100))
 (phase (name elicit))
 (input (key room_type) (scope room) (scope-id room) (status known) (value ?room))
 (input (key glare) (scope room) (scope-id room) (status unknown) (supplied no))
 (test (neq ?room unknown))
 =>
 (assert (question-request (key glare) (priority 830) (rule ask-glare) (reason "This input determines applicable requirements; unknown remains unresolved."))))

(defrule ask-critical_boundary
 (declare (salience 100))
 (phase (name elicit))
 (input (key room_type) (scope room) (scope-id room) (status known) (value ?room))
 (input (key critical_boundary) (scope room) (scope-id room) (status unknown) (supplied no))
 (test (neq ?room unknown))
 =>
 (assert (question-request (critical yes) (key critical_boundary) (priority 820) (rule ask-critical_boundary) (reason "This input determines applicable requirements; unknown remains unresolved."))))

(defrule ask-occupancy_period
 (declare (salience 100))
 (phase (name elicit))
 (input (key room_type) (scope room) (scope-id room) (status known) (value ?room))
 (input (key occupancy_period) (scope room) (scope-id room) (status unknown) (supplied no))
 (test (neq ?room unknown))
 =>
 (assert (question-request (key occupancy_period) (priority 810) (rule ask-occupancy_period) (reason "This input determines applicable requirements; unknown remains unresolved."))))

(defrule ask-local_safety_status
 (declare (salience 100))
 (phase (name elicit))
 (input (key room_type) (scope room) (scope-id room) (status known) (value ?room))
 (input (key local_safety_status) (scope room) (scope-id room) (status unknown) (supplied no))
 (test (neq ?room unknown))
 =>
 (assert (question-request (critical yes) (key local_safety_status) (priority 800) (rule ask-local_safety_status) (reason "This input determines applicable requirements; unknown remains unresolved."))))

(defrule ask-spatial_priority
 (declare (salience 100))
 (phase (name elicit))
 (input (key spatial_goal) (scope room) (scope-id room) (status known) (value ?v))
 (input (key spatial_priority) (scope room) (scope-id room) (status unknown) (supplied no))
 (test (neq ?v none))
 =>
 (assert (question-request (key spatial_priority) (priority 795) (rule ask-spatial_priority) (reason "Record priority or scope before evaluating the stated requirement."))))

(defrule ask-mood_priority
 (declare (salience 100))
 (phase (name elicit))
 (input (key mood) (scope room) (scope-id room) (status known) (value ?v))
 (input (key mood_priority) (scope room) (scope-id room) (status unknown) (supplied no))
 (test (neq ?v none))
 =>
 (assert (question-request (key mood_priority) (priority 795) (rule ask-mood_priority) (reason "Record priority or scope before evaluating the stated requirement."))))

(defrule ask-exclusion_scope
 (declare (salience 100))
 (phase (name elicit))
 (input (key excluded_family) (scope room) (scope-id room) (status known) (value ?v))
 (input (key exclusion_scope) (scope room) (scope-id room) (status unknown) (supplied no))
 (test (neq ?v none))
 =>
 (assert (question-request (key exclusion_scope) (priority 795) (rule ask-exclusion_scope) (reason "Record priority or scope before evaluating the stated requirement."))))

(defrule ask-moisture_exposure
 (declare (salience 100))
 (phase (name elicit))
 (input (key room_type) (scope room) (scope-id room) (status known) (value ?r))
 (input (key moisture_exposure) (scope surface) (scope-id floor) (status unknown) (supplied no))
 (test (or (eq ?r bathroom) (eq ?r kitchen)))
 =>
 (assert (question-request (key moisture_exposure) (priority 780) (rule ask-moisture_exposure) (reason "Wet or frequently cleaned rooms need product and substrate checks."))))

(defrule ask-cleaning_frequency
 (declare (salience 100))
 (phase (name elicit))
 (input (key room_type) (scope room) (scope-id room) (status known) (value ?r))
 (input (key cleaning_frequency) (scope surface) (scope-id wall) (status unknown) (supplied no))
 (test (or (eq ?r bathroom) (eq ?r kitchen)))
 =>
 (assert (question-request (key cleaning_frequency) (priority 780) (rule ask-cleaning_frequency) (reason "Wet or frequently cleaned rooms need product and substrate checks."))))

(defrule ask-substrate_condition
 (declare (salience 100))
 (phase (name elicit))
 (input (key room_type) (scope room) (scope-id room) (status known) (value ?r))
 (input (key substrate_condition) (scope surface) (scope-id wall) (status unknown) (supplied no))
 (test (or (eq ?r bathroom) (eq ?r kitchen)))
 =>
 (assert (question-request (key substrate_condition) (priority 780) (rule ask-substrate_condition) (reason "Wet or frequently cleaned rooms need product and substrate checks."))))

(defrule ask-slip_suitability
 (declare (salience 100))
 (phase (name elicit))
 
 (input (key slip_suitability) (scope surface) (scope-id floor) (status unknown) (supplied no))
 (or (input (key room_type) (scope room) (scope-id room) (status known) (value bathroom)) (input (key moisture_exposure) (scope surface) (scope-id floor) (status known) (value wet|splash)))
 =>
 (assert (question-request (critical yes) (key slip_suitability) (priority 990) (rule ask-slip_suitability) (reason "Wet-floor suitability needs actual product evidence; sheen is not proof."))))

(defrule ask-moisture_suitability
 (declare (salience 100))
 (phase (name elicit))
 
 (input (key moisture_suitability) (scope surface) (scope-id floor) (status unknown) (supplied no))
 (or (input (key room_type) (scope room) (scope-id room) (status known) (value bathroom)) (input (key moisture_exposure) (scope surface) (scope-id floor) (status known) (value wet|splash)) (and (input (key floor_material) (status known) (value timber)) (input (key moisture_exposure) (status known) (value humid))))
 =>
 (assert (question-request (critical yes) (key moisture_suitability) (priority 990) (rule ask-moisture_suitability) (reason "Wet-floor suitability needs actual product evidence; sheen is not proof."))))

(defrule ask-boundary_visibility
 (declare (salience 100))
 (phase (name elicit))
 (input (key critical_boundary) (scope room) (scope-id room) (status known) (value yes))
 (input (key boundary_visibility) (scope surface) (scope-id boundary) (status unknown) (supplied no))
 
 =>
 (assert (question-request (critical yes) (key boundary_visibility) (priority 985) (rule ask-boundary_visibility) (reason "Functional boundary visibility takes precedence over decorative blending."))))

(defrule ask-finish_washability
 (declare (salience 100))
 (phase (name elicit))
 (input (key cleaning_frequency) (scope surface) (scope-id wall) (status known) (value frequent))
 (input (key finish_washability) (scope surface) (scope-id wall) (status unknown) (supplied no))
 
 =>
 (assert (question-request (critical yes) (key finish_washability) (priority 970) (rule ask-finish_washability) (reason "Repeated cleaning requires documented product washability."))))

(defrule ask-window_orientation
 (declare (salience 100))
 (phase (name elicit))
 (input (key daylight_level) (scope room) (scope-id room) (status known) (value ?v))
 (input (key window_orientation) (scope room) (scope-id room) (status unknown) (supplied no))
 
 =>
 (assert (question-request (key window_orientation) (priority 650) (rule ask-window_orientation) (reason "Orientation triggers a site inquiry, not a tropical exposure prediction."))))

(defrule ask-direct_sun
 (declare (salience 100))
 (phase (name elicit))
 (input (key window_orientation) (scope room) (scope-id room) (status known) (value ?orientation))
 (input (key direct_sun) (scope room) (scope-id room) (status unknown) (supplied no))
 
 =>
 (assert (question-request (key direct_sun) (priority 680) (rule ask-direct_sun) (reason "Check actual sun, occupancy and shading; orientation alone cannot establish exposure."))))

(defrule ask-shading
 (declare (salience 100))
 (phase (name elicit))
 (input (key window_orientation) (scope room) (scope-id room) (status known) (value E|W|NE|NW|SE|SW))
 (input (key shading) (scope room) (scope-id room) (status unknown) (supplied no))
 
 =>
 (assert (question-request (key shading) (priority 680) (rule ask-shading) (reason "Check actual sun, occupancy and shading; orientation alone cannot establish exposure."))))

(defrule ask-cct_k
 (declare (salience 100))
 (phase (name elicit))
 (not (input (key consultation_stage) (status known) (value concept)))
 (input (key occupancy_period) (scope room) (scope-id room) (status known) (value evening|day_and_evening))
 (input (key cct_k) (scope lighting_scene) (scope-id evening) (status unknown) (supplied no))
 
 =>
 (assert (question-request (key cct_k) (priority 640) (rule ask-cct_k) (reason "Record the actual electric light source; CCT does not establish rendering or brightness."))))

(defrule ask-cri_ra
 (declare (salience 100))
 (phase (name elicit))
 (input (key cct_k) (scope lighting_scene) (scope-id evening) (status known) (value ?c))
 (input (key cri_ra) (scope lighting_scene) (scope-id evening) (status unknown) (supplied no))
 
 =>
 (assert (question-request (key cri_ra) (priority 645) (rule ask-cri_ra) (reason "Rendering data are independent of CCT; inspect actual samples."))))

(defrule ask-courtyard_visible
 (declare (salience 100))
 (phase (name elicit))
 (input (key theme) (scope room) (scope-id room) (status known) (value tropical_courtyard|tropical_natural))
 (input (key courtyard_visible) (scope room) (scope-id room) (status unknown) (supplied no))
 
 =>
 (assert (question-request (key courtyard_visible) (priority 630) (rule ask-courtyard_visible) (reason "Visible courtyard finishes and vegetation can affect the palette context."))))

(defrule ask-acoustic_suitability
 (declare (salience 100))
 (phase (name elicit))
 (input (key acoustic_requirement) (scope room) (scope-id room) (status known) (value essential))
 (input (key acoustic_suitability) (scope surface) (scope-id ceiling) (status unknown) (supplied no))
 
 =>
 (assert (question-request (critical yes) (key acoustic_suitability) (priority 980) (rule ask-acoustic_suitability) (reason "Acoustic performance must be documented independently of light reflectance."))))

(defrule ask-retained_wall
 (declare (salience 100))
 (phase (name elicit))
 (or (input (key retained_scope) (status known) (value wall|multiple)) (input (key retained_scope) (status ?state&~known)))
 (input (key retained_material) (scope room) (scope-id room) (status known) (value ?m))
 (input (key retained_wall) (scope surface) (scope-id wall) (status unknown) (supplied no))
 (test (neq ?m none))
 =>
 (assert (question-request (key retained_wall) (priority 600) (rule ask-retained_wall) (reason "Record a retained colour only if this surface is staying. Skip other surfaces."))))

(defrule ask-retained_ceiling
 (declare (salience 100))
 (phase (name elicit))
 (or (input (key retained_scope) (status known) (value ceiling|multiple)) (input (key retained_scope) (status ?state&~known)))
 (input (key retained_material) (scope room) (scope-id room) (status known) (value ?m))
 (input (key retained_ceiling) (scope surface) (scope-id ceiling) (status unknown) (supplied no))
 (test (neq ?m none))
 =>
 (assert (question-request (key retained_ceiling) (priority 600) (rule ask-retained_ceiling) (reason "Record a retained colour only if this surface is staying. Skip other surfaces."))))

(defrule ask-retained_floor
 (declare (salience 100))
 (phase (name elicit))
 (or (input (key retained_scope) (status known) (value floor|multiple)) (input (key retained_scope) (status ?state&~known)))
 (input (key retained_material) (scope room) (scope-id room) (status known) (value ?m))
 (input (key retained_floor) (scope surface) (scope-id floor) (status unknown) (supplied no))
 (test (neq ?m none))
 =>
 (assert (question-request (key retained_floor) (priority 600) (rule ask-retained_floor) (reason "Record a retained colour only if this surface is staying. Skip other surfaces."))))

(defrule ask-retained_accent
 (declare (salience 100))
 (phase (name elicit))
 (or (input (key retained_scope) (status known) (value accent|multiple)) (input (key retained_scope) (status ?state&~known)))
 (input (key retained_material) (scope room) (scope-id room) (status known) (value ?m))
 (input (key retained_accent) (scope surface) (scope-id accent) (status unknown) (supplied no))
 (test (neq ?m none))
 =>
 (assert (question-request (key retained_accent) (priority 600) (rule ask-retained_accent) (reason "Record a retained colour only if this surface is staying. Skip other surfaces."))))

(defrule choose-next-question
 (declare (salience 0))
 (phase (name elicit))
 (question-request (key ?k) (priority ?p))
 (not (question-request (priority ?other&:(> ?other ?p))))
 (not (question-request (key ?earlier&:(< (str-compare ?earlier ?k) 0)) (priority ?p)))
 =>
 (assert (next-question (key ?k))))


(defrule ask-retained_scope
 (declare (salience 100))
 (phase (name elicit))
 (input (key retained_material) (status known) (value ?m&~none))
 (input (key retained_scope) (status unknown) (supplied no))
 => (assert (question-request (key retained_scope) (priority 820) (rule ask-retained_scope)
 (reason "Identify what actually remains before requesting individual retained colours. Unselected surfaces need not be measured."))))

(defrule ask-opposing-goal-revision
 (declare (salience 100))
 (phase (name elicit))
 (input (key spatial_goal) (status known) (value higher_and_lower))
 (input (key spatial_priority) (status known) (value essential))
 => (assert (question-request (key spatial_goal) (critical yes) (priority 1200) (rule ask-opposing-goal-revision)
 (reason "Both opposite ceiling directions are essential. Revise this client-changeable objective before unrelated questions; safety cannot be waived."))))
