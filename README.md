# Colour & Place — Interior Colour Selection Expert System

A working offline Streamlit and CLI prototype for single-room interior colour selection in Sri Lanka. Native CLIPS productions choose contextual questions, evaluate constraints, reject unsuitable candidates, rank alternatives and produce explanations. Python handles typed data, colour arithmetic, orchestration and presentation.

The original 346 source records, 240 families, 348 scanned palettes, 26 mood profiles, 20 policies and 34 acceptance specifications remain intact. There are now **219 compiled application productions**, including **79 advisory rules**; all are exercised by the production-firing audit. The latest increment repairs assurance and evidence persistence, adds native context/requirement/strategy chains, enforces essential and retained-surface requirements, introduces functional-task ranking, and expands bounded role proposals to 6,531 default schedules. This is partial knowledge implementation, not professional validation.


## 🎬 Project Demonstration

Watch the Colour & Place Expert System demonstration.

[▶️ Watch Demo Video](https://youtu.be/Z1DUnokLNhA)

## Run locally (Python 3.11)

```bash
python3.11 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m streamlit run app.py
```

Open the local URL printed by Streamlit. If port 8501 is occupied, use `--server.port 8517`. Dependency installation needs package access; the installed application and inference run offline. No LLM, model, external API or cloud service is used at runtime. Streamlit usage telemetry is disabled in `.streamlit/config.toml`.

On Windows use `py -3.11 -m venv .venv`, then `.venv\Scripts\python.exe` in place of `.venv/bin/python`. Exact dependency versions are pinned; the executed installation/tests were on Linux with Python 3.11.18. Windows installation has not been tested.

## Use the application

- **Dashboard**: Colour & Place studio landing page, illustrated room, catalogue inspiration, start/open saved consultation and actual repository counts.
- **Room Analysis**: illustrated choices, eight visual stages, persistent brief, CLIPS-selected questions, explicit unknown/skip, back navigation, optional measurements, answer editing and local save/restore.
- **Colour Recommendations**: up to three distinct alternatives, HEX surface schedules, origin/adaptation records, advantages, limitations, relevant finish/light guidance and real explanations.
- **Room Visualization**: five SVG room templates, surface inspection, side-by-side comparison, downloads and separately CLIPS-evaluated colour experiments; digital CIEDE2000 comparison. Not a physical lighting simulation.
- **Expert Explanation**: why/why not, conflicting requirements, missing evidence, source references, actual CLIPS agenda/firing trace, candidate/scene physical sample records and JSON/HTML export.
- **Knowledge Explorer**: searchable source books, category/coverage/module filters, production rules, policies, paginated palette catalogue and mood/regional profiles.
- **Knowledge Base Visualizer**: eight tabs for the complete source/rule network, hierarchy, exact IF–THEN flowcharts, potential and observed dependencies, policies, native event playback and coverage audit. Use **Live Inference Trace → Capture current consultation trace** to record the current answers and full candidate pool without changing the consultation. Changing answers invalidates that capture.

Mandatory unknown checks keep concepts provisional. A known essential failure rejects regardless of styling fit. Evidence coverage is a completeness measure, never confidence or probability. No product safety, emotional outcome or professional compliance is certified.

## CLI and verification

```bash
.venv/bin/python cli.py --interactive
.venv/bin/python cli.py --answers consultation-answers.json --report report.json --trace trace.txt
.venv/bin/python scripts/verify_knowledge.py
.venv/bin/python scripts/audit_coverage.py
.venv/bin/python scripts/run_demo.py
.venv/bin/python -m pytest -q --junitxml=artifacts/upgrade/regression-final.xml
.venv/bin/python -m pip check
```

The demonstration briefs are fictional and labelled; they do not invent measured or manufacturer evidence. Tests exercise actual CLIPS environments, all 34 supplied scenarios, all compiled productions, colour arithmetic, consultation state, immutable retained surfaces, explanation provenance, SVG output and the Streamlit interface. Sixteen identical-input briefs compare recorded baseline and final recommendations. A separate unchanged-pool tally experiment preserves semantic outcomes in all sixteen cases. Actual execution results and browser evidence are recorded in [docs/TEST_REPORT.md](docs/TEST_REPORT.md).

## Offline knowledge visualization

Open [COMPLETE_RULE_NETWORK.html](docs/knowledge_visualization/COMPLETE_RULE_NETWORK.html) directly in a browser, or choose **Knowledge Base Visualizer** in Streamlit. Search rules, filter modules/books/statuses, inspect source evidence, zoom/pan and follow upstream/downstream links. The initial view shows a focused neighborhood; choose **All filtered nodes** for the complete subset. No CDN, external font, service or added package is required.

The inventory contains **219 application productions plus six isolated seed productions**, with **225 individual SVG flowcharts**. All 240 families, 346 source records and 20 policies remain traceable. Source coverage remains partial: 82/240 families (34.17%) have partial/advisory mappings; 93/346 source branches (26.88%) have explicit executable links; zero families are fully implemented. Visualizing a source record does not make it executable.

Exports are in [docs/knowledge_visualization](docs/knowledge_visualization/): overview SVG/PDF, complete HTML/SVG network, hierarchy, directed dependency graphs, conflict map, CSV inventory, coverage report, individual rule flowcharts and an academic walkthrough. Start with the [visual report](docs/knowledge_visualization/KNOWLEDGE_BASE_VISUAL_REPORT.md) or [lecturer walkthrough](docs/knowledge_visualization/ACADEMIC_PRESENTATION.md).

```bash
.venv/bin/python scripts/generate_knowledge_visualization.py
.venv/bin/python -m pytest -q tests/test_knowledge_visualization.py
```

Regeneration checks the inventory against actual CLIPS environments and runs the full candidate pool for a clearly labelled fictional demonstration. Its 209,026 native firings, activation changes and fact versions are retained in the example exports; large JSON files use lossless `.json.gz` compression. The live page offers an equivalent capture for your current consultation. Static template dependencies are only potential interactions. Observed links require a recorded fact version produced and later used by actual firings; negative/test conditions do not supply positive fact-support evidence. Detailed watches are optional and preserve inference outcomes.

Actual screenshots of all six redesigned pages and a narrow layout are under [artifacts/screenshots](artifacts/screenshots). The browser workflow and visual inspection are documented in the test report.

## Knowledge coverage and limits

The audit records **18 partially implemented families, 62 advisory-only families and 160 not implemented families**. At branch level, **86 are linked to partial/advisory implementations and 260 are deferred**. No family is claimed fully implemented. All 20 policies have scoped guard/inquiry/advisory mappings; that does not implement every associated source branch. The 160 unimplemented families include 48 retained as background and 112 deferred for representation, evidence or validation needs.

All catalogue palettes participate in finite role enumeration (6,531 default arrangements, including three generated neutrals). Automated mood comparison covers five named atmospheres; all 26 source profiles remain browsable. Single-room and shared-wall-role geometry, product-catalogue absence, source verification and unverified physical sample evidence are documented in [docs/LIMITATIONS.md](docs/LIMITATIONS.md).

## Documentation

- [Knowledge implementation report and before/after comparisons](docs/KNOWLEDGE_IMPLEMENTATION_REPORT.md)
- [Complete 240-family disposition audit](docs/KNOWLEDGE_COMPLETION_AUDIT.md)
- [Final expert-system and lecturer audit](docs/FINAL_EXPERT_SYSTEM_AUDIT.md)
- [User manual](docs/USER_MANUAL.md)
- [Architecture and inference design](docs/DESIGN.md)
- [Eight-minute lecturer demonstration guide](docs/LECTURER_DEMO_GUIDE.md)
- [18-point behavioural compliance audit](docs/LECTURER_COMPLIANCE_AUDIT.md)
- [Lecturer requirement matrix](docs/LECTURER_REQUIREMENTS.md)
- [Shell study and installation evidence](docs/SHELL_STUDY.md)
- [Actual test report](docs/TEST_REPORT.md)
- [Blank professional review form](docs/REVIEW_FORM.md)
- [Milestones, commands and remaining work](PROGRESS.md)

The original source registry and source records are read-only evidence. New authored productions are under `clips/`; rule, policy, family and branch mappings are under `knowledge/`. Their presence is traceability, not certification. Source evidence hashes are preserved in `artifacts/evidence_sha256.json` and checked by tests. Do not distribute uploaded source material without permission.

## Current implementation evidence

Start with [the final audit](docs/FINAL_EXPERT_SYSTEM_AUDIT.md), [correctness repairs](docs/CORRECTNESS_REPAIR_REPORT.md), [before/after recommendations](docs/BEFORE_AFTER_RECOMMENDATIONS.md), [performance comparison](docs/PERFORMANCE_COMPARISON.md), and [remaining limitations](docs/REMAINING_LIMITATIONS.md). The [all-family audit](docs/KNOWLEDGE_FAMILY_IMPLEMENTATION_AUDIT.md) accounts for all 240 families: 30 partial, 52 advisory-only, 158 unimplemented; zero fully implemented. Tests and native traces establish software behavior, not professional suitability.

Consultation saves use schema 1.2 and migrate version 1.1 review identities. Unrelated preference edits preserve sample reviews; changed colour/material/light context requires reassessment while retaining history. Inference reports retain the source bundle and hashes used by that run. Work-stage controls and retained-surface scope reduce selected technical/irrelevant questions; unresolved mandatory checks remain explicit.

The visualizer now includes Source provenance and Domain reasoning chain modes, compatible-slot/phase potential dependencies, and actual consultation conflict outcomes. Open the standalone [source graph](docs/knowledge_visualization/SOURCE_PROVENANCE_GRAPH.html) or [domain graph](docs/knowledge_visualization/DOMAIN_KNOWLEDGE_GRAPH.html) offline. Detailed native captures can be large; they remain opt-in.
