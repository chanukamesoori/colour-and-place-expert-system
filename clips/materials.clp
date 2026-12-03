; Authored explicit productions; see executable_rule_map.json.

(defrule washable-wall-glare-tradeoff
 (declare (salience 60)) (phase (name infer))
 (input (key wall_sheen) (status known) (value glossy|semi_gloss))
 (input (key cleaning_frequency) (status known) (value frequent))
 (input (key glare) (status known) (value reflected|both))
 => (assert (advice (key washable-wall-glare-tradeoff) (surface wall) (rule washable-wall-glare-tradeoff)
  (text "The proposed high-sheen wall and reported reflected glare need a joint review. Compare lower-sheen wall products only when their documented washability suits frequent cleaning, and revise light/view geometry. Matte alone cannot satisfy cleaning performance; floor sheen is a separate fact."))))

(defrule retained-timber
 (declare (salience 40))
 (phase (name infer))
 (input (key retained_material) (scope room) (scope-id room) (status known) (value timber))
 
 =>
 (assert (advice (key retained-timber) (surface room) (rule retained-timber) (kind guidance) (text "Preserve the supplied timber colour; inspect actual grain, stain and natural variation alongside new finishes."))))

(defrule substrate-repair
 (declare (salience 100))
 (phase (name infer))
 (input (key substrate_condition) (scope surface) (scope-id wall) (status known) (value degraded))
 
 =>
 (assert (advice (key substrate-repair) (surface wall) (rule substrate-repair) (kind limitation) (text "Repair and verify degraded substrate before final coating specification; keep colour concepts provisional."))))

(defrule uneven-substrate
 (declare (salience 40))
 (phase (name infer))
 (input (key substrate_condition) (scope surface) (scope-id wall) (status known) (value uneven))
 
 =>
 (assert (advice (key uneven-substrate) (surface wall) (rule uneven-substrate) (kind guidance) (text "Compare lower-sheen wall samples and assess defects; verify preparation and cleaning performance."))))

(defrule frequent-cleaning
 (declare (salience 40))
 (phase (name infer))
 (input (key cleaning_frequency) (scope surface) (scope-id wall) (status known) (value frequent))
 
 =>
 (assert (advice (key frequent-cleaning) (surface wall) (rule frequent-cleaning) (kind guidance) (text "Require documented washability, stain and abrasion resistance; low sheen alone is not sufficient."))))

(defrule low-contact-finish
 (declare (salience 40))
 (phase (name infer))
 (input (key cleaning_frequency) (scope surface) (scope-id wall) (status known) (value low))
 
 =>
 (assert (advice (key low-contact-finish) (surface wall) (rule low-contact-finish) (kind guidance) (text "Flat or matte is a wall candidate for low contact; confirm actual product suitability and washability."))))

(defrule moderate-cleaning
 (declare (salience 40))
 (phase (name infer))
 (input (key cleaning_frequency) (scope surface) (scope-id wall) (status known) (value moderate))
 
 =>
 (assert (advice (key moderate-cleaning) (surface wall) (rule moderate-cleaning) (kind guidance) (text "Eggshell is a possible residential wall finish; verify cleaning, touch-up and product performance."))))

(defrule wet-assembly
 (declare (salience 100))
 (phase (name infer))
 (input (key moisture_exposure) (scope surface) (scope-id floor) (status known) (value wet|splash))
 
 =>
 (assert (advice (key wet-assembly) (surface floor) (rule wet-assembly) (kind guidance) (text "Verify product, substrate and complete installation assembly independently of colour or sheen."))))

(defrule bath-finish
 (declare (salience 100))
 (phase (name infer))
 (input (key room_type) (scope room) (scope-id room) (status known) (value bathroom))
 
 =>
 (assert (advice (key bath-finish) (surface room) (rule bath-finish) (kind guidance) (text "Consider hard nonabsorbent wet-area finishes compatible with the assembly; verify product data and applicable local requirements."))))

(defrule wet-leather
 (declare (salience 100))
 (phase (name infer))
 (input (key floor_material) (scope surface) (scope-id floor) (status known) (value leather))
 (input (key moisture_exposure) (scope surface) (scope-id floor) (status known) (value wet))
 
 =>
 (assert (advice (key wet-leather) (surface room) (rule wet-leather) (kind limitation) (text "Avoid wet-area leather flooring; review moisture sensitivity."))))

(defrule humid-timber
 (declare (salience 40))
 (phase (name infer))
 (input (key floor_material) (scope surface) (scope-id floor) (status known) (value timber))
 (input (key moisture_exposure) (scope surface) (scope-id floor) (status known) (value humid))
 
 =>
 (assert (advice (key humid-timber) (surface room) (rule humid-timber) (kind guidance) (text "Verify assembly moisture suitability and acclimation requirements for timber flooring."))))

(defrule stone-maintenance
 (declare (salience 40))
 (phase (name infer))
 (input (key floor_material) (scope surface) (scope-id floor) (status known) (value stone))
 
 =>
 (assert (advice (key stone-maintenance) (surface room) (rule stone-maintenance) (kind guidance) (text "Check porosity, sealing and reapplication needs against maintenance expectations."))))

(defrule tile-wear
 (declare (salience 40))
 (phase (name infer))
 (input (key floor_material) (scope surface) (scope-id floor) (status known) (value tile))
 (input (key traffic_level) (scope room) (scope-id room) (status known) (value high))
 
 =>
 (assert (advice (key tile-wear) (surface room) (rule tile-wear) (kind guidance) (text "Verify current product abrasion and wear suitability for high-traffic flooring."))))

(defrule coating-yellowing
 (declare (salience 40))
 (phase (name infer))
 (input (key coating_colour_stability) (scope surface) (scope-id wall) (status known) (value ambering_or_yellowing_risk))
 
 =>
 (assert (advice (key coating-yellowing) (surface wall) (rule coating-yellowing) (kind guidance) (text "Compare actual coated samples and documented colour stability before accepting a pale finish."))))

(defrule sun-textile
 (declare (salience 40))
 (phase (name infer))
 (input (key direct_sun) (scope room) (scope-id room) (status known) (value yes))
 (input (key lightfastness_status) (scope room) (scope-id room) (status known) (value unsuitable))
 
 =>
 (assert (advice (key sun-textile) (surface room) (rule sun-textile) (kind limitation) (text "The reported textile is unsuitable for its light exposure; compare documented lightfast alternatives."))))

(defrule budget-review
 (declare (salience 40))
 (phase (name infer))
 (input (key budget) (scope room) (scope-id room) (status known) (value constrained))
 
 =>
 (assert (advice (key budget-review) (surface room) (rule budget-review) (kind guidance) (text "Compare documented installation, maintenance and replacement costs of feasible options; budget cannot override essential performance."))))

(defrule reuse-first
 (declare (salience 40))
 (phase (name infer))
 (input (key reuse_feasibility) (scope room) (scope-id room) (status known) (value feasible))
 
 =>
 (assert (advice (key reuse-first) (surface room) (rule reuse-first) (kind guidance) (text "Consider safe reduction and reuse before replacement; coordinate new colours with retained finishes."))))

(defrule acoustic-independent
 (declare (salience 60))
 (phase (name infer))
 (input (key acoustic_requirement) (scope room) (scope-id room) (status known) (value essential))
 
 =>
 (assert (advice (key acoustic-independent) (surface ceiling) (rule acoustic-independent) (kind guidance) (text "Select acoustically suitable ceiling alternatives; assess their light reflectance separately."))))
