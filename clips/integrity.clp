; C01/C17 invariants. No aesthetic score supplies missing mandatory evidence.
(defrule essential-spatial-requirement
 (phase (name infer))
 (input (key spatial_goal) (status known) (value ?goal&~none))
 (input (key spatial_priority) (status known) (value essential))
 =>
 (bind ?key (if (eq ?goal grounded) then grounded-balance else (if (or (eq ?goal higher) (eq ?goal lower) (eq ?goal higher_and_lower)) then ceiling-direction else spatial-direction)))
 (bind ?surface (if (eq ?key ceiling-direction) then ceiling else room))
 (assert (design-requirement (key essential-spatial) (criterion-key ?key) (surface ?surface) (goal ?goal) (priority hard_client) (rule essential-spatial-requirement)
 (reason "Every explicitly essential spatial objective must have a scoped outcome; an unsupported objective remains unresolved."))))

(defrule mandatory-requirement-gap
 (phase (name complete))
 (design-requirement (criterion-key ?key) (surface ?surface) (scene ?scene) (priority ?p&hard_client|hard_safety) (reason ?reason))
 (candidate (id ?id))
 (not (criterion (candidate ?id) (key ?key) (surface ?surface) (scene ?scene)))
 =>
 (assert (criterion (candidate ?id) (key ?key) (surface ?surface) (scene ?scene) (priority ?p) (status unknown) (rule mandatory-requirement-gap) (reason ?reason))))

(defrule normalize-criterion-priority
 (declare (salience 200))
 (phase (name complete))
 ?c <- (criterion (priority essential))
 => (modify ?c (priority hard_client)))

(defrule merge-duplicate-criterion
 (declare (salience 100))
 (phase (name complete))
 ?a <- (criterion (candidate ?id) (key ?key) (surface ?surface) (scene ?scene) (priority ?pa) (status ?sa) (tier ?ta) (rule ?ra) (reason ?whyA))
 ?b <- (criterion (candidate ?id) (key ?key) (surface ?surface) (scene ?scene) (priority ?pb) (status ?sb) (tier ?tb) (rule ?rb) (reason ?whyB))
 (test (< (fact-index ?a) (fact-index ?b)))
 =>
 (assert (criterion-origin (candidate ?id) (key ?key) (surface ?surface) (scene ?scene) (rule ?ra) (status ?sa) (reason ?whyA)))
 (assert (criterion-origin (candidate ?id) (key ?key) (surface ?surface) (scene ?scene) (rule ?rb) (status ?sb) (reason ?whyB)))
 (bind ?p (if (> (priority-order ?pa) (priority-order ?pb)) then ?pa else ?pb))
 (bind ?s ?sa)
 (if (neq ?sa ?sb) then
  (bind ?s (if (and (or (eq ?p hard_client) (eq ?p hard_safety)) (or (eq ?sa unsatisfied) (eq ?sb unsatisfied))) then unsatisfied else unknown)))
 (modify ?a (priority ?p) (status ?s)
  (tier (if (or (eq ?ta functional) (eq ?tb functional)) then functional else preference))
  (reason (if (neq ?sa ?sb) then "Conflicting evidence for the same scoped criterion; individual source outcomes are retained in criterion-origin facts." else ?whyA)))
 (retract ?b))

(defrule unresolved-criterion
 (phase (name explain))
 (criterion (candidate ?id) (key ?key) (surface ?surface) (scene ?scene) (priority ?p) (status unknown) (rule ?r) (reason ?why))
 =>
 (assert (unresolved-requirement (candidate ?id) (key ?key) (surface ?surface) (scene ?scene)
  (kind (if (eq ?p hard_safety) then physical-verification else (if (eq ?p hard_client) then essential-client else preference-information))) (rule ?r) (reason ?why))))

(defrule zero-fit-disclosure
 (phase (name explain))
 (chosen (candidate ?id))
 (tally (candidate ?id) (functional 0) (valuable 0) (optional 0))
 => (assert (ranking-note (candidate ?id) (kind zero-fit) (rule zero-fit-disclosure)
 (reason "No evaluated design preference is satisfied. This is an exploratory alternative, not evidence of good brief alignment; refine the objectives."))))

(defrule tied-choice-disclosure
 (phase (name explain))
 (chosen (candidate ?id))
 (tally (candidate ?id) (status ?s) (functional ?f) (valuable ?v) (optional ?o))
 (exists (tally (candidate ?other&~?id) (status ?s) (functional ?f) (valuable ?v) (optional ?o)))
 => (assert (ranking-note (candidate ?id) (kind tie) (rule tied-choice-disclosure)
 (reason "Other arrangements have the same eligibility and preference totals. Stable identity selects a reproducible representative; this is not an objectively superior design."))))
