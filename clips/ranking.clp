; Authored explicit productions; see executable_rule_map.json.

(defrule create-tally
 (declare (salience 200))
 (phase (name tally))
 (candidate (id ?id) (parent ?p) (seq ?seq))
 =>
 (assert (tally (candidate ?id) (parent ?p) (seq ?seq))))

(defrule count-criterion
 (declare (salience 40))
 (phase (name tally))
 ?c <- (criterion (candidate ?id) (priority ?p) (status ?s) (tier ?tier) (counted no))
 ?t <- (tally (candidate ?id) (status ?old) (functional ?functional) (valuable ?v) (optional ?o) (known ?k) (total ?n) (mandatory-unknown ?u))
 =>
 (bind ?hard (or (eq ?p hard_safety) (eq ?p hard_client)))
 (bind ?status ?old)
 (if (and ?hard (eq ?s unknown) (neq ?old rejected)) then (bind ?status provisional))
 (if (and ?hard (eq ?s unsatisfied)) then (bind ?status rejected))
 (modify ?t (status ?status)
  (functional (+ ?functional (if (and (eq ?tier functional) (eq ?s satisfied)) then 1 else 0)))
  (valuable (+ ?v (if (and (neq ?tier functional) (eq ?p valuable) (eq ?s satisfied)) then 1 else 0)))
  (optional (+ ?o (if (and (eq ?p optional) (eq ?s satisfied)) then 1 else 0)))
  (known (+ ?k (if (or (eq ?s satisfied) (eq ?s unsatisfied)) then 1 else 0)))
  (total (+ ?n (if (eq ?s not_applicable) then 0 else 1)))
  (mandatory-unknown (+ ?u (if (and ?hard (eq ?s unknown)) then 1 else 0))))
 (modify ?c (counted yes)))

(defrule consider-candidate
 (declare (salience 20))
 (phase (name rank))
 ?cursor <- (cursor (seq ?seq) (rank ?rank&:(<= ?rank 3)))
 (tally (candidate ?id) (parent ?parent) (seq ?seq) (status ?status) (functional ?functional) (valuable ?v) (optional ?o))
 (not (chosen (parent ?parent)))
 (candidate (id ?id) (signature ?signature))
 (not (chosen (signature ?signature)))
 ?best <- (champion (status ?bs) (functional ?bf) (valuable ?bv) (optional ?bo))
 =>
 (bind ?s (if (eq ?status eligible) then 2 else (if (eq ?status provisional) then 1 else 0)))
 (bind ?b (if (eq ?bs eligible) then 2 else (if (eq ?bs provisional) then 1 else 0)))
 (if (and (> ?s 0) (or (> ?s ?b) (and (= ?s ?b) (or (> ?functional ?bf) (and (= ?functional ?bf) (or (> ?v ?bv) (and (= ?v ?bv) (> ?o ?bo))))))))
 then (modify ?best (candidate ?id) (parent ?parent) (status ?status) (functional ?functional) (valuable ?v) (optional ?o)))
 (modify ?cursor (seq (+ ?seq 1))))

(defrule skip-selected-parent
 (declare (salience 20))
 (phase (name rank))
 ?cursor <- (cursor (seq ?seq) (rank ?rank&:(<= ?rank 3)))
 (tally (candidate ?id) (parent ?p) (seq ?seq))
 (candidate (id ?id) (signature ?signature))
 (or (chosen (parent ?p)) (chosen (signature ?signature)))
 =>
 (modify ?cursor (seq (+ ?seq 1))))

(defrule select-champion
 (declare (salience 0))
 (phase (name rank))
 (input (key room_type) (scope room) (scope-id room) (status known) (value ?room))
 ?cursor <- (cursor (seq ?seq) (rank ?rank&:(<= ?rank 3)))
 (not (tally (seq ?seq)))
 ?best <- (champion (candidate ?id&~none) (parent ?p))
 (candidate (id ?id) (signature ?signature))
 (or (input (key theme) (status known)) (input (key mood) (status known)) (input (key spatial_goal) (status known)) (input (key daylight_level) (status known))
     (input (key tone_goal) (status known) (value bright|dark|pale|deep))
     (input (key colour_relationship) (status known) (value monochromatic|analogous|complementary)))
 =>
 (assert (chosen (candidate ?id) (parent ?p) (signature ?signature) (rank ?rank)))
 (modify ?best (candidate none) (parent none) (status rejected) (functional -1) (valuable -1) (optional -1))
 (modify ?cursor (seq 0) (rank (+ ?rank 1))))
