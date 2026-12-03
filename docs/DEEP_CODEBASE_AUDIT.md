# Comprehensive codebase audit

**Audit date:** 3 December 2026. **Scope:** existing offline prototype; application code, CLIPS rules, knowledge evidence and tests were not changed. New experiments and raw outputs are in [artifacts/deep-audit](../artifacts/deep-audit/).

**Evidence labels:** **Verified** means inspected implementation plus a reproducible check where stated; **Measured** means an observed execution on this machine; **Hypothesis** is a plausible explanation requiring further testing; **Recommendation** is proposed work, not an implemented feature; **Unverified** identifies a limit of this audit. Passing a test or matching a digital heuristic does not establish professional interior-design suitability.

**Companion reports:** [Reasoning](REASONING_QUALITY_REPORT.md) · [Eight-case evaluation](RECOMMENDATION_EVALUATION.md) · [All-family knowledge gaps](KNOWLEDGE_GAP_ANALYSIS.md) · [Prioritized roadmap](OPTIMIZATION_ROADMAP.md) · [Lecturer review](LECTURER_COMPLIANCE_REVIEW.md)

## Executive assessment

**Overall:** a credible, inspectable offline academic expert-system prototype with genuine CLIPS reasoning, an attractive working interface and unusually explicit coverage limitations. It is not yet a reliably discriminating interior-colour recommendation tool. The architecture is suitable; the next work should improve the meaning and persistence of decisions rather than add infrastructure.

**Most serious weaknesses:** (1) preference changes erase failed sample reviews; (2) some declared essential spatial goals never become criteria. Both are reproduced with actual CLIPS execution. A saved session with sample reviews also crashes interactive CLI resume. These problems were not exposed by the 250 passing regression tests.

**Accuracy and recommendation quality:** digital colour arithmetic passes independent reference checks, but heuristic correctness is not design accuracy. Dimensions and several technical inputs have no inference consumer; luxury style and task changes often leave selections unchanged. Large tied groups let catalogue sequence decide. The neutral-only hypothesis is rejected: several selected rooms have vivid, repeated ceiling/floor colours. An omitted same-palette arrangement proves the proposal generator can miss a feasible alternative.

**Knowledge coverage:** independently verified 346 source records / 240 families / 348 palettes / 26 mood profiles / 20 policies. Coverage remains 0 complete, 18 partial, 62 advisory, 160 unimplemented families; 86 source branches linked and 260 deferred. Elicitation, context and cautionary advice outpace operative candidate differentiation. No percentage should be presented as professional accuracy.

**Performance:** fresh eight-case engine runs take 5.4–20.6 s with 39,296–64,578 firings. The criterion-tally phase dominates. Native evaluation/ranking and candidate enumeration are much smaller contributors. Cached Streamlit navigation works; live detailed tracing and large graph/trace serialization have additional cost.

**Lecturer alignment:** knowledge representation, real inference, conflict sets, conflict handling, dynamic questions, incomplete information, alternatives, ordinal uncertainty, explanations and local relevance can be demonstrated. The slides do not require every source family, both inference directions, ML, cloud services or a specific rule count. The current work does not establish external expert validation or a grade.

## Ten recommended improvements, ordered by impact

1. Preserve and version failed sample evidence across unrelated edits (**P0**).
2. Represent every essential goal as assessed or explicitly unresolved (**P0**).
3. Correct the finite proposal space: independent surface roles and declared generation assumptions (**P1**).
4. Connect task, retained-material adjacency and supported spatial/style objectives to meaningful selection (**P1**).
5. Explain and improve coarse ties, uncertainty and alternative diversity using explicit CLIPS policies (**P1**).
6. Repair the measured tally bottleneck without moving expert decisions into Python (**P2**, parallel with early correctness work).
7. Reduce purposeless/technical questions using CLIPS stage/context requests (**P2**).
8. Make saved-session/CLI and inference-time provenance reproducible (**P2**).
9. Present actionable no-result recovery, concise comparisons and a readable client report (**P3**).
10. Validate operative heuristics and held-out recommendations independently before expanding coverage (**P2**).

See [the detailed roadmap](OPTIMIZATION_ROADMAP.md) for exact files, dependencies, risks and acceptance criteria; optional advanced features are P4.

## Verified baseline and inspection scope

Read the repository instructions, project specification, progress log, README, test reports, lecturer requirements, authoritative conflict policies, fact contract and previous implementation/visualization reports. Inspected the application modules and CLIPS rules, catalogue and profile structures, all 240 consolidated family entries/346 branch conditions and actions, source mappings, input dictionaries, acceptance/production/UI tests, and generated graph model/export code. Previous reports were treated as claims to check, not primary proof.

The audit protected 107 existing application/assets, CLIPS, knowledge, test, script, requirement and Streamlit configuration files with SHA-256 before analysis. Final preservation results are in [preservation-check.json](../artifacts/deep-audit/preservation-check.json). The six reports, audit artifacts and PROGRESS update are new audit work; no implementation fix was applied. The test suite may refresh its ordinary execution-coverage artifact; original source evidence was not changed.

Executed baseline: `.venv/bin/python -m pytest -q --junitxml=artifacts/deep-audit/baseline.xml` → **250 passed in 72.09 s**. `python3.11 scripts/verify_knowledge.py` → PASS with the inventory above; that script is structural validation, not inference testing. Existing exact dependency pins use Python 3.11, clipspy 1.0.6, Streamlit 1.68.0 and pytest 9.2.0. No package was added. Scientific reference retrieval was audit-time only; the application runtime remains offline.

**Limits:** this is a single-machine audit with single-run timing samples and fictional briefs, not load testing, expert validation or a real paint/material assessment. Original books were not all re-obtained and every cited page independently rechecked. Full formal rule consistency, all possible combinations and WCAG certification were not established. Specialist/clinical/public design obligations and local regulations were not invented or certified.

## Architecture map and information flow

```mermaid
flowchart TD
    UI[Streamlit frontend: app.py and ui_pages] --> CM[Consultation manager: answers, history, reviews]
    CLI[Local CLI] --> CM
    CM --> AS[Python application services: validation and orchestration]
    KB[Read-only source evidence + explicit policy/parameter data] --> AS
    PAL[348 palette records + stored digital features] --> GEN[Finite candidate proposal adapter]
    AS --> GEN
    GEN --> FACT[Scoped inputs, swatches, measurements and review facts]
    AS --> FACT
    FACT --> CL[Native CLIPS environment]
    RULE[Authored templates and production rules] --> CL
    CL --> Q[Dynamic question selection]
    Q --> UI
    CL --> CR[Criteria, mandatory gates, tallies and ranking]
    CR --> EX[CLIPS assurance / explanation facts]
    EX --> JOIN[Python source and policy joins]
    JOIN --> UI
    JOIN --> EXP[JSON and HTML exports]
    CL --> TRACE[Native agendas, firings, activations and fact versions]
    TRACE --> VIS[SVG previews and knowledge / trace visualizer]
    KB --> VIS
    RULE --> VIS
    VIS --> UI
```

Candidate eligibility, ranking and question choice are genuine CLIPS decisions. Python's cyclic surface assignments, ivory ceiling and neutral proposal templates are design-bearing candidate-space assumptions requiring explicit provenance; they are not a second scoring engine. Physical rule files are logical organization under the native environment, not microservices. No remote inference, LLM, ML, network data lookup or cloud storage is required at runtime.

| Component / files | Responsibility and audit assessment |
|---|---|
| `app.py` | Seven-page navigation; answer-keyed session result cache; question-only calls exclude candidates/reviews; full results reused across pages. Cache signatures omit knowledge/rule version. |
| `app/ui_pages.py`, `app/ui_components.py`, `app/assets/studio.css` | Dashboard, adaptive interview, cards, comparisons, explanations, library and evidence forms. Presentation does not decide winners. No-result early return obscures actionable conflict. |
| `app/consultation.py` | Validated current answers/history, review records, snapshot/restore; evidence clearing is the key state defect. |
| `app/facts.py`, `app/data.py` | Typed/evidence-aware adapters and local JSON loading. Repeated uncached metadata reads are secondary overhead. |
| `app/candidates.py`, `app/colour_math.py` | Finite proposals, anchors and deterministic sRGB/Lab/difference arithmetic. Proposal-space completeness differs from mathematical correctness. |
| `app/engine.py` | Fresh native environment, explicit scoped facts, phase orchestration, watches, agenda/fact serialization and results. No Python winner selection. |
| `clips/templates.clp`, `elicitation.clp` | Fact contract and genuine dynamic question rules. Questions do not require the full candidate pool. |
| `clips/evaluation.clp`, `composition.clp`, `geometry.clp`, `mood_theme.clp` | Candidate criteria and design goals; missing width criterion is not repaired by advice or priority labels. |
| Other context/daylight/lighting/material/accessibility/validation `.clp` files | Conditional advice, some evidence gates and arithmetic interpretation. Inspect source links for actual branch scope. |
| `clips/ranking.clp`, `explanations.clp` | Mandatory-state protection, lexicographic scores, deterministic ties and ordinal assurance. Tally is the measured CPU bottleneck. |
| `app/explanations.py`, `app/report.py` | Source/policy joins and actual-result export; report HTML is raw escaped JSON, current hashes are attached at export rather than frozen at inference. |
| `app/exploration.py`, `app/views.py` | Separate CLIPS-evaluated manual alternatives, retained-anchor constraints, room SVGs and digital comparisons. Exploration does not automatically adopt its result into the persistent brief. |
| `app/clips_parser.py`, `app/knowledge_graph.py` | Balanced CLIPS parsing and conservative static relationships/source hierarchy; declarations are not evidence of native causal execution. |
| `app/inference_trace.py`, `app/graph_exports.py`, `app/knowledge_visualizer.py`, `app/assets/knowledge_graph.html` | Native event support, local graph/exports, eight-tab visualizer and playback. Source/dependency/observed edges are distinct. |
| `knowledge/` | Original evidence, catalogue, profiles, policies, engineering parameters and explicit implementation/branch registers; prose is never matched into executable decisions. |
| `tests/`, `scripts/`, `docs/knowledge_visualization/` | Actual CLIPS witnesses, acceptance/UI/math/trace checks and offline exports. High firing coverage does not measure design utility. |

Exact symbol locations for reviewed functions/productions are preserved in [symbol-locations.txt](../artifacts/deep-audit/symbol-locations.txt). The central reasoning defects and native trace references are developed in [REASONING_QUALITY_REPORT.md](REASONING_QUALITY_REPORT.md).

## Colour-science audit

**Verified implementation:** `app/colour_math.py` validates `#RRGGBB`, decodes 8-bit sRGB, applies the piecewise transfer function (0.04045 breakpoint), transforms linear RGB to XYZ and normalizes Lab to the stated D65 reference. Chroma is `sqrt(a²+b²)` and hue uses wrapped `atan2`; these are digital colour-space quantities, not paint spectra or measured reflectance. The W3C conversion reference provides a primary comparison for sRGB transformations; its CSS Lab convention uses D50, so direct comparison with this D65 Lab requires deliberate reference-white adaptation, not a silent swap. [W3C CSS Color conversion reference](https://www.w3.org/TR/css-color-4/#color-conversion-code).

**Measured:** all **34/34** published Sharma/Wu/Dalal CIEDE2000 reference pairs pass absolute tolerance **0.0001**; maximum error **0.000049499**, reverse-order symmetry error zero. An independently written inverse transform applied to **1,007** RGB samples yields maximum **0.0004343 of one 8-bit code value** round-trip error. The 256-level greyscale is strictly monotonic. All **1,032** stored swatch features agree with recomputation to their stored four-decimal rounding (maximum error about **0.00005**). Numerical endpoints show only floating-point residuals near white/neutral. Evidence: [math_checks.py](../artifacts/deep-audit/math_checks.py), [math-checks.json](../artifacts/deep-audit/math-checks.json); [primary reference implementation/test dataset](https://hajim.rochester.edu/ece/sites/gsharma/ciede2000/), [reference pairs](https://hajim.rochester.edu/ece/sites/gsharma/ciede2000/dataNprograms/ciede2000testdata.txt).

**No mathematical defect found in these checks.** They are not an exhaustive proof over every floating-point input. Neutral hue is numerically unstable at near-zero chroma; the CLIPS neutral threshold and boundary-unknown bands help prevent arbitrary hue-based exclusions. Sector, chroma, lightness and mood thresholds in `prototype_parameters.json` and authored rules remain proposed engineering heuristics, not standards or validated human judgments. Fixed Lab-angle sectors also do not capture every person's named-colour boundary; C7 shows why an ambiguous exclusion needs explicit user review.

**Misuse checks:** no Delta E harmony score was found; comparison distance is presented as difference and corresponding advice rejects a harmony/compliance interpretation. HEX Lab lightness is not converted into physical paint LRV. No spectral relighting model or calibrated confidence probability exists. Assurance is ordinal and evidence coverage is explicitly not confidence. Mood rules use limited digital proxies and disclose their proposed nature; those disclosures do not independently validate emotional outcomes. Generic source prose is not executable universal colour psychology.

**Recommendation:** promote the 34-pair reference regression into the maintained maths tests in a later implementation task; document D65/reference assumptions at export and compare only common-reference colours; retain hue/chroma/neutral boundary tests; use client confirmation for named-hue exclusions and independently review heuristic thresholds. Do not add CIECAM, spectral rendering, pigment mixing or light-dependent physical appearance predictions without required material/viewing data. No new mathematical model is needed to repair the two P0 defects.

## Actual performance and resource use

| Case | Enumeration s | Engine s | Native tally s | Firings | Process peak RSS MiB |
| --- | --- | --- | --- | --- | --- |
| C1 | 0.0058 | 7.159 | 4.972 | 43432 | 192.6 |
| C2 | 0.0054 | 5.742 | 3.623 | 39298 | 181.2 |
| C3 | 0.0060 | 7.224 | 5.031 | 43435 | 192.0 |
| C4 | 0.0052 | 5.470 | 3.472 | 39296 | 179.6 |
| C5 | 0.0049 | 11.986 | 9.362 | 55845 | 216.3 |
| C6 | 0.0051 | 5.402 | 3.424 | 39301 | 180.9 |
| C7 | 0.0052 | 20.567 | 17.787 | 64578 | 254.4 |
| C8 | 0.0050 | 9.412 | 7.076 | 45498 | 206.2 |

Memory is Linux process peak RSS measured after the engine call, including interpreter/imports/native CLIPS and results; it excludes later JSON/gzip export and follow-up interviews. It is not retained session memory or a clean measure of only the CLIPS heap. Enumeration is approximately 5–6 ms: redesign it for recommendation completeness, not because it is the current CPU bottleneck.

**Profile:** C1's instrumented Python run makes about 25.8 million calls over 10.83 s. Native phase runs account for 6.52 s cumulative (5.23 s native `_clips.Run` self time). Final fact serialization takes about 1.98 s; `fact_record` is called 58,077 times. Native watch routing, agenda iteration and fact extraction contribute secondary overhead. Profiling slows the run and must not be confused with the uninstrumented 7.16 s observation. See [pipeline-profile.txt](../artifacts/deep-audit/pipeline-profile.txt).

**Measured scaling for the same basic brief, different pool sizes:**

| Schedules | Engine s | Tally s | Firings |
| --- | --- | --- | --- |
| 64 | 0.0822 | 0.0088 | 1239 |
| 128 | 0.1626 | 0.0238 | 2455 |
| 256 | 0.3262 | 0.0701 | 4887 |
| 512 | 0.7407 | 0.2357 | 9751 |
| 1024 | 1.9404 | 0.9112 | 19479 |

**Verified:** firing count scales roughly linearly while tally time grows much faster. At 512→1,024 schedules, tally time rises from 0.236→0.911 s. In C7 tally consumes 17.79 of 20.57 s (about 86.5%). Tens of thousands of firings partly represent necessary per-candidate criteria and three scans for alternatives; firing count alone is not the problem.

**Hypothesis, strongly supported by code/profile:** `count-criterion`'s negative `counted` join uses a computed `fact-index` comparison while modifying candidate tallies. It can repeatedly perform expensive matching as counted/tally facts grow. The audit measured the phase and scaling, not CLIPS internal beta-network operations; exact join-cost attribution still needs a focused A/B implementation experiment.

**Recommendation:** evaluate an explicit processed state or stable criterion identity with a simple indexed join, preserving native criterion counting and mandatory-state semantics. Compare complete candidate statuses/scores/selections/criteria/explanations against baseline before accepting the optimization. Then reduce duplicate fact serialization, cache immutable metadata by content version and make full trace materialization on-demand. Do not transfer the expert scorer to Python, prune candidates with hidden preferences or discard explanations to claim speed.

**Streamlit AppTest observations** (backend render duration, not browser paint time):

| Page/action | Seconds | Native inference calls |
| --- | --- | --- |
| dashboard | 0.216 | 0 |
| Room Analysis | 0.177 | 1 |
| Colour Recommendations | 5.627 | 1 |
| Room Visualization | 0.011 | 0 |
| Expert Explanation | 0.642 | 0 |
| Knowledge Explorer | 0.009 | 0 |
| Colour Recommendations | 0.034 | 0 |
| conflicting essential goals | 7.362 | 1 |

The cached repeat recommendation page takes 0.034 s with no inference; the first takes 5.627 s with one full run. Question-only inference takes 0.014 s inside a 0.177 s analysis render. Expert explanations render in 0.642 s with cached inference. These observations refute a blanket claim that every Streamlit rerun re-evaluates all palettes. An answer edit correctly invalidates the answer cache; a rule/data-file edit alone is not part of its signature.

**Graph/trace measurements:** static model build **0.055 s** for **900 nodes / 1,758 edges**; graph HTML generation **0.015 s**, output **1,734,588 bytes**. Parsing the detailed C1 native trace takes **3.156 s**, yielding **43,432 firings**, **130,290 activations**, **45,479 positive fact-support edges**, zero unresolved positive support references. That combined scaling/graph/trace measurement process reaches **458.1 MiB peak RSS**, which is not the graph alone. Detailed C1 engine capture takes **11.705 s** versus normal **7.159 s**, with identical non-trace outcomes. The visualizer contains eager tab work and repeated graph payloads; event aggregation and lazy detail construction are sensible follow-up experiments. Browser frame rate, full retained browser heap and concurrent-user memory were not measured.

Evidence: [performance.json](../artifacts/deep-audit/performance.json), [performance.py](../artifacts/deep-audit/performance.py), [ui-measurements.json](../artifacts/deep-audit/ui-measurements.json). A <2 s typical full recommendation and <1 s ordinary cached interaction can be **proposed targets**, not current promises; define hardware and p50/p95 protocol before using them as release criteria.

## Frontend and complete workflow audit

**Measured browser check:** sandboxed local Chromium passes dashboard/start, visual question cards, pending evidence, skip/back/reset, actual consultation inputs, three CLIPS result cards, swatch disclosure, room navigation, five room templates, explanations/native agenda, library and 390 px layout. The standalone knowledge graph works with HTTP(S) blocked; search, module/book/status filters, directional depth, zoom, pan, keyboard inspection and local SVG download pass. All eight visualizer tabs, recorded event playback and a fresh current-consultation native capture pass. Zero observed JavaScript exceptions; no external requests from the standalone graph scenario. These checks are scenario coverage, not all-network/all-accessibility certification.

Fresh evidence: [browser-redesign.json](../artifacts/deep-audit/browser-redesign.json), [browser-knowledge-visualization.json](../artifacts/deep-audit/browser-knowledge-visualization.json), [screenshots](../artifacts/deep-audit/screenshots/).

| Area | What works | Decision-relevant improvement |
|---|---|---|
| Dashboard/navigation | Clear start, library and local consultation controls; coherent visual hierarchy | Make current brief/next unresolved requirement the primary returning-user action. Do not add animation. |
| Interview | CLIPS-selected questions, why prompt, pending/skip/revision; no fixed questionnaire | Stage physical evidence collection; hide finding/provenance fields until relevant; use explicit retained-surface inventory. The safety form currently shows several technical fields before a useful answer. |
| Result cards | Clear provisional status, four labelled surface swatches, source candidate IDs | State unsupported goals and ties; show one substantive advantage/trade-off per alternative. Attractive previews must not imply validated whole-room performance. |
| No results | Safe failure to produce a false palette | Show the actual blocking criterion and direct edit action. AppTest confirms only generic guidance and a return-to-brief button for opposite essentials. |
| Comparison/exploration | Digital side-by-side SVGs and separately CLIPS-evaluated custom alternative; retained anchors respected | Add a deliberate adopt/reassess workflow and explain that Delta E is difference, not better design. Preserve evidence version rules. |
| Room preview | Local SVG, five room templates, explicit conceptual limitation | One wall role paints several walls; accent maps to furniture/door. Identify these role limitations before offering side/end-wall spatial goals or item-specific retention. |
| Expert explanation | Actual rules, facts, sources, policies and agendas accessible | Prioritize why selected / why not / unresolved goal. Move long technical trace below client decisions; large 2,067-candidate selectors need scoped search. |
| Knowledge Explorer | Honest full/partial/advisory/deferred counts, source and palette browsing | Keep coverage readable and clearly separate from inference quality. Mobile cards are long but did not overflow in tested viewport. |
| Knowledge Base Visualizer | Eight tabs and offline artifact are usable, static/observed distinctions preserved | Lazy-load large tabs/events and summarize repeated activations. No need for a new graph framework or backend service. |
| Save/restore | Current schema and legacy answer restore validated; browser/UI controls exist | Interactive CLI review resume fails; persistent evidence identity and inference-time hashes need repair. Browser file-upload bytes were not independently automated in this audit. |
| Readability/accessibility | Named controls, SVG roles, focus styling, labelled colour values; tested no horizontal overflow at 390 px | Small 9–11 px captions/chip labels and long evidence forms deserve keyboard/zoom/contrast review. No screen-reader or formal WCAG pass is claimed. |
| Export | Actual inference JSON and local HTML export, escaped content | Offer a concise printable surface schedule, rationale, unresolved checks and evidence appendix; current HTML is a raw JSON dump. |

**Visual assessment:** the desktop layout has deliberate breathing room and coherent colour/type hierarchy; there is no evidence that adding visual complexity would improve decisions. The most serious usability problem is the mismatch between the apparent specificity of a polished room preview and the limited evidence behind its rank.

## Evidence index and reproduction

- [Baseline JUnit](../artifacts/deep-audit/baseline.xml): existing 250-test suite, no test edits.
- `audit_cases.py`: eight initial consultations + eight variants, separate processes; `C*-result.json.gz` includes complete native traces/phase agendas.
- `probes.py`: failed-review persistence, missing essential width, CLI call semantics, missing mood priority, task-versus-mood and omitted grounded arrangement.
- `math_checks.py`: 34 external reference pairs, independent inverse transform, stored-feature and boundary checks. Reference data is local after audit-time retrieval.
- `performance.py`: native phase/pool scaling and graph/trace costs; `pipeline.prof` supports deeper local inspection.
- `browser_audit.py`: reuses existing browser scenarios with redirected audit outputs; original scripts unchanged and Chromium sandbox retained.
- `ui_measurements.py`: counts actual inference calls across rerenders, records no-result UI and executes failing CLI resume.
- `family-dispositions.json`: all 240 families, complete original source references and new audit A–G dispositions.

Reproduction commands (from the project directory):

```bash
.venv/bin/python -m pytest -q --junitxml=artifacts/deep-audit/baseline.xml
python3.11 scripts/verify_knowledge.py
.venv/bin/python artifacts/deep-audit/audit_cases.py
.venv/bin/python artifacts/deep-audit/probes.py
.venv/bin/python artifacts/deep-audit/math_checks.py
.venv/bin/python artifacts/deep-audit/performance.py
.venv/bin/python artifacts/deep-audit/ui_measurements.py
# Requires the existing local Streamlit service on 8521 and local browser/socket permission:
.venv/bin/python artifacts/deep-audit/browser_audit.py
```

The audit harnesses intentionally reproduce defects; a captured CLI exit 1 is expected evidence, not a passing product behavior. No fixes in this report have been implemented.
