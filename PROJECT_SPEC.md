# Interior Colour Selection Expert System — implementation specification v1.2

## Objective and scope
Assist Sri Lankan interior designers with reasoned, alternative colour and finish schemes for a single living room, bedroom, dining room, kitchen, bathroom, home office or small office. Other room types are concept-only until extended. Regional examples: courtyard house, natural tropical modernism and selective expressive accents; local daylight, retained timber/terracotta, actual lighting, humidity and maintenance. Regional palettes are examples, not universal local taste. Never certify safety or building compliance. Initial English interface, metric units and LKR where user-supplied. No CAD/BIM, accurate spectral rendering or product shopping required.

## Source of truth
12 sources, 346 source records, 240 candidate families, 348 scanned Wada palettes, 26 mood profiles, 3 precedent-derived regional profiles. Original branch wording and page references preserved. `knowledge/master_rules.json` maps every family to its conflict policies; `knowledge/conflict_policies.json` supersedes conflicting implementation interpretations. `fact_contract.json` supplies scoped working-memory semantics. `rule_implementation_register.csv` is a tracking seed, not compiled rules. `historical_master_v1_1.md` is for reference only. Source pages have not all been rechecked; no human expert validation yet. Source numbers and reference conventions must not be silently changed.

## Deliverable tree (files named here that are not present must be built)
```
InteriorColour_Codex/
  AGENTS.md                  # existing permanent instructions
  README.md                  # existing quick start, update after build
  CODEX_PROMPT.md             # existing execution prompt
  PROJECT_SPEC.md             # existing specification
  PROGRESS.md                 # update every milestone
  requirements.txt            # create + pin resolved versions
  app.py                      # Streamlit entry point
  cli.py                      # terminal consultation and native trace export
  app/
    __init__.py
    engine.py                 # isolated CLIPS environment, actual agenda/trace
    facts.py                  # schema validation, fact assertion, no eval
    colour_math.py            # deterministic sRGB/Lab/CIEDE2000 and metrics
    candidates.py             # enumerate data-only assignments, no expert choices
    consultation.py           # state, phase orchestration, fresh recomputation
    views.py                  # UI layout and SVG rendering
    report.py                 # export JSON/HTML consultation with provenance
  clips/
    seed.clp                  # existing untested example only; replace with real modules
    templates.clp
    elicitation.clp
    geometry.clp
    lighting.clp
    daylight.clp
    composition.clp
    mood_theme.clp
    materials.clp
    accessibility.clp
    colour_context.clp
    candidate_generation.clp
    conflict_resolution.clp
    ranking.clp
    explanations.clp
  knowledge/                  # existing data and all original rule records
    question_catalog.json     # create stable IDs, types, dependencies and plain-language text
    criteria_catalog.json     # create dedup keys, scopes, default priorities, evidence requirements
    executable_rule_map.json  # create map from each compiled rule to source/policy/test IDs
  tests/
    acceptance_cases.json     # existing 34 test specifications, not results
    test_engine.py
    test_conflicts.py
    test_questions.py
    test_colour_math.py
    test_palettes.py
    test_sessions.py
    test_acceptance.py
  scripts/
    verify_knowledge.py       # existing structural checker
    run_demo.py               # create deterministic CLI demonstration
  docs/
    lecturer_slides.pdf       # existing exact supplied slides
    LECTURER_REQUIREMENTS.md  # existing lecture traceability
    DESIGN.md                 # create KADS-style architecture diagrams and explanation
    SHELL_STUDY.md            # create shell comparison, install/run evidence
    TEST_REPORT.md            # actual tests, failures, deferred rules
    DEMO_SCRIPT.md            # demo cases + actual output, not invented screenshots
    LIMITATIONS.md            # current limitations / professional review protocol
```

## Knowledge and inference contract
Use finite facts with stable IDs. Room, zone, retained/replaceable surfaces, material samples, scene, preferences, requirement, candidate, criterion-result, question-request and evidence are independent templates. All inputs have explicit known/unknown/skipped/assumed/not_applicable state and provenance. IDs are safe symbols or validated strings, no untrusted CLIPS code. Every inferred decision must include source family, branch or policy IDs, actual matched facts, candidate/surface/scene, action and reason. For source-independent implementation decisions use a separate `ENG-*` ID and label proposed heuristic. Do not invent a branch link. Distinguish source page references from PDF page indexes. No false result caused by absence of facts.

### Phases and conflict set
1. ELICIT: after room type/use, relevant rules create question-request facts with salience, purpose, dependency and critical flag. Ask next highest priority unresolved question, not all 82 fields. At most one question per key/scope per consultation unless user requests edit. No default assumptions for safety, dimensions, illuminance or actual material performance. Skip only explicitly, show effects. Optional facts can remain unknown. On a revised answer rebuild fresh environment from user inputs, clear old outputs and rerun.
2. INFER REQUIREMENTS: geometry, function, visual needs, daylight, mood, style and retained finishes yield scoped target/constraint facts. Record agenda snapshot before run or each step, rule names, salience, activation order, matching facts and consequences. CLIPS strategy choose deterministic depth (or explicitly document other); salience bands: safety gate 200, conflict/inquiry 100, functional/lighting 60, spatial/material 40, preference 20, validation/report 0; use phases to ensure evaluation occurs before final selection. Demonstrate at least one real agenda conflict and chosen order. Salience is scheduling, not certainty.
3. GENERATE: use all 348 catalogue palettes as data; deterministic finite enumeration of dominant/secondary/accent assignments, fixed-surface anchors and small set of neutral generated alternatives. Avoid combinatorial explosion: role permutations of 2–4 swatches, prune duplicate schedules, keep a deterministic shortlist based on CLIPS criteria, not Python hidden rankings. Fixed colors never mutated. Adapted palettes retain parent ID, add/remove/change record. Neutral variants labelled generated. Provide at least three distinct options only if feasible; fewer honestly. Ensure all palette IDs available for audit. Mood profiles have text cues: implement transparent, versioned symbolic hue/chroma/lightness preference mappings as proposed heuristics, never guaranteed psychological outcomes. Numeric thresholds for digital lightness/chroma are configurable prototype parameters and must be recorded, tested and not labelled standards. Hue exclusion uses user-confirmed categories/scope; ambiguous colours prompt clarification. Low chroma hue undefined for categorization.
4. EVALUATE: apply policies C01–C20. Separate actual product evidence (measured/manufacturer) from digital data. Add one criterion-result per candidate/surface/scene/criterion; merge same-intent branches, record all matched IDs. Criteria statuses satisfied/unsatisfied/unknown/not_applicable. A known hard safety or essential client violation = rejected; unknown hard criterion = provisional, never eligible. If no verified choice, label concept/provisional or no feasible choice; don't quietly relax constraints. Mandatory conflicts explicitly identify which requirement client may revise; never allow safety waiver. Optional checks cannot make physical specification approved.
5. RANK: CLIPS derives eligibility and ordered choice via explicit ranking rules. Prefer eligible over provisional; reject stays separate. Lexicographic priority: valuable satisfaction then optional satisfaction; compare within equal set of applicable criterion IDs, otherwise report known coverage differences. Tie-break deterministically by stable candidate ID; label tied scores. Explain trade-offs; no aesthetic score can override gate. Group by room/surface/scene only when distinct decision contexts. Record ranking criteria and reasons.
6. UNCERTAINTY: show candidate suitability separately from level of assurance. For applicable criteria n = satisfied + unsatisfied + unknown; evidence coverage = 100*(satisfied+unsatisfied)/n (undefined if n=0), display as coverage, NOT probability or confidence of correctness. Ordinal assurance: `insufficient` when no evaluable evidence or critical unknown prevents meaningful choice; `limited` when mandatory unknown or key evidence missing; `conditional` when relevant requirements evaluated but actual sample/expert validation incomplete; `reviewed` only when documented sample/expert review accepted for case and all required checks known. Rejection is separate and can be well supported. Explain why the assurance is assigned and what evidence would improve it. Every rule remains a candidate heuristic pending validation unless documented otherwise; no fabricated CF values. Ask lecturer whether a numeric calibrated CF is explicitly required; slides require certainty/assurance, not a named formula. If needed, add expert-elicited CF in later version with data and stated combination convention; do not turn coverage into CF.
7. EXPLAIN: why question, why candidate, why not rejected candidate, rules fired, agenda order, assumptions, missing facts, citations; use actual evidence facts not template prose pretending to be inference. Show source author/title/page/branch ID. No recommendation claims beyond evidence. Export report with source versions, inputs, decisions, candidate origins, assurance and disclaimers.

## Functional and colour-science requirements
- Core initial questions: use, spatial goal, style, mood, known retained surfaces, daylight, user restrictions and desired priorities. Bathroom/kitchen trigger moisture & cleaning questions; office triggers task/glare; visible courtyard triggers exterior context; unknown glare and critical boundaries ask targeted questions. Expert mode exposes optional measurements. Never treat one room-global finish as all surfaces.
- Geometry: light/dark ceiling and advancing/receding surfaces are perception heuristics, not actual dimensions. Ask on opposing goals. No universal 60-30-10 ratio.
- Light: assess source CCT, CRI, illuminance, glare separately; day vs evening; dark glossy surfaces can glare; no exact physical relighting from RGB. Diffuse daylight factor only when conditions validated. Use local sun exposure, not temperate orientation assumptions.
- Material: existing anchors preserved; verify actual LRV, wet-slip and finish suitability from actual product data. Product-specific wear, coating moisture, cleaning, substrate and emissions. Unknown status explicitly provisional. Historical B01/B06 reflectance guidance scoped and review-only; see C12. No current Sri Lankan code claims.
- Colour arithmetic: assume sRGB D65 2° for existing scan data; use tested deterministic conversion; optionally skimage or colour-science pinned if compatible, or validated standalone algorithm. Compare same reference only. CIEDE2000 for colour matching, not harmony. Distinguish digital L* and actual LRV. No BRDF/CAM without measured data; defer as advanced scope.

## User interface
Clean architecture-oriented design, locally runnable browser UI. Landing page with use/scope, stepwise consultation (one contextual question at a time plus back/skip), editable summary, ranked palette cards with HEX and surface roles, simple SVG room preview with wall/ceiling/floor/furniture colours and clear conceptual label, material and finish suggestions, day/evening validation notes (not simulated), conflicts, assurance/coverage, Why/Why not, rule/agenda trace expandable, knowledge library (search/filter by module and source, view palette swatches), export, reset. Use plain English and tooltips for technical concepts. Preserve unknown values; form widgets cannot silently preselect real answers. Show no results when insufficient. Use accessible UI contrast and keyboard navigation. CLI must also run independently from Streamlit and show same engine results.

## Build milestones and definition of done
M0: inspect package, run scripts/verify_knowledge.py, verify Python/clipspy install, run seed in CLIPS, shell study (CLIPS, Jess, Flex; distinguish official availability), commit/record evidence.
M1: schema, fact adapter, rule map, questions, native engine and agenda trace. Test no hidden rule logic and session isolation.
M2: formalize all in-scope families: geometry, daylight, lighting, composition, accessibility, materials, mood/theme, context, candidate retrieval, conflict policies, validation. Maintain family/branch register with statuses `executable`, `workflow`, `deferred_out_of_scope`, `needs_validation`; reason and test for every ID. Do not claim all 346 rules executable just because archived. At least 60 meaningful domain rules plus separate inference control rules, all 20 policies represented as executable guards or explicitly enforced workflows with tests; target is a project choice, not lecturer requirement. Prefer substantive coverage over padding. If unable to implement a rule, defer explicitly; all core requirements must still work.
M3: palette generator, CLIPS eligibility/ranking and evidence/assurance; execute acceptance cases and add unit tests. CLI demo before UI.
M4: Streamlit UI, preview, explanations and report export. Actual manual browser smoke test where possible; document if unavailable.
M5: regression tests, README exact local commands, documentation and screenshots only if actually generated. Fill lecture requirement matrix with evidence filenames and test IDs. Report failures honestly. Package reproducible final project. Professional validation remains user task; provide blank review sheet, not fabricated feedback.

Completion requires working local run, CLIPS compiled, actual tests with results (including 34 acceptance expectations; if any fail clearly report), all data integrity checks, executable mapping and no runtime LLM/network calls. Don't stop after writing a plan; implement and test in this workspace. Do not claim a test passed if not executed. Continue through milestones without asking nonessential questions, subject to permissions; record blockers and fallback paths.
