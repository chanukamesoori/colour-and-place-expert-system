# Test report — 2026-12-02

## Final automated result

**186 passed in 47.01 seconds; zero failures, skips or expected failures.**

Executed in the project-local Python 3.11.18 virtual environment:

```bash
.venv/bin/python -m pytest -q --junitxml=artifacts/final-tests.xml
```

Evidence: `artifacts/final-tests.xml`. This verifies the implementation, not domain correctness, source-page accuracy, product safety or professional compliance.

## Baseline and reproducibility

The supplied checkout contained a build kit, six illustrative seed rules and 34 proposed acceptance specifications, but no application modules or executable pytest tests. The request's checkpoint of 162 productions and 167 passing tests was absent.

`python3.11 -m pytest -q` initially failed because pytest was not installed. The original structural checker passed. A project-local venv was created and clipspy 1.0.6, Streamlit 1.68.0 and pytest 9.2.0 installed. `requirements.txt` pins the entire resolved environment. No system dependencies were installed.

## Executed verification

| Check | Result and evidence |
|---|---|
| Original data structure | `python3.11 scripts/verify_knowledge.py`: PASS; 346 source records, 240 families, 20 policies, 348 palettes, 1,032 swatches, 26 moods, three regional profiles, 82 original fields, 34 original scenarios |
| Original evidence preservation | SHA-256 regression test matches `artifacts/evidence_sha256.json`, including source registry/records, master rules, policies, palette library and original acceptance JSON |
| CLIPS compile | All 142 application productions compile; original seed compiles and fires separately |
| Actual production firing coverage | `test_all_productions_execute`: 142/142 fired across explicit synthetic contexts; `artifacts/production-coverage.json` reports no missing production |
| Original acceptance scenarios | T01–T34 in `tests/test_acceptance.py`, all executed and passed; original scenario JSON remains unchanged as historical specifications |
| Inquiry and advice | 93 explicit production witnesses; actual CLIPS firing asserted, not fixture outputs |
| Hard gates and rankings | Known failure dominates fit; unknown is provisional; eligible beats a better aesthetic score; one survivor returns one; all fail returns none; duplicate parent/schedule suppression |
| Provenance and uncertainty | Source-family links checked; duplicate support sources do not add criterion votes; question reasons and actual rejection criteria; evidence coverage separate from assurance |
| Physical sample workflow | Candidate/scene-specific acceptance or rejection, review replacement, automatic invalidation on brief revision/back/reset, versioned snapshot restore, reference validation and actual AppTest form submission/clear |
| Scoped state | Session isolation, deterministic trace semantics, revision removal of obsolete advice, undo/reset/restore, submitted unknown not repeated, fact-contract identifiers |
| Retained colours | Immutable anchors in generated schedules; all-scope exclusion conflict rejects instead of recolouring |
| Colour arithmetic | Five published CIEDE2000 pairs, symmetry, identical-colour result, D65 black/white endpoints, illuminance ratio guards |
| Hue exclusions | Primary digital swatch categories and uncertain hue boundaries exercise actual CLIPS classification; near-boundary exclusion stays unknown |
| Daylight | Matched diffuse conditions distinguish DF from ratio; depth screening requires single-sided layout |
| Input validation | Finite numeric ranges, invalid HEX, enum/code injection strings, unsupported keys, evidence-reference requirements and invalid duplicate reviews |
| SVG and HTML | Required surfaces/windows/furniture, retained fill, conceptual/accessibility labels, escaped content and invalid-colour rejection |
| Streamlit AppTest | Dashboard/start, real answer submission, dynamic bathroom inquiry, skip/back/reset, validation error, recommendations, comparison, explanations and explorer views |
| Offline inference | Regression blocks socket connect/create_connection during a real CLIPS consultation; no runtime network call occurs |
| Dependency integrity | `.venv/bin/python -m pip check`: no broken requirements |
| Python compilation | `.venv/bin/python -m compileall -q app app.py cli.py scripts`: exit 0 |
| CLI | `cli.py --report artifacts/empty-consultation.json --trace artifacts/empty-native-trace.txt`: 142 compiled rules, 35,141 actual firings, 2,067 candidates; asks room type and selects no concept for empty brief |
| Demonstrations | `scripts/run_demo.py` executed all three fictional briefs; actual outputs in `artifacts/demo-results.json` and `artifacts/demo-output.txt` |

The 93 inquiry/advice witnesses and the complete production audit are complementary: the latter also exercises candidate evaluation, classification, control, selection and assurance rules. Tests containing synthetic manufacturer/sample evidence clearly label it synthetic; it is never injected into the application or demonstration briefs.

## Real browser evidence

An installed Chromium headless browser was launched with its own sandbox intact. The default snap Chromium failed its AppArmor check; the cached binary initially hit the workspace sandbox's startup restriction, then launched successfully through a reviewed action. No `--no-sandbox` option or security-control change was used.

Streamlit's default port 8501 was already occupied, so the local test server used `127.0.0.1:8517`. The browser harness used localhost CDP and actual rendered controls, not Streamlit AppTest. It exercised Dashboard → Start → bathroom → priority safety inquiry → skip → back → reset → living-room answers → recommendations → comparison → explanations → physical sample form → explorer. No application JavaScript errors were observed. The first harness attempts had navigation/selector errors in the harness itself; these were corrected before the passing run.

Evidence: `artifacts/browser-smoke.json`, `scripts/browser_smoke.py`, and actual screenshots `dashboard.png`, `room-analysis.png`, `dynamic-safety-question.png`, `recommendations.png`, `comparison.png`, `explanation.png`, `knowledge-explorer.png`, `mobile-knowledge.png`, `sample-review.png`. The 390-pixel screenshot is a layout capture, not a complete mobile-device/accessibility certification. Screenshot review checked legibility and the schematic surface previews.

The browser harness assumes the local app on port 8517 and an already-started local Chromium debugging endpoint on port 9222. It is development tooling, not part of runtime inference; it makes no external service calls.

## Failures found and corrected

- Initial dependency installation could not resolve PyPI inside the workspace sandbox; reviewed project-local installation succeeded.
- The first UI test assumed slip would be asked before moisture suitability. CLIPS correctly selected the lexical winner of equal priority. The test now follows the actual selected safety question. Initial UI run: 10 passed, one failed; corrected UI retest: two passed.
- Production firing audit exposed unexercised red/blue categories. Review corrected the authored Lab hue sectors and added pure-swatch and 3° boundary-uncertainty regressions. Subsequent audit fired every compiled production.
- Tightened the source-specific deep-room rule to require single-sided layout. Removed two overbroad source-branch links rather than claiming unsupported branch implementation.
- Browser follow-up exposed stale unsubmitted widget selections after reset. Added fresh form revisions for reset/back/edit/save and a visible-control regression test. The complete browser workflow then passed again, including the new physical sample form.
- Added explicit consultation identifiers and scoped fields to exported inference inputs, with a fact-contract regression.

Historical XML artifacts retain earlier failures transparently. `final-tests.xml` is the final automated result.

## Demonstration outcomes actually observed

| Fictional brief | Actual selected IDs / result |
|---|---|
| Courtyard with retained timber floor | `B03-P003-V1-0008`, `B03-P004-V2-0014`, `B03-P005-V1-0016`; all concepts provisional |
| Dim office, luxury, reflected glare, higher goal | `B03-P003-V1-0009`, `B03-P007-V1-0025`, `B03-P008-V2-0031`; all concepts provisional |
| Wet-floor slip reported unsuitable | No selected candidate; all 2,067 schedules rejected |

No measured lux, manufacturer approval or expert review was invented for these demonstrations.

## Outstanding work and interpretation

Coverage remains 7 partially implemented families, 49 advisory-only, 184 not implemented; 59 branches have partial/advisory links and 287 are deferred. No fully implemented-family claim. All 20 policies have scoped production mappings, not exhaustive coverage of all associated knowledge. Registers expose every ID.

Professional/source-page review, broader mood mappings, independent side/end walls and zones, richer product-specific candidate evidence, broader appearance science and current local-code verification remain deferred. See LIMITATIONS.md and the blank REVIEW_FORM.md. A full source-family implementation or professional validation is not established by this test report.
