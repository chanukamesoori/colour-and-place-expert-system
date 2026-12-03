# Architecture and knowledge representation

This is a single-room, offline classical expert-system prototype. The checked-out repository began as a build kit, not the later checkpoint described in the request. The original source registry, source records, master families, palettes and proposed acceptance scenarios are preserved.

## Components

| Component | Responsibility |
|---|---|
| `app.py` | Streamlit navigation, widgets and presentation; never candidate decisions |
| `app/consultation.py` | Current answers, history, validation, save/restore and fresh recomputation |
| `app/facts.py` | Finite vocabulary, explicit input states, typed validation and evidence-reference requirements |
| `app/engine.py` | CLIPS environment lifecycle, typed assertion, phase orchestration, native trace and serialization |
| `clips/*.clp` | Contextual inquiry, guidance, eligibility, criterion outcomes, ranking and assurance |
| `app/candidates.py` | Deterministic enumeration of catalogue role assignments and retained anchors; no ranking |
| `app/colour_math.py` | sRGB D65 / 2° Lab, CIEDE2000 and illuminance ratio arithmetic |
| `app/explanations.py` | Joins actual rule IDs to source records and policies |
| `app/views.py` | Escaped HTML swatches and reusable conceptual SVG |
| `app/report.py` | Local JSON/HTML exports including actual facts, trace and source versions |
| `cli.py` | Same engine through a terminal consultation |

## Task, inference, domain and strategy views

```mermaid
flowchart LR
    U[User answers or revises] --> V[Typed facts and provenance]
    V --> E[Fresh isolated CLIPS environment]
    K[Explicit CLIPS productions] --> E
    D[Catalogue data and authored parameters] --> E
    E --> Q[Contextual question requests]
    Q --> U
    E --> R[Scoped criterion outcomes]
    R --> G[Hard eligibility gate]
    G --> C[CLIPS lexicographic selection]
    C --> X[Concepts, explanations and exports]
    E --> T[Native agenda and firing trace]
    T --> X
```

Domain knowledge lives in explicit productions with rule-to-family, source-branch and policy mappings. Source prose is evidence for inspection; it is never matched or translated to executable rules at runtime. Problem-solving knowledge is the phase schedule and CLIPS control/ranking rules. The task is propose, evaluate, critique and revise a room colour concept. The strategy is to ask relevant questions, keep uncertainty explicit, offer feasible alternatives and recompute after revisions.

Each environment represents one consultation and one room. Inputs carry consultation ID, key, room/surface/lighting-scene scope, value, state, provenance and reference. Retained wall/ceiling/floor/accent colours are separate from global room preferences. Candidate, swatch, hue, review, criterion, support, advice, question-request, tally, chosen, assurance and measure templates are independent. Multi-room and independent zones are deferred, not simulated with room-global claims.

## Inference phases

1. **elicit**: relevant CLIPS rules assert question requests. Highest priority wins; lexical key order breaks equal priorities. Explicit unknown and skipped submissions are not reasked automatically. Users may edit either.
2. **infer**: domain rules produce scoped guidance, conflicts and validated interpretation of arithmetic. Unknown values do not satisfy ordinary conditions.
3. **evaluate**: each candidate receives scoped criteria. Categorical hue inference and essential exclusion checks also occur here.
4. **tally**: CLIPS counts each criterion once; source support facts are not additional votes. A known hard failure rejects. A hard unknown makes the candidate provisional. Safety cannot be traded against aesthetic fit.
5. **rank**: a deterministic linear tournament chooses up to three candidates: eligible before provisional, then valuable satisfaction, then optional satisfaction, then stable candidate ID. One arrangement per parent palette and one per distinct four-surface colour schedule. Candidate eligibility and comparisons are CLIPS decisions.
6. **explain**: CLIPS emits ordinal assurance. No evaluated evidence means insufficient; outstanding mandatory evidence means limited; otherwise conditional. No automatic reviewed or compliance status exists.

The agenda uses CLIPS depth strategy. Salience schedules rule firing, not certainty. Broad bands: safety checks 200, hue classification 180 and exclusion evaluation 150, conflicts/inquiry 100, lighting/function 60, spatial/material 40, preferences 20, final presentation/control 0. Evaluation and tally phases prevent ranking before gates are resolved. Question priority is a separate explicit slot used to select the question after all applicable inquiry rules have fired.

## Alternatives and evidence

Every palette swatch is offered as the dominant wall colour, with cyclic secondary/accent allocation and a catalogue or added-ivory ceiling. Duplicate schedules within a parent are removed as data deduplication. Three neutral proposals are explicitly labelled generated. Added ivory and retained-anchor replacements carry parent IDs and modification records. Enumeration is bounded; it is not an exhaustive permutation of every possible finish.

Mandatory product checks are tied to named surfaces shared by the proposed schedules. The system does not pretend that a palette database is a product catalogue. If the actual floor product is unsuitable, colour changes cannot repair that evidence. Alternative product-specific assemblies are outside the current catalogue.

Sample reviews through the interface and engine API are per candidate and per day/evening scene, require explicit outcome and reference, and cannot silently approve every palette. The UI requires an explicit candidate, scene, observed outcome and actual evidence reference; it does not collect professional sign-offs. Revisions to the brief invalidate stored sample reviews. Versioned consultation snapshots preserve current answers, review records and consultation ID; legacy answer-only saves remain readable. See LIMITATIONS.md.

Applicable criterion identities and scopes are common across the pool. Known and unknown outcomes differ without changing scope. Coverage is `100 * (satisfied + unsatisfied) / (satisfied + unsatisfied + unknown)`; undefined for no applicable criteria. It is never a confidence probability. Unknown criteria add no satisfaction.

## Traceability and knowledge coverage

`knowledge/executable_rule_map.json` maps every compiled production. `coverage_register.json` audits all 240 families, `branch_coverage_register.json` all 346 source records, and `policy_implementation.json` all 20 policies. No family is labelled fully implemented. Policy coverage means an explicit scoped guard, inference or advisory workflow exists, not that every related source branch is implemented.

The native `watch rules` trace records actual rule firings and matched fact IDs. Initial input/candidate/swatch facts are exported by those IDs. Phase-boundary agenda snapshots retain the first 100 activations and report the full activation count; the firing trace itself is complete. Intermediate mutable tally history is not reconstructed as if it were retained evidence.

## Numeric and UI boundaries

CIEDE2000 measures digital similarity only. No HEX-to-LRV, spectral relighting, paint mixing, safety contrast threshold or aesthetic harmony score is implemented. Proposed numeric mood and hue predicates are documented in `prototype_parameters.json` and explicit CLIPS code. Hue boundaries use a 3° uncertainty band; ambiguous essential exclusions stay unknown. Input numbers must be finite and within the declared range.

The SVG shows a schematic room; all three walls share one wall role. Furniture uses the accent role. This is an interactive alternative comparison, not CAD or a physical lighting simulation. No runtime network service, model or external API is used. Streamlit telemetry is disabled and the server binds to loopback by default.

## UI redesign boundaries

`app.py` orchestrates navigation and caches full/question-only results by the entire versioned consultation snapshot. Question-only evaluation excludes candidate-specific sample reviews because its candidate pool is empty; full evaluation still includes them. `ui_pages.py` composes pages from reusable `ui_components.py`, `views.py` and local studio CSS. Stage labels, illustrated choices, template selection, HEX inspection and counts are presentation only.

`clips/ui_context.clp` adds seven essential-input projections plus one preference question and one optional preference criterion. These nine productions have engineering/policy mappings; no new source branch is claimed. Unknown/skipped/not-applicable evidence remains unresolved. `Answer.evidence_state` records pending/documented states while CLIPS uses the validated underlying known/unknown status and provenance. Old saved snapshots remain readable. Lightfastness verification also requires provenance/reference.

`app/exploration.py` validates an edited schedule, enforces retained input colours, then invokes the same CLIPS evaluator on that schedule. It copies no physical sample reviews and does not mutate the consultation or promote the experiment into the original shortlist. No expert comparison occurs in Python.
