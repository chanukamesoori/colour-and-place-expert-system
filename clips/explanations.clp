; Authored explicit productions; see executable_rule_map.json.

(defrule assurance-limited
 (declare (salience 0))
 (phase (name explain))
 (tally (candidate ?id) (mandatory-unknown ?u&:(> ?u 0)) (known ?k&:(> ?k 0)))
 (not (assurance (candidate ?id)))
 =>
 (assert (assurance (candidate ?id) (level limited) (reason "Mandatory evidence remains unknown; this is a concept, not a verified physical specification."))))

(defrule assurance-conditional
 (declare (salience 0))
 (phase (name explain))
 (tally (candidate ?id) (mandatory-unknown 0) (known ?k&:(> ?k 0)))
 (not (assurance (candidate ?id)))
 =>
 (assert (assurance (candidate ?id) (level conditional) (reason "Recorded checks are evaluated; independent professional validation is not recorded. Rejection is a separate suitability decision."))))

(defrule assurance-insufficient
 (phase (name explain)) (tally (candidate ?id) (known 0))
 (not (assurance (candidate ?id)))
 => (assert (assurance (candidate ?id) (level insufficient) (reason "No applicable criterion has evaluable evidence; provide the brief and required checks."))))

(defrule invalidate-assurance
 (declare (salience 100))
 (phase (name explain))
 (tally (candidate ?id) (known ?k) (mandatory-unknown ?u))
 ?a <- (assurance (candidate ?id) (level ?level))
 (test (neq ?level (if (= ?k 0) then insufficient else (if (> ?u 0) then limited else conditional))))
 => (retract ?a))
