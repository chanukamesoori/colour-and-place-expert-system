# Performance comparison — 3 December 2026

The measured bottleneck was the native criterion tally join. The original rule joined each criterion against an absence-of-counted fact keyed through its fact index. The isolated repair stores a `counted` marker on the criterion itself and matches `counted no`, then modifies it once. Eligibility, counts and selection remain native CLIPS decisions.

**Pure performance experiment:** before adding domain semantics or expanding candidates, the same sixteen briefs and same 2,067-candidate pools were run against the isolated tally refactor. All sixteen semantic comparisons passed: candidate identity, eligibility, criterion outcomes, ranking, assurance, selected alternatives, questions, missing inputs and explanations. Only engine fact IDs and the internal counting marker were normalized. Native firing/event order is not claimed identical.

| Case | Original seconds | Tally-only seconds | Semantic parity |
|---|---:|---:|---|
| accessibility | 7.001 | 2.477 | Pass |
| assurance | 4.408 | 2.184 | Pass |
| bedroom | 7.587 | 2.379 | Pass |
| boundary | 7.375 | 2.606 | Pass |
| exclusion | 14.504 | 2.918 | Pass |
| luxury | 7.521 | 2.569 | Pass |
| missing-safety | 9.382 | 2.679 | Pass |
| narrow | 5.718 | 2.249 | Pass |
| no-valid | 7.061 | 2.479 | Pass |
| office | 5.757 | 2.344 | Pass |
| overlap | 7.022 | 2.522 | Pass |
| personal-theme | 9.451 | 2.584 | Pass |
| review-change | 5.780 | 2.322 | Pass |
| terracotta | 7.333 | 2.465 | Pass |
| timber | 10.021 | 2.636 | Pass |
| wet-failure | 9.679 | 2.625 | Pass |

Median original 7.354 s; tally-only 2.501 s. Observed per-case speed ratios range 2.02–4.97×. These are single observations per brief on this machine, not repeated-trial statistics or an SLA.

**Final expanded system:** 7.623–10.469 s (median 9.566 s) across the same sixteen input briefs, now evaluating up to 6,531 schedules and additional criteria. This is a different-workload result; it must not be merged with the pure optimization speedup.

Timings wrap `app.engine.run`, including setup/import/assertions/inference/result serialization into Python objects; writing compressed evidence files is outside the timer. Existing detailed profiling in `artifacts/deep-audit/` isolated the tally scaling problem. Phase firing counts/agenda records and complete results for the original and tally-only runs are retained in `artifacts/upgrade/baseline/` and `tally-only/`; the explicit equality result is `tally-parity.json`.

Other bounded improvements: question-only evaluation avoids proposal expansion; normal evaluation defers candidate assertion until after context inference; existing Streamlit result caches now include knowledge hashes; detailed native watches remain opt-in. No semantic candidate pruning or approximate inference was introduced. Full native fact/activation traces cost substantially more memory and export time than normal runs.

Reproduction: restore the local baseline checkpoint in an isolated checkout, run the fixed brief harness, apply only the `counted`-slot/count-criterion optimization, and compare the preserved candidate outcomes before applying any domain/ranking/proposal changes. `compare.py final` reruns current outcomes; it cannot recreate the historical isolated code merely by changing its output directory name. The preserved before/tally-only raw results are the experiment evidence.
