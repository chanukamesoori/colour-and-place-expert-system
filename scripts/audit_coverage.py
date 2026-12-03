"""Conservative implementation audit; source prose is never converted to rules."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def read(name):return json.loads((ROOT/'knowledge'/name).read_text())
def write(name,data):(ROOT/'knowledge'/name).write_text(json.dumps(data,indent=2)+'\n')

def main():
    mapping=read('executable_rule_map.json');families=read('master_rules.json');rows=[];branches=[]
    for family in families:
        rules=[name for name,r in mapping.items() if family['id'] in r['families']]
        linked={s for name in rules for s in mapping[name]['source_ids']}
        kinds={mapping[name]['kind'] for name in rules}
        status='partially_implemented' if kinds-{'advisory'} else 'advisory_only' if rules else 'not_implemented'
        # A family link alone does not establish any executable source branch.
        for branch in family['branches']:
            names=[name for name in rules if branch['id'] in mapping[name]['source_ids']]
            mode='executable_advisory' if names and all(mapping[n]['kind']=='advisory' for n in names) else 'partial_executable' if names else 'deferred'
            branches.append({'id':branch['id'],'family':family['id'],'status':mode,'rules':names,'tests':sorted({t for n in names for t in mapping[n]['tests']}),'limitation':'Prototype operationalization of the stated trigger; source wording, applicability and professional validation still require review.' if names else 'No executable branch link; retained as evidence only. Requires explicit scoped predicates and an inference test before implementation credit.'})
        rows.append({'id':family['id'],'module':family['module'],'status':status,'rules':rules,'linked_source_branches':sorted(linked),'deferred_source_branches':[b['id'] for b in family['branches'] if b['id'] not in linked],'tests':sorted({t for n in rules for t in mapping[n]['tests']}),'reason':'Only the listed scoped triggers and branches are represented; no full-family completion claimed.' if rules else 'Deferred: no production or tested workflow mapping. Original source remains inspectable in the library.','validation':'pending independent source-page and professional review'})
    write('coverage_register.json',rows);write('branch_coverage_register.json',branches)
    policies=[]
    for p in read('conflict_policies.json'):
        rules=[n for n,r in mapping.items() if p['id'] in r['policies']]
        policies.append({'id':p['id'],'rules':rules,'mode':'executable_guard_or_evaluation' if any(mapping[n]['kind']=='evaluation' or mapping[n]['module']=='ranking' for n in rules) else 'executable_inquiry_or_advisory','status':'scoped prototype implementation; not all source-family branches','tests':sorted({t for n in rules for t in mapping[n]['tests']})})
    write('policy_implementation.json',policies)
    from collections import Counter
    summary={'families':dict(Counter(r['status'] for r in rows)),'branches':dict(Counter(r['status'] for r in branches)),'productions':len(mapping),'rule_kinds':dict(Counter(r['kind'] for r in mapping.values())),'policies':len(policies),'fully_implemented_families':0}
    write('implementation_summary.json',summary);print(json.dumps(summary,indent=2))
if __name__=='__main__':main()
