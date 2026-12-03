# Knowledge completion verification — 3 December 2026

**250 passed in 80.71 seconds**, zero failures, errors or skips. All 34 original acceptance scenarios are preserved, and all **182 application productions** have actual firing witnesses. No new dependencies were installed.

| Executed check | Actual result | Evidence |
|---|---|---|
| Full suite before production changes | 237 passed in 136.63 s | `artifacts/knowledge-completion-baseline.xml` |
| New reasoning, original acceptance and all-production witnesses | 49 passed in 5.27 s | `artifacts/knowledge-completion-core.xml` |
| Final full regression | 250 passed in 80.71 s | `artifacts/knowledge-completion-final.xml` |
| Native production coverage | 182 compiled, 182 fired, none missing | `artifacts/production-coverage.json` |
| Identical-input before/after consultations | 15 full-catalogue pairs; input dictionaries and pool hashes match | `artifacts/knowledge-completion-before.json`, `knowledge-completion-after.json` |
| Original source integrity | Hash tests and structural checker pass | Full suite; `scripts/verify_knowledge.py` |
| Dependency / Python validation | `pip check`: no broken requirements; `compileall`: exit 0 | Executed in local Python 3.11 venv |
| Visualizer regeneration | 182 application + six seed diagrams; 900 nodes; 212 listed artifacts plus manifest; zero unresolved native records | `docs/knowledge_visualization/EXPORT_MANIFEST.json` and generated model/report |
| Actual browser workflow | PASS; offline HTML, all controls and eight tabs, native demo/current capture, 390px layout; zero JavaScript errors or offline web requests | `artifacts/browser-knowledge-visualization.json` and seven refreshed `knowledge-*` screenshots |
| PDF and visual inspection | Valid one-page PDF 1.4; rendered with `pdftoppm`; overview, new-rule explorer and coverage view inspected | `KNOWLEDGE_BASE_OVERVIEW.pdf` and screenshots |

```bash
.venv/bin/python -m pytest -q --junitxml=artifacts/knowledge-completion-final.xml
.venv/bin/python scripts/verify_knowledge.py
.venv/bin/python scripts/audit_coverage.py
.venv/bin/python scripts/completion_audit.py
.venv/bin/python scripts/generate_knowledge_visualization.py
.venv/bin/python scripts/compare_knowledge_completion.py
.venv/bin/python scripts/report_knowledge_completion.py
.venv/bin/python -m pip check
.venv/bin/python -m compileall -q app scripts tests app.py cli.py
```

`tests/test_knowledge_completion.py` exercises every new production with positive and missing-trigger contexts through native CLIPS. Additional checks cover hue wrapping and boundary/neutral uncertainty, changed ranking, essential failure dominance, grounded/retained conflicts, unknown priorities, duplicate outcomes, evidence provenance, humid timber versus wet slip, wall versus floor sheen, question skipping, state isolation/revision, source merges and the existing Streamlit evidence form. The full suite retains all prior engine, acceptance, catalogue, UI and visualization checks.

The 15 comparison pairs show three shortlist changes, three newly enforced failures rejecting all 2,067 current specifications, preserved wet-safety rejection, context-specific advice, explicit missing review evidence and no preference satisfaction for unresolved priority. All nonempty shortlists retain three distinct parent palettes. This verifies intended software behaviour; it does not establish professionally rated accuracy, occupant satisfaction or measured room performance. Complete observations are in [KNOWLEDGE_IMPLEMENTATION_REPORT.md](KNOWLEDGE_IMPLEMENTATION_REPORT.md).

The visualizer's fictional demonstration now records 51,703 firings over 2,067 candidates and three provisional alternatives. Every individual rule SVG and exported manifest/source hash is checked by the passing visualization tests. The browser harness now derives the unimplemented-family count from the exported coverage model instead of assuming the historical 184.

Browser command: `.venv/bin/python scripts/browser_knowledge_visualization.py --launch-browser /home/chanuka/.cache/ms-playwright/chromium-1248/chrome-linux64/chrome`. Streamlit ran on loopback **8521**. The default sandbox blocked server socket creation; reviewed local execution permission allowed the app and browser checks. Chromium's own sandbox remained enabled. No security control was disabled.

Current coverage: **18 partial / 62 advisory / 160 unimplemented families; 86 linked / 260 deferred branches; zero fully implemented families**. All 240 classifications and remaining gaps are documented. Source-page and professional validation, candidate-specific product assemblies, independent walls/zones and calibrated certainty remain outside this completed increment.

---

# Historical knowledge visualization verification — 2 December 2026

**237 tests passed in 72.31 seconds**, with zero failures, skips or expected failures:

```bash
.venv/bin/python -m pytest -q --junitxml=artifacts/visualization-final.xml
```

The visualization baseline was **219 passed in 66.36 seconds** (`artifacts/visualization-baseline.xml`). The focused visualization suite passed **18 tests in 1.90 seconds** (`artifacts/visualization-focused.xml`). An intermediate complete run passed 236 tests before the additional live-trace UI regression was added. Historical redesign results follow below.

## Verified deliverables

| Area | Actual result |
|---|---|
| Native inventory | Parsed names reconcile with actual clipspy environments: **151 application + 6 isolated seed productions**, 21 application + 5 seed templates, zero deffacts constructs. All 157 productions have source filenames, exact conditions/actions and individual SVGs. |
| Parser | Balanced lexical S-expression reader preserves escaped strings/comments/nesting. A separate, real CLIPS module test exercises deffacts, AND/OR/NOT/test, nested arithmetic/assert, variable-bound modify/retract and module-qualified rule names. Malformed constructs fail explicitly; unknown constructs retain raw expressions and unresolved labels. Current repository has zero unresolved production constructs. |
| Traceability | All 240 families and 346 source records represented; 855 unique network nodes and 1,433 evidence-backed edges. Every source-to-rule edge uses the explicit executable mapping. Original evidence hash tests pass. |
| Dependencies | 160 conservative template-overlap edges, including two potential cyclic components. No static edge is labelled observed. Recorded positive fact-version support is checked against actual producer assertions and later firing bases. Legacy logs receive no fabricated assertion/dependency history. |
| Reasoning preservation | Four native CLIPS scenarios compare every result field except optional watch text with capture enabled/disabled; outcomes, facts, firings, phase snapshots, ranks and explanations are equal. All original 34 acceptance cases and the 151-production firing audit remain passing. No CLIPS production was edited. |
| Live workflow | Real CLIPS capture, event next/previous/filter navigation, unchanged consultation snapshot and invalidation after answer revision tested through Streamlit AppTest. Native abbreviated modifications merge explicitly recorded prior slots; original watch text remains visible. Multiline input/reference data cannot create fake firing events. |
| Generated evidence | Full fictional living-room brief: 2,067 candidates, 51,701 native firings, 200,567 activation additions/removals, 53,747 positive fact-version support events, zero unresolved watch records. It produces three provisional alternatives; no manufacturer evidence, physical measurements or sign-offs are invented. |
| Export validity | 157 individual rule SVGs plus overview/network/hierarchy/dependency/policy/timeline/academic SVGs parsed as XML. Generated artifact hashes and source hashes checked against `EXPORT_MANIFEST.json`. The 181 listed deliverables plus the manifest are present. |
| PDF | `pdfinfo` reports a valid, unencrypted one-page PDF 1.4, 842 × 1100 points. `pdftoppm` rendered it successfully; the overview was visually inspected. No fetched fonts or external resources. |
| Offline operation | Socket-blocked automated reasoning/rendering test passes. Standalone HTML opened directly in Chromium with HTTP(S) requests blocked; zero external requests. No dependencies added. `pip check` reports no broken requirements. |
| Repository verification | `scripts/verify_knowledge.py` passes with original counts. `compileall` passes. Family/source coverage registers remain unchanged. |

## Actual browser verification

`scripts/browser_knowledge_visualization.py` ran against installed Chromium with its own sandbox enabled. Local app served on loopback port **8521** because 8517 was occupied. Sandbox socket restrictions required reviewed local execution permission; no security controls were disabled.

Passing checks: direct offline HTML navigation; search; module, source-book and implementation-status filters; upstream/downstream and depth; zoom and drag-pan; keyboard selection; visible SVG download; all eight Streamlit tabs; demonstration trace navigation; a fresh current-consultation capture using the full pool; 390-pixel responsive layout. **Zero application JavaScript exceptions**. Downloaded SVG parsed as valid XML. The standalone page's document width was 375 at viewport 390 (scrollbar included); the app's document width was 390. Neither overflowed horizontally.

Evidence: `artifacts/browser-knowledge-visualization.json`. Actual screenshots under `artifacts/screenshots/`:

- `knowledge-network-offline.png`, `knowledge-network-mobile.png`
- `knowledge-visualizer-overview.png`, `knowledge-visualizer-mobile.png`
- `knowledge-rule-explorer.png`, `knowledge-live-trace.png`, `knowledge-coverage-audit.png`

Visual inspection checked the overview, exact IF–THEN flowchart, graph controls, readable provenance and live native counts. The full static atlases are intentionally large; focused HTML views and zoom provide the readable working interface.

## Issues found and resolved

- Initial parser regression forgot `(focus DEMO)` for its isolated module. Added the native focus operation; the test now compiles and fires real rules.
- Native CLIPS fact-watch output abbreviates unchanged slots during modification. Added versioned reconstruction from prior recorded slots, kept raw watch expressions, and tested actual tally modifications.
- The first browser harness attached to Chromium's internal toolbar target, causing aborted navigation; selecting the actual page fixed direct file loading. No file-loading workaround was used in the passing run.
- Harness corrections included counting the ranking output node separately from its five rules, waiting for the page body during navigation, and allowing scrollbar width in the no-overflow assertion.
- A real mobile graph overflow was fixed by allowing the inspector/grid to shrink. Graph arrowheads now terminate at node boundaries, and label size was increased. Independent policy cards do not imply a sequential chain between policies.
- Added a typed phase-count chart and a separate firing-order timeline; clamped event selection when a filter reduces the event count. Both the live UI regression and actual browser replay pass.

## Analysis limits

Zero unresolved constructs in the current source is not a claim to implement every CLIPS language feature. Indirect/dynamic side effects are preserved and flagged when encountered. Static edges do not solve slot compatibility, phase reachability or causal necessity. Observed edges establish positive fact-version consumption only; negative/test-condition support is unavailable. Existing 100-entry phase agenda snapshots remain limited; optional native activation event logs are complete. Source-page and professional validation remain pending. No source coverage was upgraded by building the visualizer.

---

# Historical UI redesign verification report — 2 December 2026

## Final result

**219 passed in 69.03 seconds, zero failures, skips or expected failures.**

```bash
.venv/bin/python -m pytest -q --junitxml=artifacts/ui-redesign-final.xml
```

The redesign baseline was **186 passed in 43.64 seconds** (`artifacts/ui-redesign-baseline.xml`). The earlier build/continuation report is preserved in [TEST_REPORT_BASELINE.md](TEST_REPORT_BASELINE.md). The final XML above supersedes earlier test totals for the current implementation. No new dependencies were installed during the redesign; Python 3.11.18, clipspy 1.0.6, Streamlit 1.68.0 and pytest 9.2.0 remain pinned.

## Executed checks

| Area | Observed result / evidence |
|---|---|
| Native CLIPS compilation and firing | **151/151** application productions fired; no missing names in `artifacts/production-coverage.json`. Original seed still compiles/fires separately. |
| Original acceptance cases | All **34** retained and passed in `tests/test_acceptance.py`; no original scenario or evidence source changed. |
| Existing behaviour | Original engine, hard-gate ranking, colour arithmetic, state/revision, samples, report/provenance and UI tests pass. UI selectors were updated to the new Start button wording. |
| New realistic briefs | **10/10** cases in `test_realistic_consultations.py`: small/dim living room, wet/glossy unsuitable bathroom, restful bedroom/strong daylight, timber/terracotta, dim luxury, opposite spatial goals, missing evidence, revision, competing agenda activations, all 2,067 rejected. |
| Evidence and UI contract | **19** tests in `test_ui_contract.py`: pending/skipped/not-applicable unknowns, CLIPS gap context, critical inquiry flag, invalid verification labels, save roundtrip, preference versus hard gate, exploration rejection/no borrowed reviews/no mutation, retained lock, five SVG templates and actual trace/phase totals. |
| Streamlit components | **7/7** AppTests: start/skip/back/revise/reset, all pages, actual sample form, draft cards, explicit pending evidence, question page with existing reviews, library navigation/search and every collection. |
| Preservation | `test_original_evidence_intact` verifies all original evidence hashes, including source registry/records, family/policy/palette data and acceptance inputs. |
| Coverage audit | `scripts/audit_coverage.py`: 7 partial families, 49 advisory, 184 unimplemented; 59 linked branches, 287 deferred; zero fully implemented families. All 20 policies have scoped mappings. |
| Structural knowledge verification | `scripts/verify_knowledge.py`: PASS — 346 source IDs, 240 families, 20 policies, 348 palettes, 1,032 swatches, 26 moods, three regional profiles, 82 original fields, 34 original proposed cases. |
| Dependency integrity | `.venv/bin/python -m pip check`: no broken requirements. Pip's unwritable global-cache warning merely disabled caching; nothing installed system-wide. |
| Syntax | `.venv/bin/python -m compileall -q app app.py cli.py scripts`: exit 0. |
| Offline inference | Existing socket-blocking regression passes; no runtime LLM, model, API or cloud service introduced. Local browser testing uses loopback only. |
| Reproducible demos | All three `scripts/run_demo.py` cases re-executed with 151 compiled rules. Actual results retained in `artifacts/demo-results.json` / `demo-output.txt`; local versioned demo saves generated. |

The nine new productions are seven essential-input evidence projections, one contextual preference question and one optional preference criterion. Each has an explicit engineering/policy mapping and executable tests. They **do not increase source-family completion**. Python's visual-exploration adapter only validates/enumerates a schedule and invokes CLIPS; it does not independently rank or approve a colour change.

## Browser verification and actual screenshots

A real installed Chromium headless browser exercised the app at `http://127.0.0.1:8517` through local CDP. Browser startup and loopback testing required reviewed execution outside the workspace network sandbox; the browser's own sandbox remained enabled. No security controls were disabled. `scripts/browser_redesign.py` expects this app and a local Chromium debug endpoint on port 9222; it is development tooling, not application inference.

Passing flow: Dashboard → Start → illustrated Bathroom card → explicit professional-assessment-pending evidence → skip/back/reset → five living-room inputs → three CLIPS recommendations → interactive HEX swatch → View this room → all five room templates → reasoning overview/native agenda → source library/palette catalogue → 390-pixel layout. No application JavaScript exceptions were observed in the passing run. At width 390, document width was 390 and main scroll width 380; no horizontal document overflow. This is desktop browser testing plus responsive emulation, not certification across mobile devices or assistive technologies.

Actual PNG captures are in **artifacts/screenshots/**:

- `dashboard.png`
- `room-analysis.png`
- `colour-recommendations.png`
- `room-visualization.png`
- `expert-explanations.png`
- `knowledge-explorer.png`
- Additional `dynamic-safety-question.png`, `clips-agenda.png`, `palette-library.png`, `mobile-knowledge.png`

Evidence summary: `artifacts/browser-redesign.json`. Visual review checked question cards, three actual alternatives, surface comparison, explanation counts, knowledge coverage and narrow layout. Caption contrast and top spacing were improved following inspection. The screenshots contain actual rendered app data; no mock recommendation or invented sample approval was inserted.

## Failures and corrections during this iteration

- The first evidence contract test named a non-existent `exclusion-known` production; corrected to the actual `exclusion-check`. Its rejection, unknown sample criteria and no-session-mutation assertions already passed.
- The first timber/terracotta case incorrectly expected a source branch for policy-only `material-led-theme`. Corrected the test to its actual policy trace and documented that limitation; no evidence was fabricated to satisfy the test.
- A native compile check initially found an extra closing parenthesis in the newly authored preference production; corrected before the passing compile/inference suites. An ad-hoc temporary clipspy environment inspection also exited abnormally; retaining the environment while inspecting rule objects resolved that diagnostic usage issue.
- Question-only UI inference previously passed saved candidate reviews to an empty pool. It now omits candidate review facts for that inquiry run; full evaluation retains them. A new AppTest covers returning from reviews to questions.
- Browser harness initially assumed icon buttons had plain inner text and clicked Continue before Streamlit finished a card callback. Corrected selectors/waits. These were harness failures, not discarded application assertions. A later screenshot refresh found the browser and preview server had exited; both were restarted. The full workflow passed again after the final CSS adjustments, preserving browser sandboxing. Final health was `ok`; the test browser was then closed.
- Initial screenshots revealed top content under the Streamlit header and low-contrast help text. Adjusted responsive top padding and explicit caption colour, then refreshed real browser captures.

Earlier XML files preserve intermediate failures where captured. Software tests demonstrate implemented behaviour; they do not prove the truth of a heuristic, authenticate product documentation, independently revalidate source pages, or establish professional safety/compliance.

## Remaining limitations

The [18-point lecturer audit](LECTURER_COMPLIANCE_AUDIT.md) qualifies numerical assurance, shell demonstration format and deferred coverage. Forward chaining is implemented; backward chaining and calibrated probabilities are absent. Professional/source-page review is pending. There is no comprehensive local product/code database or independent wall/zone model. The five SVG rooms share one wall role and conceptual geometry. Optional room shape is brief information only. Visual experiments are evaluated/exportable separately, not silently promoted into the shortlist or saved as an adopted specification. These limits remain visible in the UI and documentation.
