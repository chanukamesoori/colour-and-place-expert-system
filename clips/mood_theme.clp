; Authored explicit productions; see executable_rule_map.json.

(defrule personal-exclusion
 (declare (salience 20))
 (phase (name infer))
 (input (key excluded_family) (scope room) (scope-id room) (status known) (value ?f))
 (test (neq ?f none))
 =>
 (assert (advice (key personal-exclusion) (surface room) (rule personal-exclusion) (kind guidance) (text "The explicit essential colour exclusion takes precedence over generic mood and regional associations."))))

(defrule serene-guidance
 (declare (salience 20))
 (phase (name infer))
 (input (key mood) (scope room) (scope-id room) (status known) (value serene))
 
 =>
 (assert (advice (key serene-guidance) (surface room) (rule serene-guidance) (kind guidance) (text "Compare quieter dominant colours and restrained accents with the actual occupants; no emotional outcome is guaranteed."))))

(defrule dramatic-guidance
 (declare (salience 20))
 (phase (name infer))
 (input (key mood) (scope room) (scope-id room) (status known) (value dramatic))
 
 =>
 (assert (advice (key dramatic-guidance) (surface room) (rule dramatic-guidance) (kind guidance) (text "Compare local lightness contrast at the focal point, subject to usable light and visual comfort."))))

(defrule energetic-guidance
 (declare (salience 20))
 (phase (name infer))
 (input (key mood) (scope room) (scope-id room) (status known) (value energetic))
 
 =>
 (assert (advice (key energetic-guidance) (surface room) (rule energetic-guidance) (kind guidance) (text "Try vivid colours in selected accents, controlling their visible area without a universal ratio."))))

(defrule material-led-theme
 (declare (salience 20))
 (phase (name infer))
 (input (key theme) (scope room) (scope-id room) (status known) (value tropical_natural))
 
 =>
 (assert (advice (key material-led-theme) (surface room) (rule material-led-theme) (kind guidance) (text "Compare actual timber, clay, stone and plaster samples. Regional profiles are illustrative precedents, not a universal Sri Lankan palette."))))

(defrule expressive-theme
 (declare (salience 20))
 (phase (name infer))
 (input (key theme) (scope room) (scope-id room) (status known) (value tropical_expressive))
 
 =>
 (assert (advice (key expressive-theme) (surface room) (rule expressive-theme) (kind guidance) (text "Consider restrained primary-colour accents where the client wants vivid identity."))))
