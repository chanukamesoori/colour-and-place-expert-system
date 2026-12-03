; Authored explicit productions; see executable_rule_map.json.

(defrule furniture-daylight-path
 (declare (salience 60)) (phase (name infer))
 (input (key daylight_obstruction) (status known) (value furniture|both))
 => (assert (advice (key furniture-daylight-path) (rule furniture-daylight-path)
  (text "Consider rearranging the furniture reported to intercept useful daylight before changing the palette. Preserve safe routes and reassess the actual light distribution; lighter paint cannot remove the obstruction."))))

(defrule exterior-obstruction-review
 (declare (salience 60)) (phase (name infer))
 (input (key daylight_obstruction) (status known) (value exterior|both))
 => (assert (advice (key exterior-obstruction-review) (rule exterior-obstruction-review)
  (text "Review the actual building/tree obstruction at the affected window and occupied times. Orientation alone cannot establish sky access or justify removing vegetation; compare shading, view and daylight needs."))))

(defrule bright-exterior-reflection
 (declare (salience 60)) (phase (name infer))
 (input (key exterior_reflection) (status known) (value bright_wall))
 => (assert (advice (key bright-exterior-reflection) (rule bright-exterior-reflection)
  (text "The reported bright exterior wall may contribute reflected daylight and glare. Inspect the room's actual reflected field before selecting darker finishes or reducing useful daylight."))))

(defrule courtyard-light-path
 (declare (salience 60)) (phase (name infer))
 (input (key window_arrangement) (status known) (value courtyard))
 => (assert (advice (key courtyard-light-path) (rule courtyard-light-path)
  (text "For this courtyard/lightwell daylight path, inspect width, height, wall reflectance and obstructions together. No numeric daylight performance or universal courtyard ratio is inferred from the style name."))))

(defrule dim-light-review
 (declare (salience 60))
 (phase (name infer))
 (input (key daylight_level) (scope room) (scope-id room) (status known) (value low))
 
 =>
 (assert (advice (key dim-light-review) (surface room) (rule dim-light-review) (kind guidance) (text "Review lighting quantity and distribution; compare a light base with controlled dark accents. Retained surfaces remain unchanged."))))

(defrule dark-luxury
 (declare (salience 60))
 (phase (name infer))
 (input (key daylight_level) (scope room) (scope-id room) (status known) (value low))
 (input (key theme) (scope room) (scope-id room) (status known) (value luxury))
 
 =>
 (assert (advice (key dark-luxury) (surface room) (rule dark-luxury) (kind guidance) (text "Keep the luxury brief through selective dark accents and focal lighting; investigate usable light first."))))

(defrule east-west-inquiry
 (declare (salience 60))
 (phase (name infer))
 (input (key window_orientation) (scope room) (scope-id room) (status known) (value E|W))
 
 =>
 (assert (advice (key east-west-inquiry) (surface room) (rule east-west-inquiry) (kind guidance) (text "Check site exposure, occupied times and shading; east/west orientation alone does not establish direct sun."))))

(defrule local-sun
 (declare (salience 60))
 (phase (name infer))
 (input (key window_orientation) (scope room) (scope-id room) (status known) (value N|S))
 
 =>
 (assert (advice (key local-sun) (surface room) (rule local-sun) (kind guidance) (text "Use actual Sri Lankan site and sun-path evidence; do not apply European north/south seasonal assumptions."))))

(defrule sun-shading
 (declare (salience 60))
 (phase (name infer))
 (input (key direct_sun) (scope room) (scope-id room) (status known) (value yes))
 
 =>
 (assert (advice (key sun-shading) (surface room) (rule sun-shading) (kind guidance) (text "Investigate shading for occupied hours, preserving diffuse sky light and useful views."))))

(defrule deep-room
 (declare (salience 60))
 (input (key window_arrangement) (status known) (value single_sided))
 (phase (name infer))
 (input (key room_depth_m) (scope room) (scope-id room) (status known) (value ?d))
 (input (key window_head_height_m) (scope room) (scope-id room) (status known) (value ?h))
 (test (> ?d (* 2 ?h)))
 =>
 (assert (advice (key deep-room) (surface room) (rule deep-room) (kind guidance) (text "Depth exceeds twice the window head height: screen for deep-zone daylight deficit. This is a preliminary heuristic, not compliance."))))

(defrule uneven-daylight
 (declare (salience 60))
 (phase (name infer))
 (input (key daylight_distribution) (scope room) (scope-id room) (status known) (value uneven))
 
 =>
 (assert (advice (key uneven-daylight) (surface room) (rule uneven-daylight) (kind guidance) (text "Review opening arrangement, reflectance pathways and supplemental light for uneven daylight."))))

(defrule tinted-glazing
 (declare (salience 60))
 (phase (name infer))
 (input (key glazing) (scope room) (scope-id room) (status known) (value tinted|coated))
 
 =>
 (assert (advice (key tinted-glazing) (surface room) (rule tinted-glazing) (kind guidance) (text "Test colours through the actual glazing; transmitted light can change appearance."))))

(defrule validated-daylight-factor
 (declare (salience 60))
 (phase (name infer))
 (parameter (key illuminance-ratio) (value ?v))
 (input (key diffuse_sky) (scope lighting_scene) (scope-id day) (status known) (value yes))
 (input (key simultaneous) (scope lighting_scene) (scope-id day) (status known) (value yes))
 (input (key electric_off) (scope lighting_scene) (scope-id day) (status known) (value yes))
 (input (key horizontal) (scope lighting_scene) (scope-id day) (status known) (value yes))
 =>
 (assert (measure (key daylight-factor) (value ?v) (label "Diffuse daylight factor (%) under recorded matched conditions") (rule validated-daylight-factor))))

(defrule unvalidated-light-ratio
 (declare (salience 60))
 (phase (name infer))
 (parameter (key illuminance-ratio) (value ?v))
 (not (and (input (key diffuse_sky) (scope lighting_scene) (scope-id day) (status known) (value yes))
 (input (key simultaneous) (scope lighting_scene) (scope-id day) (status known) (value yes))
 (input (key electric_off) (scope lighting_scene) (scope-id day) (status known) (value yes))
 (input (key horizontal) (scope lighting_scene) (scope-id day) (status known) (value yes))))
 =>
 (assert (measure (key illuminance-ratio) (value ?v) (label "Illuminance ratio only; diffuse daylight-factor conditions unverified") (rule unvalidated-light-ratio))))
