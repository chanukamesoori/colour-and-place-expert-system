; Authored explicit productions; see executable_rule_map.json.

(defrule visual-detail-review
 (declare (salience 100)) (phase (name infer))
 (input (key visual_difficulty) (status known) (value fine_detail))
 => (assert (advice (key visual-detail-review) (rule visual-detail-review)
  (text "Review the reported fine-detail difficulty using actual task size, illumination, contrast and glare together. Obtain qualified assessment where needed; neither age nor a digital palette establishes functional ability."))))

(defrule adaptation-transition-review
 (declare (salience 100)) (phase (name infer))
 (input (key visual_difficulty) (status known) (value adapting))
 => (assert (advice (key adaptation-transition-review) (rule adaptation-transition-review)
  (text "Review abrupt brightness transitions and more even distribution for the reported adaptation difficulty. Allow adaptation before judging samples and check actual safe visibility; no arbitrary luminance-ratio compliance threshold is imposed."))))

(defrule controls-visibility-review
 (declare (salience 100)) (phase (name infer))
 (input (key visual_difficulty) (status known) (value locating_controls))
 => (assert (advice (key controls-visibility-review) (surface boundary) (rule controls-visibility-review)
  (text "Compare contrasting switch/control plates with their actual wall backgrounds and verify location and visibility on site. An aesthetic wish for blending, or an earlier 'no critical boundary' answer, does not resolve the reported difficulty."))))

(defrule boundary-first
 (declare (salience 100))
 (phase (name infer))
 (input (key critical_boundary) (scope room) (scope-id room) (status known) (value yes))
 
 =>
 (assert (advice (key boundary-first) (surface room) (rule boundary-first) (kind guidance) (text "Preserve functional visibility with lightness and non-colour cues; verify in actual lighting before decorative blending."))))

(defrule scope-referral
 (declare (salience 100))
 (phase (name infer))
 (input (key room_type) (scope room) (scope-id room) (status known) (value healthcare|public|other))
 
 =>
 (assert (advice (key scope-referral) (surface room) (rule scope-referral) (kind limitation) (text "Outside initial room scope: concept advice only. Obtain qualified review for clinical, public-egress or other complex requirements."))))
