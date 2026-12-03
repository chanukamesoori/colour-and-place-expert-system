"""Authored family dispositions and documentation, never runtime expert logic.

The ID groups below are editorial knowledge-engineering decisions made after
reading all source branches. Source wording is copied only for traceability.
"""
import csv
import json
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from app.data import ROOT,read

# Explicit ID lists: no keyword matching of source prose and no generated rules.
GROUPS=[
 ('A',[15,96,125,150,155,164,165,170,171,172,177,179],
  'Reported visual difficulty, explicit composition preference, task location, substrate condition, daylight obstruction or exterior/courtyard observations (see rule input inventory).',
  'Implement a scoped practical recommendation from an explicit observation. Qualify appearance claims and preserve alternative treatments; do not add aesthetic votes for advisory text.'),
 ('D',[103,122,123,124],
  'tone_goal / colour_relationship / composition_priority; candidate wall and accent sRGB-derived L*, C*, hue.',
  'Use versioned digital comparison parameters in CLIPS for an explicitly requested tendency. Neutral hues and threshold boundaries remain unknown. Numeric cutoffs are prototype interpretations, not cited standards.'),
 ('C',[14], 'visual_difficulty and referenced visual_review.',
  'Ask about actual functional difficulty, then require scoped review evidence rather than inferring needs from demographics. Complex cases still require qualified review.'),
 ('B',[87,88,90,110,143,195,205], 'Existing priorities, retained-surface fields, mood, digital comparison context; visual_difficulty for fine-detail review.',
  'Merge source traceability into an already appropriate inquiry/evaluation/guard, or share one new advisory with equivalent intent. Do not duplicate recommendation votes. Only listed source branches receive credit.'),
 ('C',[2,37,38,77,80,81,83,86,98,128,144,145,159,168,194],
  'Proposed contextual fields: cultural meaning, shared-user priorities, desired message, visual-reference difficulty, site/visit and lighting inventory as appropriate.',
  'Useful conditional elicitation, but defer additional interview branches until their downstream decisions and scope are specified. Existing preference/room questions overlap only partly; no new implementation credit.'),
 ('D',[4,8,39,40,41,42,43,44,50,51,101,102,104,107,108,121,127,129,130,174,180,214],
  'Proposed role/area, adjacency, tonal-relationship, visual-weight or palette-size objectives; for MR-174 matched near/far daylight-factor observations.',
  'Potential calculation-assisted reasoning. Current one-wall-role geometry and absent explicit comparison objectives do not justify additional cutoffs or scores. Keep deferred rather than mapping a vaguely similar rule.'),
 ('E',[19,27,29,32,36,53,54,56,68,69,70,74,75,89,91,92,93,94,95,97,106,109,131,146,153,154,156,157,158,162,163,167,178,181,182,183,184,185,186,188,189,190,191,192,193,196,197,198,199,202,203,204,206,209,210,211,213,215,216,220,224,225,231],
  'Case-specific adjacent surfaces, luminaire/view geometry, measured appearance/illumination, product/assembly properties, or site conditions; explicit provenance and reference required.',
  'Physical or product evidence is missing from the present representation. Retain the source and require appropriate data/workflow design before a dependent conclusion; digital HEX, generic materials and appearance labels cannot substitute.'),
 ('F',[33,35,52,60,72,76,79,82,85,99,100,105,111,112,113,114,115,116,117,118,119,120,126,132,133,134,135,136,137,138,139,140,141,142,147,148,149,151,152,160,161,187,200,201,207,218,219,221],
  'Background design objective, scene/viewing sequence, particular hue nuance, focal feature or architectural context; no additional runtime field in this iteration.',
  'Retain as inspectable background or a future designer-led workflow. A related general guard may exist, but the specific trigger/subject is not tested and is not credited. Avoid generic advice repetition and unsupported emotional/physical guarantees.'),
 ('G',[55,57,58,59,64,65,66,67,71,73,78,84],
  'Independent functional zones, specialist occupancy/clinical brief, food-display assessment or validated semantic-differential workflow.',
  'Defer: present single-room representation or source/application validation is insufficient for the specialized decision. Do not extrapolate home/office heuristics to clinical, public or multi-zone specifications.'),
]


def build_audit():
    old=json.loads((ROOT/'artifacts/knowledge-completion-baseline/knowledge/coverage_register.json').read_text())
    prior={f['id']:f for f in old};current={f['id']:f for f in read('coverage_register.json')}
    decisions={f['id']:('B','Existing scoped inputs; see executable rule inventory.',
                     'Retain and, where documented, extend the existing partial/advisory implementation. Preserve deferred branches; no full-family claim.') for f in old if f['rules']}
    for code,ids,inputs,reason in GROUPS:
        for number in ids:
            id=f'MR-{number:03d}'
            if id in decisions:raise ValueError('Duplicate authored disposition '+id)
            decisions[id]=(code,inputs,reason)
    assert set(decisions)=={f['id'] for f in read('master_rules.json')},set(f['id'] for f in read('master_rules.json'))-set(decisions)
    rows=[]
    for f in read('master_rules.json'):
        code,inputs,reason=decisions[f['id']];before=prior[f['id']];after=current[f['id']]
        rows.append(dict(id=f['id'],title=f['title'],module=f['module'],classification=code,
            prior_status=before['status'],status=after['status'],justification=reason,
            relevance='Specialized/outside current scope' if code=='G' else 'Relevant, conditional on the original branch triggers',
            duplication='Merge only explicit linked triggers; no duplicate criterion vote' if code=='B' else 'Related rules do not establish equivalence; preserve distinct trigger and outcome',
            required_inputs=inputs,measurements='Required before physical conclusion' if code=='E' else 'No invented physical measurement; any digital metrics remain approximate',
            symbolic_representation='Explicit implemented productions' if after['rules'] else 'Deferred or background; source text is not executable',
            conflict_policies=f['conflict_policy_ids'],source_references=[dict(id=b['id'],source=b['source'],reference=b['reference'],condition=b['condition'],action=b['action']) for b in f['branches']],
            rules=after['rules'],tests=after['tests'],
            implementation_decision='New scoped mapping' if not before['rules'] and after['rules'] else 'Retained/extended scoped mapping' if after['rules'] else 'Background; no executable credit' if code=='F' else 'Deferred; no executable credit',
            verification='Real CLIPS regression/witness tests listed' if after['tests'] else 'No verified implementation; a future test must exercise the original trigger, negative context and unknown facts'))
    return rows


def main():
    rows=build_audit();(ROOT/'knowledge/completion_audit.json').write_text(json.dumps(rows,indent=2)+'\n')
    header='''# Knowledge completion audit — 3 December 2026

All 240 families and their original branches were reviewed. Baseline: 151 application productions; 7 partial, 49 advisory and 184 unimplemented families. This is an implementation disposition audit, not professional validation. The original registry, source records, master family table and original family/source crosswalk remain immutable evidence.

A — implement directly; B — merge with existing reasoning; C — conditional questioning; D — calculation-assisted reasoning; E — requires measured/manufacturer evidence; F — background knowledge; G — deferred due to insufficient case data, representation or validation.

Classification describes the appropriate representation, not automatic completion. Current implementation decisions and test links below control coverage credit. Numeric comparison thresholds are explicit engineering interpretations, never attributed to book pages. CLIPS handles the actual decisions; this file and its JSON are documentation only.

The initial unimplemented-family inventory is included below via `prior_status`. Each entry records meaning, practical relevance, duplication, measurement needs, symbolic suitability, input needs, policy conflicts, exact original citations and verifiability. Unknown facts cannot satisfy a dependent test. All source references preserve their supplied printed/PDF conventions and remain pending independent revalidation.

'''
    header+='Classification counts: '+json.dumps(dict(Counter(r['classification'] for r in rows)),sort_keys=True)+'.\n\n'
    for r in rows:
        header+=f"## {r['id']} — {r['title']}\n\nClass **{r['classification']}**. Prior: {r['prior_status']}; now: {r['status']}. Decision: **{r['implementation_decision']}**.\n\n"
        header+=f"{r['justification']}\n\nRelevance: {r['relevance']}. Duplication: {r['duplication']}. Measurement needs: {r['measurements']}. Symbolic representation: {r['symbolic_representation']}.\n\nInputs: {r['required_inputs']}\n\nConflicts: apply {', '.join(r['conflict_policies'])}; C01 hard constraints and C17 unknown/dedup semantics remain global.\n\n"
        for s in r['source_references']:
            header+=f"- {s['id']} ({s['source']}, {s['reference']}): {s['condition']} → {s['action']}\n"
        header+=f"\nMapped productions: {', '.join(r['rules']) or 'None'}. Tests/workflow evidence: {', '.join(r['tests']) or 'None'}. {r['verification']}.\n\n"
    (ROOT/'docs/KNOWLEDGE_COMPLETION_AUDIT.md').write_text(header)
    with (ROOT/'docs/UNIMPLEMENTED_FAMILY_INVENTORY.csv').open('w') as output:
        writer=csv.DictWriter(output,fieldnames=['id','title','module','classification','status','implementation_decision','required_inputs','justification']);writer.writeheader()
        for r in rows:
            if r['prior_status']=='not_implemented':writer.writerow({k:r[k] for k in writer.fieldnames})
    with (ROOT/'knowledge/executable_source_crosswalk.csv').open('w') as output:
        writer=csv.writer(output);writer.writerow(['rule','module','family','source_id','source_reference','kind','tests'])
        source={s['id']:s for s in read('source_rule_registry.json')};family={s:f['id'] for f in read('master_rules.json') for s in f['source_ids']}
        for name,m in read('executable_rule_map.json').items():
            for sid in m['source_ids']:writer.writerow([name,m['module'],family[sid],sid,source[sid]['reference'],m['kind'],'; '.join(m['tests'])])
    print(Counter(r['classification'] for r in rows))

if __name__=='__main__':main()
