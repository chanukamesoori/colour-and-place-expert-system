; Authored explicit productions; see executable_rule_map.json.

(defrule fixed-task-lighting
 (declare (salience 60)) (phase (name infer))
 (input (key activity) (status known) (value reading|computer_work|concentration))
 (input (key task_location) (status known) (value fixed))
 => (assert (advice (key fixed-task-lighting) (rule fixed-task-lighting)
  (text "Compare task-ambient lighting at the recorded fixed work position. Verify local illuminance, glare and surrounding brightness for the actual task; CCT alone does not establish visibility."))))

(defrule flexible-task-lighting
 (declare (salience 60)) (phase (name infer))
 (input (key activity) (status known) (value reading|computer_work|concentration))
 (input (key task_location) (status known) (value changing))
 => (assert (advice (key flexible-task-lighting) (rule flexible-task-lighting)
  (text "Because the task moves, compare flexible or general-ambient light distribution across actual work positions. Do not assume a single fixed task light serves every location; verify glare and usable visibility."))))

(defrule spatial-perimeter-lighting
 (declare (salience 60)) (phase (name infer))
 (input (key spatial_goal) (status known) (value wider))
 => (assert (advice (key spatial-perimeter-lighting) (rule spatial-perimeter-lighting)
  (text "For the requested more open appearance, compare perimeter and vertical-surface illumination alongside the wall colours. Verify glare and samples; no actual change in room size is claimed."))))

(defrule diffuse-wall-imperfections
 (declare (salience 60)) (phase (name infer))
 (input (key substrate_condition) (status known) (value uneven))
 => (assert (advice (key diffuse-wall-imperfections) (surface wall) (rule diffuse-wall-imperfections)
  (text "To reduce the visibility of reported wall imperfections, compare a diffuse frontal wash rather than grazing light. This does not replace substrate preparation or prove that a low-sheen coating is washable."))))

(defrule direct-glare
 (declare (salience 60))
 (phase (name infer))
 (input (key glare) (scope room) (scope-id room) (status known) (value direct|both))
 
 =>
 (assert (advice (key direct-glare) (surface room) (rule direct-glare) (kind guidance) (text "Investigate adjustable shading and direct source shielding while preserving useful daylight."))))

(defrule reflected-glare
 (declare (salience 60))
 (phase (name infer))
 (input (key glare) (scope room) (scope-id room) (status known) (value reflected|both))
 
 =>
 (assert (advice (key reflected-glare) (surface room) (rule reflected-glare) (kind guidance) (text "Compare lower-sheen finishes and revise light/view geometry. Matte appearance does not prove wet-slip safety."))))

(defrule dark-gloss
 (declare (salience 60))
 (phase (name infer))
 (input (key gloss) (scope surface) (scope-id floor) (status known) (value glossy))
 (input (key glare) (scope room) (scope-id room) (status known) (value reflected))
 
 =>
 (assert (advice (key dark-gloss) (surface room) (rule dark-gloss) (kind guidance) (text "Low diffuse reflectance does not eliminate specular glare; assess the reflected field."))))

(defrule rendering-independent
 (declare (salience 60))
 (phase (name infer))
 (input (key cct_k) (scope lighting_scene) (scope-id evening) (status known) (value ?c))
 
 =>
 (assert (advice (key rendering-independent) (surface room) (rule rendering-independent) (kind guidance) (text "CCT, CRI, illuminance and spectral distribution are independent. No rendering or brightness guarantee follows from CCT."))))

(defrule metamerism-review
 (declare (salience 60))
 (phase (name infer))
 (input (key sample_difference) (scope room) (scope-id room) (status known) (value yes))
 
 =>
 (assert (advice (key metamerism-review) (surface room) (rule metamerism-review) (kind guidance) (text "Possible illuminant metamerism: compare both actual materials under day and evening sources. No numeric relighting is inferred."))))

(defrule two-scenes
 (declare (salience 60))
 (phase (name infer))
 (input (key occupancy_period) (scope room) (scope-id room) (status known) (value day_and_evening))
 
 =>
 (assert (advice (key two-scenes) (surface room) (rule two-scenes) (kind guidance) (text "Review the palette and actual finishes separately under daylight and evening lighting."))))

(defrule computer-lrv
 (declare (salience 60))
 (phase (name infer))
 (input (key activity) (scope room) (scope-id room) (status known) (value computer_work))
 
 =>
 (assert (advice (key computer-lrv) (surface room) (rule computer-lrv) (kind guidance) (text "B01 computer-workspace historical guidance: ceiling 70\u201385%, walls 50\u201365%, floor 20\u201340%, work surfaces 20\u201350%. B06 broader task guidance (printed pp. 236–237): ceiling 70–90%, walls 50–70%, floor 20–50%, furniture 25–45%, work surfaces 25–50%; keep these separate, never average/intersect. Review actual LRV; do not reject from these ranges or infer LRV from HEX."))))
