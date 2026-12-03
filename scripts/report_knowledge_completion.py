"""Summarize recorded CLIPS executions; never manufacture baseline results."""
import json
from collections import Counter
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]


def main():
    def read(path):return json.loads((ROOT/path).read_text())
    before=read('artifacts/knowledge-completion-before.json')
    after=read('artifacts/knowledge-completion-after.json')
    audit=read('knowledge/completion_audit.json')
    changes=read('knowledge/completion_rule_changes.json')
    suite=ET.parse(ROOT/'artifacts/knowledge-completion-final.xml').getroot().find('testsuite').attrib
    production=read('artifacts/production-coverage.json')
    assert before.keys()==after.keys() and len(after)==15
    for name,a in after.items():
        b=before[name]
        assert a['inputs']==b['inputs'] and a['pool_hash']==b['pool_hash']
        assert b['compiled_rules']==151 and a['compiled_rules']==182
        assert len(a['selected_ids'])==len(set(c['parent'] for c in a['selected']))
        assert not any(c['status']=='rejected' for c in a['selected'])
    observations={
      'grounded-room':'New relative ceiling/wall/floor criterion changes role schedules; all three selected options satisfy the explicit grounded preference.',
      'deep-tones':'The deep-wall preference changes parent palettes and role schedules; all selected wall-tone criteria are satisfied.',
      'analogous-colours':'Same shortlist; it now has an explicit satisfied relationship criterion. This case does not establish improved palette selection.',
      'calm-complements':'The valuable complementary goal changes the shortlist; calm guidance is added without a duplicate relationship vote. Optional mood still permits trade-offs.',
      'furniture-blocks-daylight':'Same shortlist; adds furniture rearrangement guidance and a window-arrangement question instead of claiming a palette fixes blocked daylight.',
      'courtyard-reflection':'Same shortlist; adds courtyard light-path and exterior colour-cast inspection guidance. No measured daylight or relighting is inferred.',
      'reading-place':'Same shortlist; adds fixed task-lighting advice and asks about actual visual difficulty.',
      'visual-difficulty-unreviewed':'Same provisional shortlist; now records an unknown visual-needs criterion, a review question and a visible evidence gap.',
      'visual-difficulty-failure':'Previously returned provisional concepts despite the supplied visual-review failure; now rejects the current specification across all 2,067 candidates.',
      'high-traffic-floor-failure':'Previously ignored the supplied floor-wear failure; now rejects the current finish specification across all 2,067 candidates.',
      'humid-timber-failure':'Previously missed humid timber outside a wet room; now rejects the supplied unsuitable floor assembly across all 2,067 candidates.',
      'washable-glare-conflict':'Same provisional shortlist; adds wall-specific washability/sheen/glare trade-off advice. Floor gloss does not substitute for wall sheen.',
      'wet-safety-preserved':'No choices before or after: all 2,067 candidates remain rejected despite an aesthetic preference.',
      'retained-colour-preserved':'Same shortlist; retained floor HEX remains #604A34 and an explicit analogous criterion is available.',
      'incomplete-preferences':'Same shortlist; asks for composition priority. Tone and relationship remain unknown and contribute zero preference satisfaction.',
    }
    for name,key in [('grounded-room','grounded-balance'),('deep-tones','wall-tone'),('analogous-colours','colour-relationship'),('calm-complements','colour-relationship')]:
        assert all(next(x for x in c['criteria'] if x['key']==key)['status']=='satisfied' for c in after[name]['selected'])
    for name in ['visual-difficulty-failure','high-traffic-floor-failure','humid-timber-failure','wet-safety-preserved']:
        assert after[name]['selected_ids']==[] and after[name]['rejected']==after[name]['candidate_count']
    assert all(c['colors']['floor']=='#604A34' for c in after['retained-colour-preserved']['selected'])
    assert all(x['status']=='unknown' for c in after['incomplete-preferences']['selected'] for x in c['criteria'] if x['key'] in ['wall-tone','colour-relationship'])
    newly=[x for x in audit if x['prior_status']=='not_implemented' and x['rules']]
    background=[x['id'] for x in audit if x['classification']=='F']
    deferred=[x for x in audit if not x['rules'] and x['classification']!='F']
    text='''# Knowledge implementation report — 3 December 2026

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
'''
    for x in newly:text+=f"| {x['id']} — {x['title']} | {x['classification']} | {x['status']} | {', '.join(x['rules'])} |\n"
    text+='\nThe seven newly linked class-B families are '+', '.join(x['id'] for x in newly if x['classification']=='B')+'. MR-090 shares a new visual-detail advisory; the other merges reuse appropriate existing behaviours, with only explicitly linked branches credited. Existing families such as MR-049 and MR-227 also gain behaviour without being counted as newly linked.\n\n'
    text+='Existing productions with expanded source mappings: '+', '.join(changes['merged_rules'])+'. Existing productions with changed conditions: '+', '.join(changes['extended_rules'])+'. Full rule-to-source/policy/test links are in `knowledge/executable_rule_map.json`; exact IF/THEN diagrams are under `docs/knowledge_visualization/individual_rules/`. Policy-only safeguards retain empty source lists and explicit engineering IDs.\n\n'
    text+='## Background and deferred knowledge\n\nAll 240 families have a classification and original citations in [KNOWLEDGE_COMPLETION_AUDIT.md](KNOWLEDGE_COMPLETION_AUDIT.md). `docs/UNIMPLEMENTED_FAMILY_INVENTORY.csv` preserves the initial 184-family inventory, with current decisions. Classification totals: '+str(dict(Counter(x['classification'] for x in audit)))+'. Classification is not coverage.\n\n'
    text+=f'{len(background)} families remain inspectable background (class F): '+', '.join(background)+'.\n\n'
    text+=f'{len(deferred)} other families remain deferred: '+', '.join(f'{n} class {k}' for k,n in sorted(Counter(x['classification'] for x in deferred).items()))+'. Exact IDs and original branch triggers are in the complete audit. These require additional downstream inquiry design, independent wall/zone and area representation, physical/product evidence, or source/application validation. No source is deleted or marked implemented merely because a related rule exists.\n\n'
    text+='''## Before/after consultation comparisons

The 15 fictional briefs use the full original catalogue, each with 2,067 generated role schedules. Baseline results were recorded using the original 151 productions with the extended input schema: new fields were accepted but ignored. Current results use the same input dictionaries and candidate-pool SHA-256 hashes, checked by the comparison script. The old CLIPS/schema/maps are preserved under `artifacts/knowledge-completion-baseline/`. No measured/manufacturer finding or expert approval was fabricated. Reported failures are fictional user inputs.

Full records: `artifacts/knowledge-completion-before.json` and `artifacts/knowledge-completion-after.json`. The table shows the first choice and total choices; the JSON retains all chosen schedules, criteria, guidance, questions, gaps and fired production names.

| Brief | First choice before → after | Choices before → after | Observed effect |
|---|---|---:|---|
'''
    for name,a in after.items():
        b=before[name]
        first=lambda r:r['selected_ids'][0] if r['selected_ids'] else 'None'
        text+=f"| {name} | {first(b)} → {first(a)} | {len(b['selected_ids'])} → {len(a['selected_ids'])} | {observations[name]} |\n"
    text+='''
Three briefs change their ranked shortlist, and three additional briefs suppress all choices because the current specification fails. The pre-existing wet-safety rejection is preserved. Context-only advice intentionally leaves palette order unchanged. Every nonempty shortlist retains three distinct parents; this is diversity by catalogue parent, not a perceptual distance guarantee.

These results demonstrate responsiveness to declared goals, better visibility of missing evidence, and enforcement of supplied specification failures. They do not demonstrate measured room performance, user satisfaction, validated harmony or expert-rated accuracy. The analogous case already selected fitting palettes and therefore gains explanation, not a proven selection improvement. Incomplete preferences remain unresolved rather than rewarded. No blanket percentage improvement is claimed.

## Actual verification

'''
    text+=f"- Before changes: **237 passed in 136.63 s**, `artifacts/knowledge-completion-baseline.xml`.\n- Focused new reasoning, original acceptance and full production witnesses: **49 passed in 5.27 s**, `artifacts/knowledge-completion-core.xml`.\n- Final full suite: **{suite['tests']} passed in {float(suite['time']):.2f} s**, {suite['failures']} failures, {suite['errors']} errors, {suite['skipped']} skipped; `artifacts/knowledge-completion-final.xml`.\n- Native firing audit: **{production['fired']}/{production['compiled']} application productions**, no missing witnesses; `artifacts/production-coverage.json`.\n"
    text+='''- New rules have positive and missing-trigger native inference cases; additional tests cover hue wrap/neutral/boundaries, essential conflicts, skipped questions, immutable anchors, duplicate criteria, evidence provenance, consultation revision/isolation and live Streamlit input flow. Existing acceptance and visualization tests remain passing.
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
'''
    (ROOT/'docs/KNOWLEDGE_IMPLEMENTATION_REPORT.md').write_text(text)
    print(f'Report generated: {len(newly)} newly mapped families, {len(after)} verified comparison records, {suite["tests"]} tests.')


if __name__=='__main__':main()
