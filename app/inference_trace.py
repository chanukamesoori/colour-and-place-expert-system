"""Read native watch events. Only fact-version consumption establishes an edge."""
import re
from .clips_parser import parse
from .knowledge_graph import rule_id


def records(text):
    """Split native records outside strings/lists (references may contain newlines)."""
    current=[];depth=0;quoted=False;escaped=False
    for line in text.splitlines(keepends=True):
        if depth==0 and not quoted and current:
            yield ''.join(current).strip();current=[]
        current.append(line)
        for char in line:
            if escaped:
                escaped=False
            elif quoted and char=='\\':
                escaped=True
            elif char=='"':
                quoted=not quoted
            elif not quoted:
                depth += (char=='(')-(char==')')
    if current:yield ''.join(current).strip()


def native_events(result):
    detailed='@@PHASE ' in result['native_trace']
    facts={str(k):{'record':v,'version':0,'producer':None} for k,v in result.get('initial_facts',{}).items()}
    versions={k:0 for k in facts}
    last_records={k:v['record'] for k,v in facts.items()}
    events=[];activations=[];control=[];unresolved=[];edges=[];phase='unrecorded';current=None
    phase_limits=[];offset=0
    for p in result.get('phases',[]):
        offset+=p.get('firings',0);phase_limits.append((offset,p['phase']))
    for raw in records(result['native_trace']):
        if not raw:continue
        if raw.startswith('@@PHASE '):
            phase=raw.split()[1];current=None;continue
        if raw=='@@CONTROL':current=None;continue
        fire=re.fullmatch(r'FIRE\s+(\d+)\s+(\S+):\s*(.*)',raw,re.S)
        if fire:
            order=len(events)+1
            if not detailed:phase=next((p for limit,p in phase_limits if order<=limit),'unrecorded')
            supports=[]
            for fid in re.findall(r'f-(\d+)',fire[3]):
                entry=facts.get(fid) if detailed else (facts.get(fid) if fid in result.get('initial_facts',{}) else None)
                supports.append(dict(fact_id=fid,**entry) if entry else dict(fact_id=fid,unavailable=True))
                if detailed and entry and entry['producer']:
                    previous=events[entry['producer']-1]
                    edges.append(dict(source=rule_id(previous['rule']),target=rule_id(fire[2]),
                        type='OBSERVED_EXECUTION_DEPENDENCY',from_event=previous['order'],to_event=order,
                        fact_id=fid,version=entry['version'],evidence='Native assertion/update followed by positive fact ID in FIRE basis'))
            current=dict(order=order,rule=fire[2],phase=phase,native=raw,basis=fire[3],supporting_facts=supports,changes=[],activations=[])
            events.append(current);continue
        fact=re.fullmatch(r'(==>|<==)\s+f-(\d+)\s+(.*)',raw,re.S)
        if fact:
            op='assert' if fact[1]=='==>' else 'retract';fid=fact[2]
            try:
                expr=parse(fact[3])
                if len(expr)!=1 or not expr[0].children:raise ValueError('Expected one fact')
                slots={slot.head:' '.join(v.raw(fact[3]) for v in slot.children[1:]) for slot in expr[0].children[1:] if slot.children}
                abbreviated=any(x.value=='...' for x in expr[0].children)
                prior=last_records.get(fid,{})
                if abbreviated:
                    slots={**prior.get('slots',{}),**slots}
                record={'fact_id':int(fid),'template':expr[0].head,'expression':fact[3],
                        'slots':slots,'native_abbreviated':abbreviated,
                        'slot_reconstruction':'prior native slots + changed slots' if abbreviated else 'full native assertion'}
                if abbreviated and not prior.get('slots'):
                    record['slot_reconstruction']='unavailable prior full slots'
            except ValueError as exc:
                unresolved.append({'raw':raw,'reason':str(exc)});continue
            if op=='assert':
                versions[fid]=versions.get(fid,-1)+1
                facts[fid]=dict(record=record,version=versions[fid],producer=current['order'] if current else None)
                last_records[fid]=record
            else:facts.pop(fid,None)
            change=dict(operation=op,version=versions.get(fid,0),**record)
            if current is not None:current['changes'].append(change)
            else:control.append(dict(phase=phase,**change))
            continue
        activation=re.fullmatch(r'(==>|<==)\s+Activation\s+(-?\d+)\s+(\S+):\s*(.*)',raw,re.S)
        if activation:
            row=dict(operation='add' if activation[1]=='==>' else 'remove',salience=int(activation[2]),
                     rule=activation[3],basis=activation[4],phase=phase,after_event=current['order'] if current else None,raw=raw)
            activations.append(row)
            if current is not None:current['activations'].append(len(activations)-1)
            continue
        unresolved.append(dict(raw=raw,reason='Unrecognized watch record'))
    return dict(detailed=detailed,events=events,activations=activations,control_changes=control,edges=edges,unresolved=unresolved,
                limitation='Positive fact-version support only. Negative/test CE support and causal necessity are not proven. Modify appears as native retract/assert. Legacy traces lack intermediate facts and observed dependency edges.')


def observed_graph(trace, model):
    ids={rule_id(e['rule']) for e in trace['events']}
    grouped={}
    for e in trace['edges']:
        key=(e['source'],e['target'])
        if key not in grouped:grouped[key]=dict(source=key[0],target=key[1],type=e['type'],evidence=[],count=0)
        grouped[key]['count']+=1
        grouped[key]['evidence'].append({k:e[k] for k in ['from_event','to_event','fact_id','version']})
    return dict(nodes=[n for n in model['nodes'] if n['id'] in ids],edges=list(grouped.values()))
