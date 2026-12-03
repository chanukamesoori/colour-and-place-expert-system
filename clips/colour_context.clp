; Authored explicit productions; see executable_rule_map.json.

(defrule fine-pattern
 (declare (salience 40))
 (phase (name infer))
 (input (key pattern_scale) (scope room) (scope-id room) (status known) (value fine))
 
 =>
 (assert (advice (key fine-pattern) (surface room) (rule fine-pattern) (kind guidance) (text "Review the full fabric or pattern at intended viewing distance; isolated motifs do not predict the combined appearance."))))

(defrule distance-review
 (declare (salience 40))
 (phase (name infer))
 (input (key pattern_scale) (scope room) (scope-id room) (status known) (value fine))
 (input (key viewing_distance_m) (scope room) (scope-id room) (status known) (value ?d))
 
 =>
 (assert (advice (key distance-review) (surface room) (rule distance-review) (kind guidance) (text "Repeat the pattern assessment at the recorded viewing distance; no exact optical blending prediction is made."))))

(defrule classify-neutral
 (declare (salience 180))
 (phase (name evaluate))
 (swatch (candidate ?id) (surface ?s) (c ?c) (h ?h))
 (test (<= ?c 8))
 => (assert (hue (candidate ?id) (surface ?s) (family neutral))))

(defrule classify-red
 (declare (salience 180))
 (phase (name evaluate))
 (swatch (candidate ?id) (surface ?s) (c ?c) (h ?h))
 (test (and (> ?c 8) (or (< ?h 50) (>= ?h 350))))
 (test (not (or (<= (abs (- ?h 50)) 3) (<= (abs (- ?h 85)) 3) (<= (abs (- ?h 115)) 3) (<= (abs (- ?h 195)) 3) (<= (abs (- ?h 315)) 3) (<= (abs (- ?h 350)) 3))))
 => (assert (hue (candidate ?id) (surface ?s) (family red))))

(defrule classify-orange
 (declare (salience 180))
 (phase (name evaluate))
 (swatch (candidate ?id) (surface ?s) (c ?c) (h ?h))
 (test (and (> ?c 8) (>= ?h 50) (< ?h 85)))
 (test (not (or (<= (abs (- ?h 50)) 3) (<= (abs (- ?h 85)) 3) (<= (abs (- ?h 115)) 3) (<= (abs (- ?h 195)) 3) (<= (abs (- ?h 315)) 3) (<= (abs (- ?h 350)) 3))))
 => (assert (hue (candidate ?id) (surface ?s) (family orange))))

(defrule classify-yellow
 (declare (salience 180))
 (phase (name evaluate))
 (swatch (candidate ?id) (surface ?s) (c ?c) (h ?h))
 (test (and (> ?c 8) (>= ?h 85) (< ?h 115)))
 (test (not (or (<= (abs (- ?h 50)) 3) (<= (abs (- ?h 85)) 3) (<= (abs (- ?h 115)) 3) (<= (abs (- ?h 195)) 3) (<= (abs (- ?h 315)) 3) (<= (abs (- ?h 350)) 3))))
 => (assert (hue (candidate ?id) (surface ?s) (family yellow))))

(defrule classify-green
 (declare (salience 180))
 (phase (name evaluate))
 (swatch (candidate ?id) (surface ?s) (c ?c) (h ?h))
 (test (and (> ?c 8) (>= ?h 115) (< ?h 195)))
 (test (not (or (<= (abs (- ?h 50)) 3) (<= (abs (- ?h 85)) 3) (<= (abs (- ?h 115)) 3) (<= (abs (- ?h 195)) 3) (<= (abs (- ?h 315)) 3) (<= (abs (- ?h 350)) 3))))
 => (assert (hue (candidate ?id) (surface ?s) (family green))))

(defrule classify-blue
 (declare (salience 180))
 (phase (name evaluate))
 (swatch (candidate ?id) (surface ?s) (c ?c) (h ?h))
 (test (and (> ?c 8) (>= ?h 195) (< ?h 315)))
 (test (not (or (<= (abs (- ?h 50)) 3) (<= (abs (- ?h 85)) 3) (<= (abs (- ?h 115)) 3) (<= (abs (- ?h 195)) 3) (<= (abs (- ?h 315)) 3) (<= (abs (- ?h 350)) 3))))
 => (assert (hue (candidate ?id) (surface ?s) (family blue))))

(defrule classify-purple
 (declare (salience 180))
 (phase (name evaluate))
 (swatch (candidate ?id) (surface ?s) (c ?c) (h ?h))
 (test (and (> ?c 8) (>= ?h 315) (< ?h 350)))
 (test (not (or (<= (abs (- ?h 50)) 3) (<= (abs (- ?h 85)) 3) (<= (abs (- ?h 115)) 3) (<= (abs (- ?h 195)) 3) (<= (abs (- ?h 315)) 3) (<= (abs (- ?h 350)) 3))))
 => (assert (hue (candidate ?id) (surface ?s) (family purple))))

(defrule classify-ambiguous
 (declare (salience 180))
 (phase (name evaluate))
 (swatch (candidate ?id) (surface ?s) (c ?c) (h ?h))
 (test (and (> ?c 8) (or (<= (abs (- ?h 50)) 3) (<= (abs (- ?h 85)) 3) (<= (abs (- ?h 115)) 3) (<= (abs (- ?h 195)) 3) (<= (abs (- ?h 315)) 3) (<= (abs (- ?h 350)) 3))))
 => (assert (hue (candidate ?id) (surface ?s) (family ambiguous))))

