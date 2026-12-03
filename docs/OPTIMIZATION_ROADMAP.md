# Prioritized improvement roadmap and target architecture

**Audit date:** 3 December 2026. **Scope:** existing offline prototype; application code, CLIPS rules, knowledge evidence and tests were not changed. New experiments and raw outputs are in [artifacts/deep-audit](../artifacts/deep-audit/).

**Evidence labels:** **Verified** means inspected implementation plus a reproducible check where stated; **Measured** means an observed execution on this machine; **Hypothesis** is a plausible explanation requiring further testing; **Recommendation** is proposed work, not an implemented feature; **Unverified** identifies a limit of this audit. Passing a test or matching a digital heuristic does not establish professional interior-design suitability.

## Decision and sequencing

Keep Streamlit → local Python application services → native CLIPS → local knowledge/palette files. No new service, database, LLM, ML system or cloud dependency is justified by these findings. The architecture can support a useful university project; correctness and knowledge representation must improve before a broader practical-use claim.

**P0** repairs essential correctness. **P1** improves recommendation quality. **P2** improves knowledge, reasoning, performance and reproducibility. **P3** improves user decisions and communication. **P4** is optional scope expansion. Difficulty estimates are relative engineering estimates, not delivery promises: low = localized adapter/UI correction; medium = coordinated rule/service/test change; high = representation migration plus domain review. Every item below is proposed and remains unimplemented by this audit.

## A01 — P0: preserve and scope review evidence

- **Problem / evidence:** `Consultation.answer/back` deletes all sample records. The native `negative_review_erased` probe changes only mood: identical colours go from rejected to selected/provisional. Existing regression expectations permit the deletion.
- **Root cause:** validity of evidence is represented as “all or nothing for any brief edit”, with no schedule/context identity or retained invalidation history.
- **User impact:** a previously failed sample can reappear without its failure record; positive reviews are also lost unnecessarily.
- **Proposed solution:** persist immutable review events linked to a stable schedule/material/scene/context fingerprint, with explicit active/superseded/needs-reassessment states. Unrelated preferences do not erase evidence. Relevant material/light changes invalidate applicability transparently rather than deleting history. Decide in CLIPS how active or unresolved evidence affects eligibility.
- **Exact files:** `app/consultation.py`, `app/engine.py`, `app/facts.py`, `clips/templates.clp`, `clips/evaluation.clp`, `app/ui_pages.py`, `app/report.py`, `knowledge/fact_contract.json`, `tests/test_sample_workflow.py`, `tests/test_streamlit.py`; add schema migration tests in `tests/test_engine.py`.
- **Difficulty / dependencies:** high; first settle evidence identity and legacy schema handling. No dependency on new design rules.
- **Risks:** carrying a positive review onto changed materials; treating an obsolete failure as an eternal veto; breaking older saved files. Preserve history and distinguish validity from outcome.
- **Required tests:** actual CLIPS rejection survives unrelated mood/style edit and back/restore; altered schedule cannot inherit a positive pass; explicit reassessment supersedes rather than silently deletes; candidate ID changes cannot transfer evidence to different colours.
- **Expected improvement / success measure:** zero silent review loss on tested revision paths; every selected candidate with a prior relevant failure displays its unresolved/reassessed state. Regression checks inspect persistent evidence and native criteria, not just UI strings.

## A02 — P0: make essential requirement coverage complete

- **Problem / evidence:** essential width has no evaluated criterion; the isolated native probe reaches eligible. C4/variants have unchanged zero-fit shortlists.
- **Root cause:** requirements are inferred opportunistically from individual rules; there is no invariant that every declared essential goal yields an assessed or unknown criterion.
- **User impact:** eligibility can imply fulfillment of a goal the engine never checked.
- **Proposed solution:** explicit scoped requirement facts and a CLIPS completeness rule. Every essential goal must have a known outcome or an unknown/unsupported criterion. Current unsupported side/end-wall goals stay unresolved; offer only client-changeable revision. Add actual geometry predicates later after reviewed representation, without fabricated cutoffs.
- **Exact files:** `clips/templates.clp`, `clips/geometry.clp`, `clips/evaluation.clp`, `clips/elicitation.clp`, `clips/ranking.clp`, `app/engine.py`, `app/ui_pages.py`, `knowledge/fact_contract.json`, `knowledge/criteria_catalog.json`, `knowledge/executable_rule_map.json`, `tests/test_rules.py`, `tests/test_acceptance.py`, `tests/test_knowledge_completion.py`.
- **Difficulty / dependencies:** medium; requires an agreed goal→scope contract and C01/C02/C17 interpretation, not an expanded palette database.
- **Risks:** accidentally marking optional goals mandatory, suppressing all conceptual alternatives, or treating unsupported as unsatisfied rather than unknown.
- **Required tests:** enumerate every essential goal option with actual native inference; supported success/failure/unknown; unsupported essentials never eligible; opposing goals remain rejected; known safety failure cannot be outscored; provisional concepts visibly name the unresolved requirement.
- **Expected improvement / success measure:** 100% of declared essential requirements represented in the criterion/requirement ledger; no eligible candidate with an unassessed essential objective.

## A03 — P1: improve the finite surface-assignment proposal space

- **Problem / evidence:** the three-colour grounded counterexample misses a feasible same-palette permutation; repeated floor/ceiling pairings and catalogue order appear in case outputs.
- **Root cause:** Python cyclic ordering, an ivory alternative and three neutral templates define the proposal space. C08 explicitly calls for role assignment rather than book order; the current bounded cyclic heuristic does not fully satisfy that intent.
- **User impact:** a good alternative may never be evaluated; unrelated roles receive the same vivid colour by construction.
- **Proposed solution:** represent proposal templates/role options with provenance; enumerate bounded independent assignments and submit their features to CLIPS role constraints. Preserve anchors and exact parent/edit records. Offer source-derived and explicitly generated alternatives without exhaustive four-role Cartesian growth. Order-invariance is a target for equivalent source swatch sets, not permission to erase source presentation metadata.
- **Exact files:** `app/candidates.py`, `app/engine.py`, `clips/templates.clp`, `clips/geometry.clp`, `clips/composition.clp`, `knowledge/criteria_catalog.json`, `knowledge/executable_rule_map.json`; new `knowledge/candidate_proposal_templates.json`; `tests/test_engine.py`, `tests/test_realistic_consultations.py`, `tests/test_knowledge_completion.py`.
- **Difficulty / dependencies:** high; A02 first, A06 performance work alongside. Domain review must approve role rules, not the Python adapter.
- **Risks:** candidate explosion, new ID instability affecting saved reviews, hidden pruning that excludes feasible schedules, unsupported ceiling assumptions.
- **Required tests:** omitted grounded permutation becomes discoverable; retained values never change; equivalent palette reordering does not materially change feasible semantic choices; valid candidate origins/edits remain traceable; native behavior benchmark on the expanded pool.
- **Expected improvement / success measure:** demonstrably broader feasible role choices per reviewed palette without losing essential gates; reduced source-order sensitivity and bounded response/memory cost.

## A04 — P1: connect actual room requirements to ranking

- **Problem / evidence:** dimension, width, luxury/contemporary and task/resting matched variants often return identical choices; task-focus advice does not affect the energetic concentration probe. Material anchors are copied but compatibility is not assessed.
- **Root cause:** the active fit predicates cover only a few wall/ceiling/accent digital tendencies; more source knowledge exists as advice or metadata. C06 prioritizes concentration in the task field but the current model has no represented task field.
- **User impact:** polished room-specific labels can overstate how much of the brief affected the selection.
- **Proposed solution:** first publish a supported-goal capability map. Implement selected source-backed activity/role/adjacency criteria and meaningful style elicitation, with explicit unknowns and user confirmation. Use a small optional task/side/end-wall extension only where the source decision needs it. Distinguish physical evidence, digital tendency and personal association. Do not invent a universal “luxury score” or a numeric narrow-room threshold.
- **Exact files:** `clips/geometry.clp`, `clips/composition.clp`, `clips/mood_theme.clp`, `clips/lighting.clp`, `clips/evaluation.clp`, `clips/elicitation.clp`, `clips/templates.clp`, `app/views.py`, `app/ui_components.py`, `knowledge/question_catalog.json`, `knowledge/fact_contract.json`, `knowledge/prototype_parameters.json`, `knowledge/executable_rule_map.json`, `knowledge/branch_coverage_register.json`, `tests/test_realistic_consultations.py`, `tests/test_knowledge_completion.py`.
- **Difficulty / dependencies:** high; A02/A03 and independently reviewed family branches. The A10 validation process should start before threshold changes.
- **Risks:** universal psychological claims, rules that always favour pale neutrals, coarse task labels overriding explicit user needs, unsafe inference of real material compatibility from HEX.
- **Required tests:** paired relevant inputs change an applicable criterion or explanatory unresolved state; irrelevant inputs do not; competing mood/task goals produce a named trade-off; retained anchors preserved; no inferred LRV or spectral result; every new source link has a native witness and unknown/negative counterpart.
- **Expected improvement / success measure:** every advertised supported objective has observable decision influence or explicit scoped uncertainty; held-out reviewers judge greater brief alignment, with no invented acceptance result.

## A05 — P1: meaningful ties, uncertainty and alternatives

- **Problem / evidence:** hundreds of equally scored candidates and entire zero-score pools; fixed sequence picks winners. Known evidence varies among C7's selections but does not participate in ties.
- **Root cause:** binary satisfaction counts and parent/signature diversity omit strength of user priority within a class, unresolved client exclusions and semantic alternative diversity.
- **User impact:** apparent precision of first/second/third choice is not justified by the score differences.
- **Proposed solution:** disclose tied and zero-fit groups. Preserve mandatory rejection and lexicographic priority; define reviewed CLIPS tie rules for unresolved client-critical fit, explicit preference order and meaningful role/colour differences. Show alternative trade-offs rather than claim an intrinsically best palette. Any policy refinement must be documented as a proposed change to authoritative C01/C07/C17 interpretation, not silently changed in Python.
- **Exact files:** `clips/ranking.clp`, `clips/explanations.clp`, `clips/templates.clp`, `app/explanations.py`, `app/ui_pages.py`, `knowledge/criteria_catalog.json`, `knowledge/conflict_policies.json` only if an explicitly reviewed policy change is needed, `knowledge/executable_rule_map.json`, `tests/test_rules.py`, `tests/test_realistic_consultations.py`.
- **Difficulty / dependencies:** medium/high; A02/A04, then domain/user evaluation. Better ties cannot compensate for absent useful criteria.
- **Risks:** evidence completeness masquerading as taste, arbitrary weights, duplicate source votes, accidental safety compensation or palette homogenization.
- **Required tests:** safety dominance across all score values; unknown not false; no duplicate criterion vote; deterministic ties with honest explanations; three alternatives genuinely differ under declared diversity policy; catalogue reorder experiment.
- **Expected improvement / success measure:** fewer unexplained ties in representative briefs and clear rationale for remaining ties; measurable held-out preference alignment, not just altered palette IDs.

## A06 — P2: optimize native tally and audit materialization

- **Problem / evidence:** tally takes 3.42–17.79 s of the eight full runs; 512→1,024 schedule tally time approximately quadruples while firing count doubles. Serialization and watch routing add cost. Large trace/graph payloads burden the visualizer.
- **Root cause:** measured phase bottleneck; computed fact-index negative join is a strong but not yet experimentally isolated cause. Repeated full fact extraction and eager detail construction are secondary contributors.
- **User impact:** long fresh-result waits and expensive full trace capture; additional proposals would worsen latency.
- **Proposed solution:** prototype a native processed flag or stable indexable criterion identity; verify unchanged semantic outcomes. Then serialize facts once, cache immutable metadata by content version, keep normal traces compact and build detailed graph/event views lazily. Preserve actual native agendas and explanations on demand.
- **Exact files:** `clips/ranking.clp`, `clips/templates.clp`, `app/engine.py`, `app/data.py`, `app/explanations.py`, `app/inference_trace.py`, `app/knowledge_visualizer.py`, `app/knowledge_graph.py`, `app/graph_exports.py`, `app/assets/knowledge_graph.html`, `tests/test_engine.py`, `tests/test_production_coverage.py`, `tests/test_knowledge_visualization.py`.
- **Difficulty / dependencies:** medium/high; baseline artifacts in this audit are ready. Implement separately from semantic ranking changes so equivalence is testable.
- **Risks:** double-counting/missed criteria, changed tally order changing explanations, caching stale knowledge, losing negative-condition distinctions in observed graphs.
- **Required tests:** all-candidate status/score/criterion/assurance/selected-ID equivalence across the 16 briefs and existing native witnesses; run unknown/failure mixtures; explain permitted firing-order differences; repeated pool-scaling and trace parity; browser graph functions unchanged.
- **Expected improvement / success measure:** a repeatable material reduction in full-run latency and better scaling without output drift. Define hardware and multiple-run p50/p95; aim for <2 s typical full run only as a target, not a current or guaranteed result. Cached interactions should remain <1 s on the agreed machine.

## A07 — P2: ask fewer, more useful dynamic questions

- **Problem / evidence:** eight collected inputs have no downstream consumer; shading/CRI are automatically asked. C8 continues through eleven follow-ups after a known essential conflict. Retained-material answers can trigger every other surface question.
- **Root cause:** priority catalogue lacks an explicit concept/specification stage, relevant-surface inventory and actionability contract; question generation is not tied to unmet requirement utility.
- **User impact:** technical burden and a false impression that every answer affects recommendations.
- **Proposed solution:** keep CLIPS question selection, add stage/surface/context facts and early conflict recovery. Every optional field should influence an explicit criterion, conditional action or clearly labelled record-only purpose. Ask actual direct sun independent of an orientation shortcut. Defer physical data collection when the user explicitly keeps the proposal conceptual, while retaining unresolved safety gates. Derive only deterministic quantities from already supplied facts; no inferred preferences or fabricated observations.
- **Exact files:** `clips/elicitation.clp`, `clips/templates.clp`, `clips/daylight.clp`, `clips/lighting.clp`, `app/facts.py`, `app/ui_components.py`, `app/ui_pages.py`, `knowledge/question_catalog.json`, `knowledge/fact_contract.json`, `tests/test_rules.py`, `tests/test_streamlit.py`, `tests/test_realistic_consultations.py`.
- **Difficulty / dependencies:** medium; A02 requirement ledger and A04 capability map.
- **Risks:** hiding essential evidence needs, suppressing questions needed later, accidentally turning adaptive questioning into a fixed wizard.
- **Required tests:** scenario-specific next questions with unknown/skip/back; wet checks remain pending; no CRI/shading question without a useful consumer; explicit relevant retained roles only; contradictory essentials trigger recovery; N/S actual sun can still trigger exposure questions.
- **Expected improvement / success measure:** all automatically asked questions have a traceable decision/action purpose; fewer irrelevant follow-ups for these eight cases while preserving every essential gap. Gather real task-completion time before claiming usability improvement.

## A08 — P2: reliable resume and inference-time provenance

- **Problem / evidence:** actual interactive CLI resume exits 1 when saved reviews are validated against an empty candidate pool. Result caches key answers but not rule/data versions; exported hashes are computed from current files.
- **Root cause:** question-only orchestration differs between UI and CLI, and result identity does not include its complete knowledge snapshot.
- **User impact:** users cannot reliably resume reviewed sessions via CLI; historical reports can be paired with later metadata if data changes during a cached session.
- **Proposed solution:** shared question-only service that omits reviews from that inference call while preserving stored records. Freeze CLP/policy/parameter/catalogue/proposal fingerprints and relevant metadata at inference; include that version in caches and exports. Migrate saved sessions deliberately under A01.
- **Exact files:** `cli.py`, `app.py`, `app/consultation.py`, `app/engine.py`, `app/report.py`, `app/knowledge_visualizer.py`, `app/data.py`, `tests/test_engine.py`, `tests/test_sample_workflow.py`, `tests/test_streamlit.py`; add `tests/test_cli.py` for subprocess behavior.
- **Difficulty / dependencies:** low for CLI fix, medium for versioning; align with A01 identity schema.
- **Risks:** hashing too often, cross-session mutable cached data, losing legacy restores, pairing live sources with historical inference.
- **Required tests:** actual subprocess resume with positive and negative synthetic reviews; empty/legacy/invalid snapshot behavior; changing a copied rule/data bundle invalidates cache; old export retains the old inference version; stored reviews unchanged by question-only runs.
- **Expected improvement / success measure:** all supported resume paths work; every exported decision can identify the exact rule/policy/parameter/proposal versions that produced it.

## A09 — P3: communicate useful decisions and recovery

- **Problem / evidence:** no-result page hides the actual opposing-goal reason; raw-JSON HTML export, technical evidence fields, long metadata and small swatch captions complicate decisions. SVGs cannot distinguish independent wall/task/furniture surfaces.
- **Root cause:** data/technical views are richer than client-facing decision summaries; early return bypasses conflict detail; proposal role limitations are understated visually.
- **User impact:** users may not know what to change, which goals were checked, or what a provisional image actually establishes.
- **Proposed solution:** display blocking criteria plus direct client-changeable edits; concise why/why-not and unresolved goals on cards; a printable surface schedule with evidence appendix; progressive evidence fields; explicit adopt/reassess for manual alternatives; readable labels and keyboard/zoom review. Keep actual trace/knowledge screens available for the academic demonstration. Avoid gratuitous motion or decorative complexity.
- **Exact files:** `app/ui_pages.py`, `app/ui_components.py`, `app/views.py`, `app/assets/studio.css`, `app/explanations.py`, `app/exploration.py`, `app/report.py`, `tests/test_streamlit.py`, `tests/test_ui_contract.py`, `tests/test_views.py`, `scripts/browser_redesign.py`.
- **Difficulty / dependencies:** medium; A01/A02/A05 supply trustworthy content; no new design platform required.
- **Risks:** UI phrasing overclaims physical performance, hides missing evidence, or lets users waive safety. A simplified report must not lose provenance.
- **Required tests:** explicit opposing-goal recovery, no safety-waiver control, unsupported essential goal visible, real criterion text shown, local readable export with references, retained anchor/assessment behavior on adopting exploration, keyboard/zoom/390 px checks.
- **Expected improvement / success measure:** representative users can explain the selected alternative, its main trade-off and next evidence action; verify with a small observed usability session, not a fabricated satisfaction score.

## A10 — P2: validate useful heuristics, source scope and colour boundaries

- **Problem / evidence:** all productions fire but no independent design validation exists; 160 families remain unimplemented, five operative mood labels cover only a fraction of profile metadata. Numerical correctness and source links do not establish the heuristic thresholds.
- **Root cause:** tests mostly verify authored behavior and witnesses, with limited independent recommendation-quality evidence.
- **User impact:** a consistent algorithm can still produce poorly aligned concepts and overbroad source interpretations.
- **Proposed solution:** recruit actual domain/occupant reviewers with recorded consent/credentials where relevant; use anonymized held-out briefs and blind pairwise comparisons, record disagreements and actual sample outcomes. Review selected branch predicates, not just prose titles. Add source-linked positive/negative/unknown native tests and the complete 34-pair CIEDE2000/reference-white/boundary suite. Maintain the new A–G disposition as a planning aid, not an excuse to inflate coverage.
- **Exact files:** `docs/REVIEW_FORM.md`, `docs/TEST_REPORT.md`, `knowledge/prototype_parameters.json`, `knowledge/executable_rule_map.json`, `knowledge/coverage_register.json`, `knowledge/branch_coverage_register.json`, `tests/test_colour_math.py`, `tests/test_realistic_consultations.py`, `tests/test_knowledge_completion.py`; create `docs/RECOMMENDATION_VALIDATION_PROTOCOL.md` and an appropriately anonymized local review record only after real review.
- **Difficulty / dependencies:** medium engineering, external reviewer availability; begin protocol early, then evaluate A03–A05 results independently.
- **Risks:** tuning to the eight public audit briefs, confirmation bias, presenting synthetic reviews as real, mixing cultural preference with universal claims.
- **Required tests/evidence:** full arithmetic reference checks; source trigger/counterexample review; blind comparisons on unseen briefs; measure essential coverage, agreement/disagreement and explanation comprehension separately. Record actual sample context if physical conclusions are assessed.
- **Expected improvement / success measure:** documented independent evidence for each promoted heuristic; measured change on held-out brief alignment with uncertainty and disagreement reported. No target acceptance percentage is invented in advance of a protocol.

## A11 — P4: optional expansion only after the above

- **Problem / evidence:** the four-role, one-room model cannot represent independent zones, product-specific finish alternatives or detailed appearance models. Many F/G families need data outside current scope.
- **Root cause:** deliberately narrow prototype representation and absent product/spectral/photometric evidence.
- **User impact:** useful complex-room questions remain explicitly unsupported; adding impressive models without data would produce false precision.
- **Proposed solution:** only when validated user need exists, extend scoped room/surface/product facts and local evidence imports. Independent zones or real product alternatives may be useful; CAM/spectral models, multi-user services and a new database are not currently justified. No LLM/ML runtime replacement of CLIPS.
- **Exact future files:** `knowledge/fact_contract.json`, `clips/templates.clp`, relevant `clips/geometry.clp`/`materials.clp`/`evaluation.clp`, `app/facts.py`, `app/engine.py`, `app/candidates.py`, `app/views.py`, `tests/test_engine.py`, `tests/test_realistic_consultations.py`; add local data schemas only when actual data exists.
- **Difficulty / dependencies:** high; A01–A10, real data availability and reviewed scope.
- **Risks:** model explosion, weak evidence hidden by richer graphics, university-project scope drift, inconsistent per-product versus room-wide safety.
- **Required tests:** scope isolation, product-specific evidence cannot approve another assembly, multiple-zone conflicts, snapshot migration, bounded runtime; physical model validation only against actual independent data.
- **Expected improvement / success measure:** a demonstrated previously unsupported user task becomes useful and explainable at acceptable cost. Otherwise defer this item.

## Target architecture

```mermaid
flowchart TD
    UI[Streamlit / CLI: input and decision presentation] --> SERVICE[Consultation service: validated answers and versioned evidence]
    SERVICE --> KB[Immutable local knowledge bundle fingerprint]
    KB --> PROP[Declared finite proposal templates + catalogue]
    PROP --> ADAPT[Python import and deterministic arithmetic]
    SERVICE --> ADAPT
    ADAPT --> CLIPS[CLIPS: requirements, questions, role fit, gates, ranking, explanations]
    CLIPS --> RESULT[Immutable result snapshot: criteria, sources, unresolved goals, versions]
    RESULT --> UI
    RESULT --> REPORT[Readable report + technical evidence export]
    CLIPS --> TRACE[Optional detailed native trace]
    TRACE --> GRAPH[Lazy static/observed visualizer]
    GRAPH --> UI
```

The service owns state/evidence identity; it does not own aesthetic decisions. CLIPS owns requirement completeness, applicability, candidate fitness, mandatory gates, question choice, ranking and explanatory facts. Python owns validation, arithmetic, finite data expansion and serialization. The same bundle fingerprint keys caches and reports. Native traces remain optional diagnostic artifacts associated with that exact result; the static graph remains a possible-dependency view, distinct from observed support.

Use the existing local JSON files and small modules. Introduce schemas/version fields only to solve the reproduced persistence and reproducibility defects. Do not add an ORM, event service, vector store or separate API merely to draw more boxes.

## Delivery gates

1. **Correctness gate:** A01/A02 native counterexamples fixed; state migration and safety dominance tests pass. Apply the small A08 CLI repair alongside them.
2. **Quality gate:** A03–A05 changes use reviewed source branches, explicit proposal provenance, useful sensitivity and held-out validation from A10.
3. **Efficiency gate:** A06 preserves complete semantic outcomes on unchanged rules/pools and measures repeated timings; avoid mixing ranking changes into the equivalence benchmark.
4. **Usability/demo gate:** A07/A09 expose actual unresolved goals and safe recovery; browser checks and the lecturer demonstration work with truthful coverage disclosures.
5. **Scope gate:** consider A11 only after measured need and evidence exist.

The **five highest-impact changes to implement first** are **A01 review persistence, A02 essential requirement completeness, A03 surface-role proposals, A04 task/material/goal reasoning, and A06 the native tally bottleneck**. A05 is most valuable once richer criteria exist; A08's small CLI fix can accompany the first correctness increment. These priorities intentionally follow user benefit rather than increasing rule counts.
