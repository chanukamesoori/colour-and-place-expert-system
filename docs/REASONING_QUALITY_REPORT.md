# Reasoning quality report

**Audit date:** 3 December 2026. **Scope:** existing offline prototype; application code, CLIPS rules, knowledge evidence and tests were not changed. New experiments and raw outputs are in [artifacts/deep-audit](../artifacts/deep-audit/).

**Evidence labels:** **Verified** means inspected implementation plus a reproducible check where stated; **Measured** means an observed execution on this machine; **Hypothesis** is a plausible explanation requiring further testing; **Recommendation** is proposed work, not an implemented feature; **Unverified** identifies a limit of this audit. Passing a test or matching a digital heuristic does not establish professional interior-design suitability.

## Overall judgment

**Verified:** this is a genuine forward-chaining CLIPS expert-system prototype. Python does not choose the winning palette using a hidden score. CLIPS creates questions, derives advice, assigns criterion statuses, rejects/provisionally gates candidates, compares tallies, chooses alternatives and emits explanations. Its strongest properties are explicit unknown states, source/policy links and separation of known mandatory failures from aesthetic satisfaction. Its principal weaknesses are incomplete objective representation, narrow candidate proposals, coarse ranking and loss of review evidence during revision.

The 250 passing regression tests and all 182 application productions firing establish useful execution coverage. They do not establish that a room-specific shortlist is useful, that every declared essential objective has a criterion, or that retained furniture and surfaces are compatible. Native counterexamples below demonstrate the distinction.

## Actual match–select–fire architecture

1. `app/facts.py::Answer.validated` validates types, enumerations, finite numbers and evidence states. `app/engine.py::run` asserts known, unknown and skipped scoped inputs; absence is represented explicitly, not converted to false. It asserts digital swatches, parameters, review records and derived arithmetic such as matched illuminance ratio inputs.
2. `app/engine.py::environment` creates a fresh native environment and loads explicit authored `.clp` files except isolated `seed.clp`. The configured agenda strategy is DEPTH. Physical rule files are organizational groups; they are not independent CLIPS inference services or separately focused modules.
3. Python advances the fixed phases `elicit → infer → evaluate → tally → rank → explain`. A phase fact activates relevant productions. Within each phase CLIPS forms the conflict set and chooses activations by salience and the native strategy; the adapter records agenda snapshots and native firing traces, then retracts the phase marker. This is orchestration, not replacement of expert decisions.
4. `clips/elicitation.clp` asserts applicable `question-request` facts. `choose-next-question` uses explicit question priority and deterministic key tie-breaking. This goal-directed interview is implemented with forward chaining; it is not a backward-chaining theorem prover.
5. `clips/evaluation.clp`, `composition.clp`, `geometry.clp`, `mood_theme.clp` and other scoped files produce `criterion` facts with candidate, surface, scene, priority, outcome and explanatory rule identity. Advice facts do not automatically become criteria.
6. `clips/ranking.clp::create-tally` creates a tally per candidate. `count-criterion` tracks each criterion once using its fact index. Known hard-safety/hard-client failure sets rejected; unknown mandatory status sets provisional unless already rejected. Soft satisfaction cannot rescue a rejected candidate. `consider-candidate` compares eligible before provisional, then valuable satisfaction count, then optional count. Ties retain the earlier candidate sequence. `select-champion` requires a room and at least one supported input category; it repeats up to three times, excluding already selected parent/signature.
7. `clips/explanations.clp` emits assurance/reason facts. Python joins those actual identities with source/policy metadata and formats coverage. Coverage is known applicable criteria / applicable criteria, not a probability of success. Native watches are distinct from this explanatory presentation.

**Conflict resolution is three different things:** salience/DEPTH chooses the next activation; C01–C20 describe the prototype's handling of competing design requirements; tally/rank rules choose among candidate outcomes. Salience is not a palette preference weight. Changing salience cannot supply a missing width criterion.

**Revision model:** the environment is rebuilt from the current consultation rather than incrementally maintaining old derived facts. That prevents stale inference facts from remaining active. Persistent evidence still requires deliberate versioning; rebuilding alone does not make review deletion correct.

## Verified defects and limitations

### R01 — P0: preference edits erase failed physical sample evidence

`app/consultation.py::Consultation.answer` clears `self.reviews` whenever any answer changes. `back` clears them too. The actual probe records a synthetic failed day review for `GEN-001`, obtains rejected/no selection, changes only mood, and obtains provisional/selected with identical surface colours and no review records. No aesthetic score overrode a known failure inside one CLIPS run; the adapter removed the known failure before the next run. This still breaks the intended persistence of essential evidence and loses the audit trail. The existing revision test expects clearing, so the defect is compatible with a green regression suite.

Evidence: `negative_review_erased` in [probes.json](../artifacts/deep-audit/probes.json), [before trace](../artifacts/deep-audit/review-before-trace.txt), [after trace](../artifacts/deep-audit/review-after-trace.txt). All review text is explicitly synthetic, not physical validation.

**Recommendation:** store review identity against colour/material schedule, scene and relevant context version. Preserve negative records/history until an explicit relevant change or documented reassessment; invalidated evidence must remain visible and must not silently become an accepted concept. Positive evidence must also not transfer to changed surfaces. Implement state migration and restore tests before altering behavior.

### R02 — P0: an essential objective may have no criterion

`spatial_goal=wider` and `spatial_priority=essential` trigger `wider-room` advice but no evaluated width criterion. Narrower/deeper/shorter have the same representation gap. C4 has all 2,067 schedules tied at zero fit. A small native probe supplies clearly synthetic satisfied sample/local evidence solely to isolate this omission, and `GEN-001` becomes eligible while width is unassessed. This is not an aesthetic disagreement: the promised essential requirement is absent from the gate.

Evidence: `essential_width_unassessed` in probes, [native trace](../artifacts/deep-audit/essential-width-trace.txt); `clips/geometry.clp`, `clips/evaluation.clp`, `clips/ranking.clp`. Higher, lower and grounded have narrower executable comparisons; that does not implement every spatial goal.

**Recommendation:** every declared essential objective must produce a scoped criterion or an explicit unknown/unsupported requirement that prevents eligible status. With the current single-wall model, disclose unsupported side/end-wall goals and retain them as unresolved. Do not invent numeric spaciousness cutoffs to manufacture success. Add side/end-wall representation only when justified by reviewed rules.

### R03 — P2: CLI resume fails when a saved session has reviews

`cli.py::main` calls `session.evaluate(candidates=[])` in the interactive loop without excluding reviews. `app/engine.py::run` correctly rejects review references to absent candidates. The analogous Streamlit question-only call already passes `reviews=()`. The probe raises `ValueError: Review needs an existing candidate, day/evening scene, explicit outcome and evidence reference`. The audit additionally runs the actual CLI with a saved synthetic reviewed session (see `ui-measurements.json`). This is an adapter path inconsistency, not a CLIPS error. Fix question-only orchestration without deleting persisted evidence.

### R04 — P1: candidate proposals encode undeclared design assumptions

`app/candidates.py::enumerate_candidates` cycles source swatches into wall/floor/accent roles, offers either the next swatch or hard-coded ivory on the ceiling, applies retained anchors, and adds three authored neutral schedules. It does not rank; final decisions remain CLIPS. But the choice of ivory, neutral templates and cyclic assignments is design-bearing proposal logic in Python, not wholly neutral import/arithmetic. C08 requires assignment by surface role rather than book order; the cyclic proposal is an incomplete interpretation of that policy. A palette's floor normally shares the same swatch as its non-ivory ceiling. The omitted grounded permutation counterexample proves this proposal space can miss a valid arrangement from the same swatch set.

**Recommendation:** declare authored proposal assumptions and provenance in data, provide independent role alternatives within a bounded pool, and use CLIPS for admissible role constraints and ranking. Retain neutral enumeration/arithmetic in Python. Do not naively evaluate every Cartesian permutation of every palette, and do not hide a new preference filter in Python to improve speed.

### R05 — P1: weak discrimination and implicit tie preference

C4 and C5 have zero satisfied soft criteria; their shortlists equal the basic brief. C2 has 1,119 schedules tied at its highest optional score. C1 has 407 schedules tied at its highest valuable score. Sequence order then decides. Catalogue order is deterministic, not a design rationale. The three-parent/signature restriction avoids exact duplication but does not guarantee meaningful alternatives. Different known evidence counts do not break tied soft scores. This is not a mathematical scoring bug under current policy; it limits recommendation quality.

**Recommendation:** expose no-meaningful-fit results honestly; represent actual user goals, task constraints and reviewed surface relationships before refining ties. Define explicit, reviewed preference/uncertainty/diversity ordering in CLIPS, with policy traceability and sensitivity tests. Do not introduce arbitrary weighted sums or allow evidence count to offset mandatory failure.

### R06 — P1/P2: advice is not consistently reconciled with selected designs

`task-focus` can advise restraint while an energetic objective selects a saturated schedule; `wider-room` can advise pale cool side walls while width has no evaluation. `light-base` checks the wall, leaving ceiling/floor combinations unconstrained. A known serene mood with missing mood priority produces no mood criterion at all; other composition predicates instead retain unknown criteria for unresolved priority. The audit's [mood-priority trace](../artifacts/deep-audit/mood-priority-trace.txt) reproduces this inconsistency.

**Recommendation:** make applicable-but-unresolved requirements explicit; explain real conflicts between generic advice and user preferences, preserving C01 and client choice. Either supply a reviewed criterion for the relevant task/surface or label guidance as unevaluated. In `light-base`, align the explanatory wording “optional” with its actual valuable priority.

## Requested rule-path checks

| Concern | Finding and evidence | Limit |
|---|---|---|
| Never-firing rules | Baseline production-witness tests execute every one of 182 application productions; seed is isolated. | A witness does not show frequent natural reachability or useful inference. Manual-only inputs make some paths unlikely in a default interview. |
| Always-firing guidance | With a known room, `screen-limit`, `sample-context`, `large-samples`, `surface-proportions`, `difference-not-harmony` and `explicit-uncertainty` produce recurring general advice. | Mostly explanation noise, not the dominant CPU cost. Present common caveats once. |
| Redundancy | Source families overlap in glare/sample/context intentions; original aggregation warns against duplicate votes. | No full-family exact duplicate was established; do not delete source evidence merely because titles overlap. |
| Contradictory rules | Opposing height goals are detected and reject all in C8. Task guidance versus mood selection remains an unresolved cross-layer conflict. | Multiple stylistic alternatives are not inherently logical contradictions. |
| Irrelevant conclusions | CCT/CRI collection and several global notices can add technical work without candidate differentiation. | Guidance can be valuable even if it does not change rank; require a visible next action. |
| Unavailable facts | Native parser inventory finds eight collected fields without downstream decision/advice consumers. Some useful fields are reachable only through optional editing. | A structural LHS scan is not a proof of all semantic reachability; arithmetic lux/retained inputs were explicitly excluded from this list. |
| Inference loops | All baseline, 16 full-pool briefs and finite unknown-follow-up interviews terminate. Each phase drains its agenda; counted facts suppress repeated tally of the same criterion. | No exhaustive termination proof for arbitrary future rules. |
| Repeated evaluation | Each full run recomputes all schedules and per-candidate generic criteria; Streamlit caches matching answers and reuses results across pages. | Fresh environment is appropriate for correctness; optimize joins/serialization before incremental truth-maintenance complexity. |
| Priority defects | No measured salience inversion rescuing known safety failures. Missing essential-goal representation and light-base wording are defects. | Question priority numbers express an engineering policy, not validated information gain. |
| Insufficient evidence | Provisional concepts are deliberately allowed. Known safety rejection works. Zero-fit concepts and an omitted essential goal overstate relevance/eligibility. | “Provisional” disclosure does not make every concept useful. |

## Questions and incomplete information

**Verified:** skip and explicit unknown suppress repetition while leaving uncertainty; back/revise rebuilds inference. Question selection is genuinely dynamic. Safety evidence is requested for wet areas; C5's unknown moisture/slip states remain unresolved rather than inferred from matte appearance. Follow-up counts in the eight prefilled briefs range from 9 to 14, with question-only engine runs recorded individually in each case JSON.

**Eight unused fields:** `shading`, `room_length_m`, `room_width_m`, `ceiling_height_m`, `cri_ra`, `measured_lrv`, `life_cycle_cost`, `shape`. Their values can be stored/displayed, but this audit finds no downstream inference consumer; asking the shading/CRI question itself does not count. `indoor_lux/outdoor_lux` feed deterministic arithmetic and retained HEX feeds proposals, so they are not falsely classified as unused. Numeric room depth/window-head height have a separate, scoped daylight heuristic and must not be confused with unused general dimensions.

**Conditional improvements:** ask which surfaces remain before requesting four retained colours; ask actual direct sun independently of the current E/W orientation shortcut, especially because the system correctly warns against imported north/south seasonal assumptions; request CCT/CRI only when there is an action for the data; make `tone_goal` discoverable as an optional useful objective; ask a priority only after its associated objective is chosen; surface the contradictory essential goal before unrelated questions. Do not infer a mood from age/nationality, slip from gloss, daylight quality from dimensions alone, or evidence from a user skipping a question.

**Recommendation:** keep CLIPS question requests and priorities. Add explicit interview stage and unresolved-requirement facts: concept preferences first alongside essential unknown gates, physical specification evidence when the user advances that stage, and targeted follow-ups only when they can resolve a requirement or generate actionable advice. Client changeable conflicts may offer revision; safety failures may not offer a waiver. Measure unanswered-question burden, actionability and supported-goal coverage rather than minimizing questions at any cost.

## Explanation fidelity

The source/policy/criterion joins, native agendas and current-versus-recorded trace labels are useful and demonstrable. A static dependency edge means a possible template connection; a native firing and its positive support fact versions are stronger observed evidence. Negative conditions/tests do not become observed positive causal edges. Neither graph proves aesthetic correctness. The complete detailed C1 trace parses 43,432 firing events and 130,290 activation events with zero unresolved positive support references, and its candidate outcomes match ordinary trace mode.

Current explanations often repeat criterion names, missing checks and generic guidance. They do not clearly state that a winner tied hundreds of alternatives, that width/geometry was not evaluated, or how competing task/mood priorities were resolved. A source family link is not evidence that all its original branches were executed. `app/report.py::report_html` exports escaped raw JSON rather than a concise client report. `report_json` attaches current file hashes at export time rather than an immutable inference-time bundle, creating a reproducibility risk if knowledge changes after a cached run.

**Recommendation:** explain “why this”, “why not the nearest feasible alternative”, “which requested goals were not evaluated”, and “what evidence would change this outcome”; retain downloadable native facts as the technical appendix. Persist knowledge/policy/parameter/proposal versions with each result, and distinguish evidence coverage from assurance everywhere.
