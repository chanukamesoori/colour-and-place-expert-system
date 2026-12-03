# Assignment compliance audit — design stage

For the current 3 December 2026 implementation, see [FINAL_EXPERT_SYSTEM_AUDIT.md](FINAL_EXPERT_SYSTEM_AUDIT.md): 219 native application productions and current passing-test evidence in TEST_REPORT.md and explicit remaining qualifications. The design-stage and 2 December records below are historical evidence.

Source: exact included IT 3610 - Expert Systems-2026(1).pdf. PDF page numbers (1-based) below. Assignment page 74 requires search several shells, download a shell, study development, build a locally relevant ES, demonstrate essential ES characteristics. Page 74 does not prescribe a particular shell or exact rule count. Page 61–70 features are the primary acceptance criteria. No grades promised.

| Slide | Requirement | Implementation evidence to produce | Design status |
|---|---|---|---|
| 74 | Investigate several ES shells | SHELL_STUDY.md (CLIPS, Jess, Flex; differences, install evidence) | planned |
| 74, shell section | Download and study a shell | Actual standalone CLIPS or clipspy installation + native CLIPS demo; use official download | planned |
| 74 | Local application | tropical daylight, Sri Lankan materials, regional precedents, LKR, local designers; 3 demo cases | aligned |
| 56–60 | Separate domain and problem-solving knowledge | knowledge JSON vs CLIPS control modules | aligned |
| 61 | ES dominates asking questions | dynamic question facts, why question, skips | planned |
| 61,70 | Incomplete information | explicit unknown; ask/assume cautiously/defer | planned |
| 61,62 | Alternatives and recommendations | distinct eligible/provisional choices, explain ranking | planned |
| 62 | Certainty/assurance | ordinal assurance, coverage and reasons distinct from fit; no invented probability | planned; confirm format with lecturer |
| 62 | Heuristics/experience | source and explicitly labelled design heuristics; expert feedback form | aligned; human validation pending |
| 62,68–70 | Explanation | actual matched facts and rule trace, why/why-not | planned |
| 68–70,76 | Conflict set and resolution | native agenda before firing, salience and execution order; separate design conflict policies | planned |
| 75 | UI, inference engine, knowledge base | Streamlit/CLI, CLIPS, structured rules/facts | aligned |
| 74 | Demonstration | actual end-to-end runs with changed input and incomplete input | planned |

Additional KADS diagrams (domain/inference/task/strategy) and propose-verify-critique-modify are useful lecture-aligned documentation, not stated page-74 deliverables. CLIPS official overview: https://www.clipsrules.net/ ; docs https://www.clipsrules.net/Documentation.html ; downloads https://www.clipsrules.net/Downloads.html ; clipspy https://clipspy.readthedocs.io/en/stable/ and https://pypi.org/project/clipspy/ (1.0.6 includes Windows CPython 3.11 wheel). Jess is a Java rule engine/shell (https://www.csie.ntu.edu.tw/~sylee/courses/jess/docs/intro.html); Flex is a named shell in lecture; current acquisition/licensing not verified, Codex should research availability and avoid claiming installation. CLIPS recommended because native explicit production rules, agenda, facts and accessible Python integration. Confirm lecturer acceptance if needed. Current project status is a specification, not an implemented demonstration.

## Implemented prototype evidence — 2026-12-02

The design-stage table above is retained as historical planning context. Current implementation evidence follows; it supersedes its "planned" execution statuses, not the original lecture wording.

| Requirement | Actual implementation / test evidence | Qualification |
|---|---|---|
| Domain and problem-solving knowledge separated | `clips/` domain productions versus `ranking.clp`, `elicitation.clp`; `docs/DESIGN.md` | Source prose is not executed |
| Knowledge representation and inference | `templates.clp`, typed adapter, `app/engine.py`; `test_rule_map`, production-firing audit | Single-room scoped representation |
| Expert-led questioning | `elicitation.clp`, `test_rules.py`, Streamlit start/skip/back tests | One contextual question at a time; optional editor available |
| Incomplete information | Explicit unknown/skipped facts; T06, T10, T13, T31, T33 | Unknown never counts as false or satisfied |
| Alternatives | CLIPS tournament over all palette arrangements; T20, T21, T30; full catalogue test | Up to three feasible parent palettes; fewer honestly |
| Assurance | CLIPS assurance facts and criterion coverage | Ordinal, not probability; lecturer format confirmation pending |
| Heuristic reasoning | Explicit authored digital predicates, source/policy mapping and parameter record | Source-page/professional validation pending |
| Explainability | Real criterion facts, source references, native trace, Why/Why not; T16, T29 | Intermediate tally history is not reconstructed |
| Conflict set and resolution | `env.activations()` and `watch rules`; T28; C01–C20 mapping | Agenda salience separate from hard gates and ranking |
| User interface | Dashboard, consultation, recommendations, SVG comparison, explanation, explorer and exports | AppTest and browser execution documented in TEST_REPORT |
| Sri Lankan relevance | Tropical daylight inquiry, retained timber/terracotta, courtyard context; T11, T18 | Regional precedents are illustrative; no local-code compliance claim |
| Shell comparison/download/study | `SHELL_STUDY.md`, installed clipspy and native CLIPS execution | Jess/Flex not installed; no standalone CLIPS GUI installation claimed |
| Demonstration | `scripts/run_demo.py`, actual outputs, `DEMO_SCRIPT.md` | Fictional briefs clearly labelled; no invented measurements |

Coverage remains partial: 7 families partially implemented, 49 advisory-only, 184 not implemented. All 240 family and 346 branch statuses are visible in the generated registers. Passing software tests is not a professional review or a promised grade.


## UI redesign audit

See [LECTURER_COMPLIANCE_AUDIT.md](LECTURER_COMPLIANCE_AUDIT.md) for the current 18-point behavioural assessment against the supplied slide pages and [LECTURER_DEMO_GUIDE.md](LECTURER_DEMO_GUIDE.md) for the reproducible eight-minute demonstration. The current suite passes 219 tests and exercises all 151 productions. Backward chaining is absent; numerical probability is not claimed; lecturer acceptance of ordinal assurance remains qualified.
