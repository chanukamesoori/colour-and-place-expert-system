# Knowledge implementation report — 3 December 2026

The existing application was extended with 31 authored CLIPS productions, 11 typed contextual inputs, five criterion definitions and explicit source/policy mappings. It was not rebuilt. All original source evidence, 348 palettes, 26 mood profiles, 20 policies and 34 acceptance specifications remain intact. No dependencies were added.

## Actual coverage change

| Measure | Original | Current |
|---|---:|---:|
| Compiled application productions | 151 | 182 |
| Isolated illustrative seed productions (excluded from application) | 6 | 6 |
| Partially implemented families | 7 | 18 |
| Executable advisory-only families | 49 | 62 |
| Unimplemented families | 184 | 160 |
| Families with any partial/advisory mapping | 56/240 (23.33%) | 80/240 (33.33%) |
| Linked source branches | 59/346 (17.05%) | 86/346 (24.86%) |
| Deferred source branches | 287 | 260 |
| Fully implemented families | 0 | 0 |
| Individual rule flowcharts | 157 | 188 |

These are separate denominators. The increment links 24 previously unimplemented families and 27 additional source branches. Some credit is a conservative merge into existing executable behaviour, not a new inference capability. Mapped families can retain deferred branches. The original `knowledge/rule_crosswalk.csv` remains unchanged; `knowledge/executable_source_crosswalk.csv` is the separate executable/source crosswalk.

## Implemented behaviour and uncertainty

- Grounded spatial balance evaluates relative ceiling/wall/floor digital lightness. An explicit essential client goal can reject an incompatible schedule; retained surfaces are never recoloured to satisfy it.
- Tone and wall/accent relationship preferences use named prototype parameters. Missing composition priority, low-chroma hue and values within the declared boundary bands remain unknown. These soft comparisons are not measured LRV, universal harmony or physical appearance predictions.
- Contextual daylight rules address furniture/exterior obstructions, bright reflections, courtyard paths and vegetation/coloured-surface casts. They request inspection or adjustment without inventing daylight measurements.
- Fixed/changing tasks, perceived width and uneven substrates receive distinct lighting guidance. Reported difficulty with fine detail, adaptation or controls prompts appropriate review, without age-based assumptions.
- High-traffic floor suitability and explicit visual difficulty receive evidence checks. Humid timber extends the existing moisture-assembly gate. Missing evidence is provisional; a known failure rejects the current specification and cannot be offset by aesthetics. These checks apply across colour candidates because the prototype has no alternative product-assembly catalogue.
- Wall sheen is separate from floor gloss. Frequent cleaning with reflected glare triggers a finish trade-off; sun-exposed textiles can trigger a lightfastness question. Existing finish evidence cannot be inferred from a material name.
- Ten new question rules and two evidence-gap rules reuse existing UI, evidence reference validation and revision handling. Explicit skip/unknown does not cause repeated questioning. Only context-relevant questions enter the agenda.

CLIPS handles decisions and conclusions. Python retains data import, validation, deterministic colour arithmetic, orchestration and presentation. Agenda salience/depth is separate from C01–C20 design policies and lexicographic candidate ranking. No probability model, extra score weight or repeated advisory vote was added.

## Newly linked and merged families

Class A means direct advisory implementation, B merge, C conditional questioning and D calculation-assisted comparison. Status describes actual scoped implementation, not the whole source family.

| Family | Class | Current status | Actual production mapping |
|---|---|---|---|
| MR-014 — Assess actual visual needs and illumination without age assumptions | C | partially_implemented | ask-visual_review, visual-detail-review |
| MR-015 — Review adaptation at abrupt changes in brightness | A | advisory_only | adaptation-transition-review |
| MR-087 — Elicit essential, valuable and optional requirements | B | partially_implemented | ask-spatial_priority, ask-mood_priority, ask-composition_priority |
| MR-088 — Compare their relative importance and explain the chosen trade-off | B | advisory_only | opposite-goals |
| MR-090 — Assess task size, illumination and contrast together | B | advisory_only | visual-detail-review |
| MR-096 — Consider contrasting switch plates | A | advisory_only | controls-visibility-review |
| MR-103 — Select candidates matching the relevant tonal tendency | D | partially_implemented | tone-objective-fit |
| MR-110 — Ask for adjacent wall, ceiling, floor or furniture colours as applicable | B | partially_implemented | ask-retained_wall, ask-retained_ceiling, ask-retained_floor, ask-retained_accent |
| MR-122 — Consider monochromatic hues with value/intensity variation | D | partially_implemented | colour-relationship-fit |
| MR-123 — Consider analogous families | D | partially_implemented | colour-relationship-fit |
| MR-124 — Consider complementary pairs with sufficient contrast | D | partially_implemented | colour-relationship-fit |
| MR-125 — Consider softened or deeper complementary nuances | A | advisory_only | calm-complementary-allocation |
| MR-143 — Retrieve candidate palette characteristics; do not guarantee emotional effect | B | partially_implemented | mood-quiet, mood-earthy, mood-drama, mood-energy |
| MR-150 — Evaluate perimeter and vertical surface illumination | A | advisory_only | spatial-perimeter-lighting |
| MR-155 — Consider diffuse frontal wash rather than grazing | A | advisory_only | diffuse-wall-imperfections |
| MR-164 — Consider task-ambient lighting with adequate local illuminance | A | advisory_only | fixed-task-lighting |
| MR-165 — Consider flexible or general-ambient distribution | A | advisory_only | flexible-task-lighting |
| MR-170 — assess local obstruction by affected room/window | A | advisory_only | exterior-obstruction-review |
| MR-171 — assess reflected daylight contribution and potential glare | A | advisory_only | bright-exterior-reflection |
| MR-172 — flag possible spectral colour bias and inspect samples in situ | A | advisory_only | exterior-colour-cast |
| MR-177 — assess width/height, wall reflectance and obstructions | A | advisory_only | courtyard-light-path |
| MR-179 — consider rearrangement before changing palette | A | advisory_only | furniture-daylight-path |
| MR-195 — Do not interpret it as harmony or accessibility compliance | B | advisory_only | difference-not-harmony |
| MR-205 — specify encoding and reference space | B | advisory_only | screen-limit |

The seven newly linked class-B families are MR-087, MR-088, MR-090, MR-110, MR-143, MR-195, MR-205. MR-090 shares a new visual-detail advisory; the other merges reuse appropriate existing behaviours, with only explicitly linked branches credited. Existing families such as MR-049 and MR-227 also gain behaviour without being counted as newly linked.

Existing productions with expanded source mappings: ask-spatial_priority, ask-mood_priority, opposite-goals, ask-retained_wall, ask-retained_ceiling, ask-retained_floor, ask-retained_accent, mood-quiet, mood-earthy, mood-drama, mood-energy, difference-not-harmony, screen-limit. Existing productions with changed conditions: wet-assembly-check, ask-moisture_suitability, missing-moisture_suitability, select-champion. Full rule-to-source/policy/test links are in `knowledge/executable_rule_map.json`; exact IF/THEN diagrams are under `docs/knowledge_visualization/individual_rules/`. Policy-only safeguards retain empty source lists and explicit engineering IDs.

## Background and deferred knowledge

All 240 families have a classification and original citations in [KNOWLEDGE_COMPLETION_AUDIT.md](KNOWLEDGE_COMPLETION_AUDIT.md). `docs/UNIMPLEMENTED_FAMILY_INVENTORY.csv` preserves the initial 184-family inventory, with current decisions. Classification totals: {'B': 63, 'C': 16, 'D': 26, 'A': 12, 'E': 63, 'F': 48, 'G': 12}. Classification is not coverage.

48 families remain inspectable background (class F): MR-033, MR-035, MR-052, MR-060, MR-072, MR-076, MR-079, MR-082, MR-085, MR-099, MR-100, MR-105, MR-111, MR-112, MR-113, MR-114, MR-115, MR-116, MR-117, MR-118, MR-119, MR-120, MR-126, MR-132, MR-133, MR-134, MR-135, MR-136, MR-137, MR-138, MR-139, MR-140, MR-141, MR-142, MR-147, MR-148, MR-149, MR-151, MR-152, MR-160, MR-161, MR-187, MR-200, MR-201, MR-207, MR-218, MR-219, MR-221.

112 other families remain deferred: 15 class C, 22 class D, 63 class E, 12 class G. Exact IDs and original branch triggers are in the complete audit. These require additional downstream inquiry design, independent wall/zone and area representation, physical/product evidence, or source/application validation. No source is deleted or marked implemented merely because a related rule exists.

## Before/after consultation comparisons

The 15 fictional briefs use the full original catalogue, each with 2,067 generated role schedules. Baseline results were recorded using the original 151 productions with the extended input schema: new fields were accepted but ignored. Current results use the same input dictionaries and candidate-pool SHA-256 hashes, checked by the comparison script. The old CLIPS/schema/maps are preserved under `artifacts/knowledge-completion-baseline/`. No measured/manufacturer finding or expert approval was fabricated. Reported failures are fictional user inputs.

Full records: `artifacts/knowledge-completion-before.json` and `artifacts/knowledge-completion-after.json`. The table shows the first choice and total choices; the JSON retains all chosen schedules, criteria, guidance, questions, gaps and fired production names.

| Brief | First choice before → after | Choices before → after | Observed effect |
|---|---|---:|---|
| grounded-room | B03-P001-V1-0000 → B03-P001-V1-0001 | 3 → 3 | New relative ceiling/wall/floor criterion changes role schedules; all three selected options satisfy the explicit grounded preference. |
| deep-tones | B03-P001-V1-0000 → B03-P003-V2-0010 | 3 → 3 | The deep-wall preference changes parent palettes and role schedules; all selected wall-tone criteria are satisfied. |
| analogous-colours | B03-P001-V1-0000 → B03-P001-V1-0000 | 3 → 3 | Same shortlist; it now has an explicit satisfied relationship criterion. This case does not establish improved palette selection. |
| calm-complements | B03-P003-V1-0008 → B03-P135-V2-0566 | 3 → 3 | The valuable complementary goal changes the shortlist; calm guidance is added without a duplicate relationship vote. Optional mood still permits trade-offs. |
| furniture-blocks-daylight | B03-P003-V1-0008 → B03-P003-V1-0008 | 3 → 3 | Same shortlist; adds furniture rearrangement guidance and a window-arrangement question instead of claiming a palette fixes blocked daylight. |
| courtyard-reflection | B03-P001-V1-0000 → B03-P001-V1-0000 | 3 → 3 | Same shortlist; adds courtyard light-path and exterior colour-cast inspection guidance. No measured daylight or relighting is inferred. |
| reading-place | B03-P001-V1-0000 → B03-P001-V1-0000 | 3 → 3 | Same shortlist; adds fixed task-lighting advice and asks about actual visual difficulty. |
| visual-difficulty-unreviewed | B03-P001-V1-0000 → B03-P001-V1-0000 | 3 → 3 | Same provisional shortlist; now records an unknown visual-needs criterion, a review question and a visible evidence gap. |
| visual-difficulty-failure | B03-P001-V1-0000 → None | 3 → 0 | Previously returned provisional concepts despite the supplied visual-review failure; now rejects the current specification across all 2,067 candidates. |
| high-traffic-floor-failure | B03-P001-V1-0000 → None | 3 → 0 | Previously ignored the supplied floor-wear failure; now rejects the current finish specification across all 2,067 candidates. |
| humid-timber-failure | B03-P001-V1-0000 → None | 3 → 0 | Previously missed humid timber outside a wet room; now rejects the supplied unsuitable floor assembly across all 2,067 candidates. |
| washable-glare-conflict | B03-P001-V1-0000 → B03-P001-V1-0000 | 3 → 3 | Same provisional shortlist; adds wall-specific washability/sheen/glare trade-off advice. Floor gloss does not substitute for wall sheen. |
| wet-safety-preserved | None → None | 0 → 0 | No choices before or after: all 2,067 candidates remain rejected despite an aesthetic preference. |
| retained-colour-preserved | B03-P001-V1-0000 → B03-P001-V1-0000 | 3 → 3 | Same shortlist; retained floor HEX remains #604A34 and an explicit analogous criterion is available. |
| incomplete-preferences | B03-P001-V1-0000 → B03-P001-V1-0000 | 3 → 3 | Same shortlist; asks for composition priority. Tone and relationship remain unknown and contribute zero preference satisfaction. |

Three briefs change their ranked shortlist, and three additional briefs suppress all choices because the current specification fails. The pre-existing wet-safety rejection is preserved. Context-only advice intentionally leaves palette order unchanged. Every nonempty shortlist retains three distinct parents; this is diversity by catalogue parent, not a perceptual distance guarantee.

These results demonstrate responsiveness to declared goals, better visibility of missing evidence, and enforcement of supplied specification failures. They do not demonstrate measured room performance, user satisfaction, validated harmony or expert-rated accuracy. The analogous case already selected fitting palettes and therefore gains explanation, not a proven selection improvement. Incomplete preferences remain unresolved rather than rewarded. No blanket percentage improvement is claimed.

## Actual verification

- Before changes: **237 passed in 136.63 s**, `artifacts/knowledge-completion-baseline.xml`.
- Focused new reasoning, original acceptance and full production witnesses: **49 passed in 5.27 s**, `artifacts/knowledge-completion-core.xml`.
- Final full suite: **250 passed in 80.71 s**, 0 failures, 0 errors, 0 skipped; `artifacts/knowledge-completion-final.xml`.
- Native firing audit: **182/182 application productions**, no missing witnesses; `artifacts/production-coverage.json`.
- New rules have positive and missing-trigger native inference cases; additional tests cover hue wrap/neutral/boundaries, essential conflicts, skipped questions, immutable anchors, duplicate criteria, evidence provenance, consultation revision/isolation and live Streamlit input flow. Existing acceptance and visualization tests remain passing.
- Data integrity verification, Python compilation and `pip check` passed. Original-evidence hashes pass in the full suite. No new dependencies or runtime network/LLM calls.
- Regenerated all visualization artifacts: 182 application + six isolated seed rule diagrams, 900 graph nodes, 212 manifest-listed deliverables plus the manifest. Fictional demonstration: 51,703 native firings, 2,067 candidates, three provisional alternatives and zero unresolved native records.
- Chromium browser checks passed with its sandbox enabled: offline HTML with HTTP(S) blocked, zero network requests or JavaScript exceptions, graph controls, all eight tabs, native replay/current capture and 390px layout. Evidence is `artifacts/browser-knowledge-visualization.json`; seven screenshots were refreshed. The overview PDF rendered successfully and was visually inspected, along with the new rule explorer and coverage view.

Reproduce current checks with:

```bash
.venv/bin/python scripts/verify_knowledge.py
.venv/bin/python scripts/audit_coverage.py
.venv/bin/python scripts/completion_audit.py
.venv/bin/python scripts/generate_knowledge_visualization.py
.venv/bin/python -m pytest -q --junitxml=artifacts/knowledge-completion-final.xml
.venv/bin/python scripts/compare_knowledge_completion.py
.venv/bin/python scripts/report_knowledge_completion.py
```

The baseline option deliberately refuses to overwrite its original record or run against the new rule count. Current before/after summaries are reproducible from recorded evidence; they are not static output fixtures used in place of native inference tests.

## Remaining meaningful gaps

Independent walls/zones and surface areas; more nuanced mood/style objectives; product-specific alternative assemblies and local availability; actual finish/lighting measurements; source-page revalidation; qualified accessibility and specialist/public contexts; and independent design review remain incomplete. All 26 mood profiles are browsable, but only five atmospheres have automated mappings. A single shared composition priority does not express independent priorities for tone and hue relationship.

The system uses forward chaining, not backward chaining. Ordinal assurance is not calibrated probability, and lecturer acceptance of that format remains qualified. See [FINAL_EXPERT_SYSTEM_AUDIT.md](FINAL_EXPERT_SYSTEM_AUDIT.md) for behavioural evidence against the supplied lectures and [LIMITATIONS.md](LIMITATIONS.md) for scope. Passing tests verifies implementation behaviour, not professional design validity or compliance.
