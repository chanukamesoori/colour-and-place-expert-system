# Correctness repairs — 3 December 2026

These are implemented prototype repairs, demonstrated by native CLIPS tests. They do not establish professional design suitability. The baseline checkpoint is `0b6a46e`; [baseline evidence](BASELINE_AUDIT.md) records the original defects.

| Defect / counterexample | Implemented contract | Verification |
|---|---|---|
| Known=0, mandatory-unknown=0 asserted two assurance states | Mutually exclusive guards plus invalidation of stale assurance after a native tally transition | `test_assurance_boundary_and_transition` exercises four states in one environment |
| Essential width could reach eligible without being evaluated | Explicit mandatory spatial requirements; `complete` phase supplies unknown for any missing mandatory scoped criterion | Every supported essential spatial goal, plus injected unsupported requirement, tested |
| `essential` did not belong to the tally's hard-priority vocabulary | Normalize to `hard_client` before duplicate merge/tally | Native essential failure rejects |
| Two source paths could count the same criterion twice | Merge candidate/key/surface/scene; retain both origin facts; strongest priority; hard conflicting failure dominates; other conflicts become unknown | Duplicate satisfied and conflicting hard evidence tests |
| Changing mood erased a failed sample review | Append-only events bound to exact surface schedule, lighting scene and relevant context | Negative review survives mood, restore and unrelated back navigation |
| Material/light changes could reuse unrelated evidence | Old sample remains visible as requiring reassessment; known product checks become pending on relevant context changes | Material change and snapshot round-trip tests |
| Interactive CLI failed on saved reviews during empty-pool questioning | Explicitly omit review assertions from question-only evaluation, retain them for full evaluation | Actual CLI subprocess resumes a saved negative review and exits successfully |
| External/custom proposals could violate retained surfaces | CLIPS evaluates retained HEX identity as a hard client criterion | Violating custom pool rejects; anchored generated pool remains available |
| Ties could appear to prove superiority | CLIPS emits tie and zero-fit explanations; selection remains deterministic and finite | Native witnesses plus existing duplicate/signature/empty-selection tests |

## Evidence and applicability

Sample identity contains all four role colours, scene, room/surface scope and explicit relevant context answers. Candidate IDs are stable schedule hashes; equivalent schedules under another catalogue parent share applicability. A changed colour, material, finish or lighting context cannot silently inherit a pass. An unrelated mood/theme change preserves the record. Reassessment supersedes an earlier event; explicit withdrawal appends an event. Starting a new consultation deliberately resets local history. No cryptographic signature or tamper-proof audit log is claimed.

Version 1.1 saves resolve old sequence-based IDs through the preserved legacy generator before migrating to identity-bound events. Unresolvable legacy IDs produce an error, not an invented match. Version 1.2 validates event IDs, supersession order, scenes, outcomes, references, colour schedules and fingerprints. Product evidence history is conservative: a relevant context change invalidates all known product checks until reassessed, even where an individual check might later prove reusable.

Inference results retain the rule/source bundle and knowledge hashes used by that run. JSON reports use that captured bundle rather than silently attaching newer mappings. App cache and live-trace signatures include knowledge changes as well as the consultation. Evidence coverage is a count of known applicable criteria, not confidence.

## Priority and uncertainty

Agenda salience controls which activation fires first. It does not decide whether an unsuitable candidate can win. The native tally rejects a hard safety or essential client failure regardless of aesthetics; mandatory unknowns remain provisional. Remaining candidates compare eligibility, functional task fit, valuable preferences and optional preferences lexicographically. No weights or probabilities were introduced. At most three distinct parent palettes and exact role schedules are chosen; perceptual diversity is still limited.

Assurance has exactly one level per candidate: insufficient when no criterion is known; limited when some are known but mandatory evidence remains unresolved; conditional when mandatory unknown count is zero. Rejection is a separate suitability outcome and is never overridden by an assurance label. None of these states means professionally validated.

The regression changes are explicit: the old test expecting reviews to disappear now checks persistence; a custom fixture violating retained colour now checks rejection and then evaluates anchored alternatives; the full-catalogue assertion reflects the new bounded enumeration; UI lookup uses a stable widget key. The 34 original acceptance specifications were not rewritten.
