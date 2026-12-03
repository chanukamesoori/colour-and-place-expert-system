# System architecture — 3 December 2026

Colour & Place remains a local Python 3.11 / Streamlit / clipspy application. The CLI uses the same services. There is no runtime LLM, network API, cloud service, database or hidden Python expert evaluator. Exact installed dependency pins are unchanged.

```mermaid
flowchart TD
  UI[Streamlit or CLI] --> State[Typed answers and versioned review history]
  State --> Inputs[CLIPS working memory]
  Inputs --> Questions[Native contextual questions]
  Inputs --> Context[Observations and design requirements]
  Context --> Strategy[Native design strategies]
  Strategy --> Enumerate[Python bounded schedule enumeration]
  Enumerate --> Metrics[Deterministic sRGB and Lab arithmetic]
  Metrics --> Evaluate[CLIPS criterion evaluation]
  Evaluate --> Complete[Mandatory completeness and duplicate merge]
  Complete --> Tally[Hard rejection and unknown gates]
  Tally --> Rank[Native lexicographic ranking]
  Rank --> Explain[Assurance, unresolved requirements and explanations]
  Explain --> UI
  Explain --> Export[Local reports, provenance and native traces]
```

## Ownership and phases

Python validates inputs, creates canonical candidate combinations, computes colour arithmetic, asserts typed facts, advances phases and serializes results. CLIPS alone chooses questions, derives contextual objectives, interprets comparisons, evaluates suitability, resolves domain conflicts, ranks and emits explanation facts. Source prose remains immutable evidence; explicit authored productions reference selected branches. Source strings are never used to compile decision logic.

Phases are `elicit → infer → evaluate → complete → tally → rank → explain`. Candidate construction/assertion is deferred until evaluation, after the native context/strategy phase. The proposal generator enumerates a bounded context-neutral search space with exact retained-surface substitution; it does not judge strategies or prune preference failures. CLIPS evaluates the complete resulting pool. `candidates=[]` supports fast questioning without candidate expansion.

Added `contextual-observation`, `design-requirement`, `design-strategy`, `criterion-origin`, `unresolved-requirement` and `ranking-note` facts supplement the existing candidate/criterion/tally/assurance vocabulary. Candidate criteria are scoped by candidate, key, surface and scene. Requirements with mandatory priority cannot disappear merely because no evaluator supplied an outcome. The current result schema is 2.0; consultation snapshot schema is 1.2, with explicit 1.1 migration.

## Example of real forward chaining

Low daylight asserts a contextual observation. `derive-brightness-support` creates the objective; `select-light-surface-strategy` derives the surface strategy; `light-base` and `ceiling-light-support` evaluate wall and ceiling digital L*. Separately, retained-surface observations create hard identity requirements and candidate checks. Functional-task observations derive restrained-base strategies that influence the higher functional ranking tier. Native tests prove both intermediate production firing and changed candidate outcomes.

L* is a digital sRGB proxy, not measured reflectance or illumination. Warm/cool spatial comparisons are authored prototype predicates; neutral/intermediate/boundary hues stay unknown. Main wall is a side-wall proxy and accent is an end-wall proxy; actual placement must be reviewed. Material, shading, exterior reflection and rendering-information chains produce scoped verification actions rather than fabricated physical suitability scores.

## State and provenance

`app/consultation.py` owns revision history and review applicability. `app/evidence.py` defines identity/fingerprints and bundle hashes. Relevant changes mark physical evidence pending; unrelated preferences preserve it. `app/engine.py` captures inference-time mappings and original records. `app/report.py` serializes that captured evidence. Streamlit caches are invalidated by consultation and knowledge changes.

Normal runs retain native firing logs and bounded phase agenda snapshots. Optional detailed watches retain actual fact versions and activation additions/removals. The event parser distinguishes observations from missing negative/test support. Static graphs show possible dependencies, with an additional fixed-slot/phase compatibility filter; they do not claim every edge fired or solve general reachability. The original complete-network graph and eight-tab interface remain available alongside source, domain, compatible-dependency and actual-conflict views.

## Boundaries

The current four-role single-room model lacks independent side/end-wall geometry, area fractions, spatial lighting simulation, product catalogue selection and multi-room optimization. No backward chaining or calibrated probability is implemented. Native environments are isolated per run. A complete domain model, regulatory assessment or professional expert sign-off is outside this verified prototype.
