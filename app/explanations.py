"""Presentation joins to immutable evidence, never invented reasoning."""
from .data import read

def provenance(rule):
    mapping=read('executable_rule_map.json').get(rule,{})
    registry={s['id']:s for s in read('source_rule_registry.json')}
    books=read('source_index.json')
    return {**mapping,'rule':rule,'sources':[{**registry[s], 'book':books[registry[s]['source']]['intro']} for s in mapping.get('source_ids',[])]}

def why_not(result,candidate_id):
    c=next(c for c in result['candidates'] if c['id']==candidate_id)
    return {'status':c['status'],'criteria':[x for x in c['criteria'] if x['status']!='satisfied'],'rank':c['rank'],'ranking':result['ranking'],'scores':{'valuable':c['valuable'],'optional':c['optional']},'selection_note':'At most one arrangement per parent palette; stable ID resolves tied scores. Unknowns are never satisfaction.'}

def firing_events(result):
    """Parse native watch output for presentation only, never infer a conclusion."""
    import re
    events=[];offset=0
    phases=[(p['phase'],p.get('firings',0)) for p in result['phases']]
    limits=[]
    for name,count in phases:
        offset+=count;limits.append((offset,name))
    for index,match in enumerate(re.finditer(r'FIRE\s+(\d+)\s+(\S+):\s*([^\n]*)',result['native_trace']),1):
        events.append({'order':index,'phase':next((n for limit,n in limits if index<=limit),'unrecorded'),'rule':match[2],'native_activation':match[3],'matched_fact_ids':re.findall(r'f-(\d+)',match[3])})
    return events


def reasoning_summary(result):
    snapshots=[a for p in result['phases'] for a in p['agenda']]
    return {
      'recorded_facts':len(result['inputs']),
      'matched_rules_in_snapshots':len({a['rule'] for a in snapshots}),
      'snapshot_activations':len(snapshots),
      'fired_rules':len(result['fired_rules']),
      'firings':result['firings'],
      'evaluated':len(result['candidates']),
      'rejected':sum(c['status']=='rejected' for c in result['candidates']),
      'selected':len(result['selected_ids'])}
