; Authored explicit productions; see executable_rule_map.json.

(defrule grounded-balance-fit
 (declare (salience 40))
 (phase (name evaluate))
 (input (key spatial_goal) (status known) (value grounded))
 (input (key spatial_priority) (status ?ps) (value ?priority))
 (swatch (candidate ?id) (surface ceiling) (l ?ceiling))
 (swatch (candidate ?id) (surface wall) (l ?wall))
 (swatch (candidate ?id) (surface floor) (l ?floor))
 =>
 (assert (criterion (candidate ?id) (key grounded-balance)
  (priority (if (eq ?ps known) then (if (eq ?priority essential) then hard_client else ?priority) else valuable))
  (status (if (neq ?ps known) then unknown else (if (and (> ?ceiling ?wall) (< ?floor ?wall)) then satisfied else unsatisfied)))
  (rule grounded-balance-fit)
  (reason "For the explicit grounded goal, compare a ceiling digitally lighter than the wall and a floor darker than the wall. This relative perception heuristic cannot change physical dimensions or actual reflectance. Missing priority stays unknown; retained surface conflicts require revising the brief, not recolouring."))))

(defrule ceiling-higher
 (declare (salience 40))
 (phase (name infer))
 (input (key spatial_goal) (scope room) (scope-id room) (status known) (value higher))
 
 =>
 (assert (advice (key ceiling-higher) (surface ceiling) (rule ceiling-higher) (kind guidance) (text "Prefer a ceiling lighter than adjacent walls; this is a perception heuristic, not a height change."))))

(defrule ceiling-lower
 (declare (salience 40))
 (phase (name infer))
 (input (key spatial_goal) (scope room) (scope-id room) (status known) (value lower))
 
 =>
 (assert (advice (key ceiling-lower) (surface ceiling) (rule ceiling-lower) (kind guidance) (text "Consider a darker ceiling relative to the walls; compare an actual sample."))))

(defrule opposite-goals
 (declare (salience 100))
 (phase (name infer))
 (input (key spatial_goal) (scope room) (scope-id room) (status known) (value higher_and_lower))
 
 =>
 (assert (advice (key opposite-goals) (surface room) (rule opposite-goals) (kind conflict) (text "Higher and lower conflict on the same ceiling. Revise the goal or priority; no contradictory targets are assigned."))))

(defrule wider-room
 (declare (salience 40))
 (phase (name infer))
 (input (key spatial_goal) (scope room) (scope-id room) (status known) (value wider))
 
 =>
 (assert (advice (key wider-room) (surface room) (rule wider-room) (kind guidance) (text "Compare pale cool side walls in context; the physical room width is unchanged."))))

(defrule narrower-room
 (declare (salience 40))
 (phase (name infer))
 (input (key spatial_goal) (scope room) (scope-id room) (status known) (value narrower))
 
 =>
 (assert (advice (key narrower-room) (surface room) (rule narrower-room) (kind guidance) (text "Compare warmer advancing side walls; verify the effect with surrounding surfaces."))))

(defrule deeper-room
 (declare (salience 40))
 (phase (name infer))
 (input (key spatial_goal) (scope room) (scope-id room) (status known) (value deeper))
 
 =>
 (assert (advice (key deeper-room) (surface room) (rule deeper-room) (kind guidance) (text "Consider a light cool end wall as a receding alternative."))))

(defrule shorter-room
 (declare (salience 40))
 (phase (name infer))
 (input (key spatial_goal) (scope room) (scope-id room) (status known) (value shorter))
 
 =>
 (assert (advice (key shorter-room) (surface room) (rule shorter-room) (kind guidance) (text "Consider a warm advancing end wall as an alternative."))))

(defrule grounded-room
 (declare (salience 40))
 (phase (name infer))
 (input (key spatial_goal) (scope room) (scope-id room) (status known) (value grounded))
 
 =>
 (assert (advice (key grounded-room) (surface room) (rule grounded-room) (kind guidance) (text "Compare a lighter ceiling and darker floor around the wall tone."))))
