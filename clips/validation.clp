; Authored explicit productions; see executable_rule_map.json.

(defrule screen-limit
 (declare (salience 0))
 (phase (name infer))
 (input (key room_type) (scope room) (scope-id room) (status known) (value ?r))
 
 =>
 (assert (advice (key screen-limit) (surface room) (rule screen-limit) (kind guidance) (text "All previews use approximate digital sRGB. They cannot establish physical reflectance, paint formulation or spectral appearance."))))

(defrule sample-context
 (declare (salience 0))
 (phase (name infer))
 (input (key room_type) (scope room) (scope-id room) (status known) (value ?r))
 
 =>
 (assert (advice (key sample-context) (surface room) (rule sample-context) (kind guidance) (text "Verify representative samples beside retained finishes, under intended day/evening light, before physical specification."))))

(defrule large-samples
 (declare (salience 0))
 (phase (name infer))
 (input (key room_type) (scope room) (scope-id room) (status known) (value ?r))
 
 =>
 (assert (advice (key large-samples) (surface room) (rule large-samples) (kind guidance) (text "Review larger representative samples at the intended location; small swatch appearance may not carry to a wall."))))

(defrule surface-proportions
 (declare (salience 0))
 (phase (name infer))
 (input (key room_type) (scope room) (scope-id room) (status known) (value ?r))
 
 =>
 (assert (advice (key surface-proportions) (surface room) (rule surface-proportions) (kind guidance) (text "Review the visible areas of wall, ceiling, floor and accents; book swatch order and equal areas do not define surface roles."))))

(defrule difference-not-harmony
 (declare (salience 0))
 (phase (name infer))
 (input (key room_type) (scope room) (scope-id room) (status known) (value ?r))
 
 =>
 (assert (advice (key difference-not-harmony) (surface room) (rule difference-not-harmony) (kind guidance) (text "Digital CIEDE2000 is a similarity measure under one reference, not aesthetic harmony or accessibility."))))

(defrule explicit-uncertainty
 (declare (salience 0))
 (phase (name infer))
 (input (key room_type) (scope room) (scope-id room) (status known) (value ?r))
 
 =>
 (assert (advice (key explicit-uncertainty) (surface room) (rule explicit-uncertainty) (kind guidance) (text "Unknown and skipped values are unresolved. Evidence coverage is not a probability or professional assurance."))))
