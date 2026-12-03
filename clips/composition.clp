; Authored explicit productions; see executable_rule_map.json.

; Versioned digital tendencies, never universal harmony or physical appearance.
(defrule colour-relationship-fit
 (declare (salience 40))
 (phase (name evaluate))
 (input (key colour_relationship) (status known) (value ?goal&monochromatic|analogous|complementary))
 (input (key composition_priority) (status ?ps) (value ?priority))
 (swatch (candidate ?id) (surface wall) (c ?wc) (h ?wh) (l ?wl))
 (swatch (candidate ?id) (surface accent) (c ?ac) (h ?ah) (l ?al))
 (parameter (key relationship-neutral-max) (value ?neutral))
 (parameter (key monochromatic-angle-max) (value ?mono))
 (parameter (key analogous-angle-max) (value ?analog))
 (parameter (key opposing-angle-min) (value ?opposing))
 (parameter (key relationship-boundary-band) (value ?band))
 =>
 (bind ?raw (abs (- ?wh ?ah)))
 (bind ?angle (if (> ?raw 180) then (- 360 ?raw) else ?raw))
 (bind ?cut (if (eq ?goal monochromatic) then ?mono else (if (eq ?goal analogous) then ?analog else ?opposing)))
 (bind ?status unknown)
 (if (and (eq ?ps known) (> ?wc ?neutral) (> ?ac ?neutral) (> (abs (- ?angle ?cut)) ?band)) then
  (bind ?fits (if (eq ?goal complementary) then (> ?angle ?cut) else (< ?angle ?cut)))
  (if (and (eq ?goal monochromatic) (= ?wl ?al) (= ?wc ?ac)) then (bind ?fits FALSE))
  (bind ?status (if ?fits then satisfied else unsatisfied)))
 (assert (criterion (candidate ?id) (key colour-relationship) (priority (if (eq ?ps known) then ?priority else valuable)) (status ?status) (rule colour-relationship-fit)
  (reason "Explicit wall/accent relationship compared using versioned Lab hue-angle heuristics. Low-chroma hue, boundary cases or missing priority stay unknown. Opposing Lab hues approximate a complementary option; this is not proof of harmony, occupant preference or physical appearance. Retained colours remain fixed."))))

(defrule tone-objective-fit
 (declare (salience 40))
 (phase (name evaluate))
 (input (key tone_goal) (status known) (value ?goal&bright|dark|pale|deep))
 (input (key composition_priority) (status ?ps) (value ?priority))
 (swatch (candidate ?id) (surface wall) (l ?l) (c ?c))
 (parameter (key tone-bright-min) (value ?bright))
 (parameter (key tone-dark-max) (value ?dark))
 (parameter (key tone-pale-min) (value ?pale))
 (parameter (key tone-deep-max) (value ?deep))
 (parameter (key tone-chroma-split) (value ?split))
 (parameter (key tone-boundary-band) (value ?band))
 =>
 (bind ?limit (if (eq ?goal bright) then ?bright else (if (eq ?goal dark) then ?dark else (if (eq ?goal pale) then ?pale else ?deep))))
 (bind ?status unknown)
 (if (and (eq ?ps known) (> (abs (- ?l ?limit)) ?band)
          (or (eq ?goal bright) (eq ?goal dark) (> (abs (- ?c ?split)) ?band))) then
  (bind ?fits (if (eq ?goal bright) then (> ?l ?bright) else
               (if (eq ?goal dark) then (< ?l ?dark) else
                (if (eq ?goal pale) then (and (> ?l ?pale) (< ?c ?split)) else (and (< ?l ?deep) (> ?c ?split))))))
  (bind ?status (if ?fits then satisfied else unsatisfied)))
 (assert (criterion (candidate ?id) (key wall-tone) (surface wall) (priority (if (eq ?ps known) then ?priority else valuable)) (status ?status) (rule tone-objective-fit)
  (reason "The requested wall tonal tendency uses declared prototype L*/chroma cutoffs, not measured LRV or brightness. Borderline values and missing preference priority remain unknown. The source supports comparing tendencies, not these engineering cutoffs."))))

(defrule calm-complementary-allocation
 (declare (salience 20))
 (phase (name infer))
 (input (key colour_relationship) (status known) (value complementary))
 (input (key mood) (status known) (value serene|mellow))
 =>
 (assert (advice (key calm-complementary-allocation) (rule calm-complementary-allocation)
  (text "Keep the requested complementary alternative, but compare softened or deeper nuances and controlled accent areas for the calm brief. Do not impose strong saturated contrast everywhere; sample review and essential visibility still govern. This advisory adds no second harmony vote."))))

(defrule task-focus
 (declare (salience 60))
 (phase (name infer))
 (input (key activity) (scope room) (scope-id room) (status known) (value concentration|computer_work))
 
 =>
 (assert (advice (key task-focus) (surface room) (rule task-focus) (kind guidance) (text "Use a restrained task field; keep optional variation in accents or other activity zones."))))
