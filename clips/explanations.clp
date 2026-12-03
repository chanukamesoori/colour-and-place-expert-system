; Authored explicit productions; see executable_rule_map.json.

(defrule assurance-limited
 (declare (salience 0))
 (phase (name explain))
 (tally (candidate ?id) (mandatory-unknown ?u&:(> ?u 0)) (known ?k&:(> ?k 0)))
 =>
 (assert (assurance (candidate ?id) (level limited) (reason "Mandatory evidence remains unknown; this is a concept, not a verified physical specification."))))

(defrule assurance-conditional
 (declare (salience 0))
 (phase (name explain))
 (tally (candidate ?id) (mandatory-unknown 0))
 =>
 (assert (assurance (candidate ?id) (level conditional) (reason "Recorded checks are evaluated; independent professional validation is not recorded. Rejection is a separate suitability decision."))))

(defrule assurance-insufficient
 (phase (name explain)) (tally (candidate ?id) (known 0))
 => (assert (assurance (candidate ?id) (level insufficient) (reason "No applicable criterion has evaluable evidence; provide the brief and required checks."))))
