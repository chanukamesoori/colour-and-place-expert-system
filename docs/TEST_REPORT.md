# Verification report — 3 December 2026 reasoning upgrade

**Full regression: 278 passed in 118.84 seconds**, zero failures, errors or skips. The 34 original acceptance scenarios pass. Actual native witnesses execute **219/219 application productions**, with no missing productions; six seed productions compile and execute separately. This verifies software behavior, not professional design suitability.

| Check | Actual command / evidence | Result |
|---|---|---|
| Before-change regression | `.venv/bin/python -m pytest -q --junitxml=artifacts/upgrade/baseline/regression.xml` (copied from the original temporary output) | 250 passed in 73.17 s |
| First integration run | `artifacts/upgrade/regression.xml` | 271 passed, four failures; corrected as documented below |
| New native repairs and chains | `.venv/bin/python -m pytest -q tests/test_upgrade.py` | 28 passed in 10.41 s |
| Final entire suite | `.venv/bin/python -m pytest -q --junitxml=artifacts/upgrade/regression-final.xml` | 278 passed in 118.84 s |
| Presentation export recheck | `.venv/bin/python -m pytest -q tests/test_knowledge_visualization.py -k 'generated_artifacts or graph or overview'` | 2 passed, 16 deselected in 0.91 s |
| Original knowledge integrity | `python3.11 scripts/verify_knowledge.py` and source-hash regression | 346 records, 240 families, 348 palettes, 1,032 swatches, 26 moods, three regional profiles, 20 policies, 34 original cases |
| Dependencies | `.venv/bin/python -m pip check` | No broken requirements; no dependency changes |
| Current full-pool comparisons | `.venv/bin/python artifacts/upgrade/compare.py final` | 16 identical-input runs, 7.623–10.469 s inference |
| Isolated tally parity | `artifacts/upgrade/tally-parity.json` and preserved raw runs | 16/16 unchanged-pool semantic comparisons pass |
| Family implementation audit | `.venv/bin/python scripts/audit_family_implementation.py` | All 240 families; exact rule/source/test mappings and deferred branches |
| Visual exports | `.venv/bin/python scripts/generate_knowledge_visualization.py` | 225 flowcharts, 253 manifest-listed files plus manifest; 209,026 native demo firings, zero unresolved native records |
| PDF/SVG | `pdfinfo`, `pdftoppm`; SVG XML parsing in suite | Valid one-page PDF, rendered/inspected; all SVGs parse |
| Visualizer browser rerun | `.venv/bin/python artifacts/upgrade/browser_visualizer.py` → `browser-knowledge-visualization.json` | PASS: 960-node offline graph, all eight tabs, recorded playback, fresh full-pool native capture, 390 px layout; zero HTTP(S) requests in offline test and no observed JS errors |
| Main browser workflow | `artifacts/upgrade/browser_audit.py` → `browser-redesign.json` | Main pages, actual recommendations, skip/back/reset, native agenda, 390 px layout; no observed JS errors |

## What the regressions establish

Tests run actual CLIPS environments. They cover exclusive assurance and transitions; canonical priorities; missing mandatory criteria; duplicate criterion merging and origin retention; hard-failure dominance; review history across mood/material/restore; product verification reassessment; legacy save migration; CLI subprocess resume; retained-surface enforcement on custom proposals; previously omitted grounded permutations; source-order-independent candidate identity; the 36-proposal bound; low-light and task multi-step chaining; task ranking; opposite width/depth objectives; neutral/unknown boundaries; staged questions; inference-time report provenance; actual versus potential graph dependencies; and every new production firing.

The original suite continues to cover question selection, evidence validation, acceptance policies, source integrity, CIEDE2000 arithmetic, isolation/revision, duplicate alternatives, native salience/agenda, explanation references, visual exports and Streamlit flows. Synthetic native fact injection is used to test integrity paths that normal application production prevents; it is not presented as real physical evidence.

## Failures investigated rather than hidden

The first integration run found four failures: stale generated hashes, a positional widget lookup after adding network modes, an old exact candidate-count assertion, and a custom fixture whose colours violated the retained accent. The last case now verifies that CLIPS rejects the violating pool and selects only from anchored proposals. The review workflow test that previously expected silent review deletion was changed to assert the repaired persistence contract. No original acceptance specification was relaxed.

Crosswalk authoring caught a guessed unsupported source ID with its membership assertion; the mapping was corrected before registration. A temporary authoring script dropped its native environment before iterating rules and crashed; retaining the environment reference corrected the harness. These are disclosed authoring failures, not application test passes.

The first visualizer browser attempt ended before playback completed and the preview had stopped. Main browser evidence was retained. The separate harness owned preview/browser lifetime and passed the full follow-up check in 25.82 seconds; actual evidence is in `artifacts/upgrade/browser-knowledge-visualization.json`. No browser sandbox or system security setting was disabled.

## Limits

One timing observation per brief is not a repeated benchmark or service guarantee. The final candidate pool differs from baseline; only the isolated tally experiment supports an equivalent-workload speed claim. Normal phase agendas have a 100-entry snapshot limit; the detailed demonstration separately retains all native activation/fact events. No field measurements, calibrated probabilities, independently rated optimum, professional validation or lecturer approval were supplied.

Final visual inspection: recommendation cards and the full native trace page render correctly; the overview PDF was rendered and inspected. Corrected the overview/conflict captions to include the completeness phase and functional ranking tier, then rechecked the export manifest. `compileall` completed with exit 0.
