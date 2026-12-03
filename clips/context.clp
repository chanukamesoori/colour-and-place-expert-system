; Authored explicit productions; see executable_rule_map.json.

(defrule exterior-colour-cast
 (declare (salience 40)) (phase (name infer))
 (input (key exterior_reflection) (status known) (value coloured_surface|vegetation))
 => (assert (advice (key exterior-colour-cast) (rule exterior-colour-cast)
  (text "Reported reflected light from vegetation or a coloured exterior may bias finish appearance. Compare actual adjacent samples in situ and across relevant scenes; do not numerically recolour a nominal HEX value or promise a specific cast."))))

(defrule courtyard-context
 (declare (salience 40))
 (phase (name infer))
 (input (key courtyard_visible) (scope room) (scope-id room) (status known) (value yes))
 
 =>
 (assert (advice (key courtyard-context) (surface room) (rule courtyard-context) (kind guidance) (text "Include visible courtyard finishes and vegetation in the interior sample comparison."))))

(defrule thermal-hot
 (declare (salience 40))
 (phase (name infer))
 (input (key thermal_concern) (scope room) (scope-id room) (status known) (value hot))
 
 =>
 (assert (advice (key thermal-hot) (surface room) (rule thermal-hot) (kind guidance) (text "Colour may affect perceived warmth but cannot cool the room; address ventilation and thermal conditions physically."))))

(defrule thermal-cold
 (declare (salience 40))
 (phase (name infer))
 (input (key thermal_concern) (scope room) (scope-id room) (status known) (value cold))
 
 =>
 (assert (advice (key thermal-cold) (surface room) (rule thermal-cold) (kind guidance) (text "Warm nuances are a perceptual option, never a substitute for correcting thermal conditions."))))
