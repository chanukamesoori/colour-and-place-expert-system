"""Evidence-backed knowledge inventory; no inference or candidate decisions."""
import csv
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path
from .clips_parser import parse, inspect_rule
from .data import ROOT


def rule_id(name, scope='application'):
    return f'rule:{scope}:{name if "::" in name else "MAIN::"+name}'


def build_model(root=ROOT):
    def read(name):
        return json.loads((root/'knowledge'/name).read_text())
    mapping = read('executable_rule_map.json')
    families, sources = read('master_rules.json'), read('source_rule_registry.json')
    coverage = {x['id']:x for x in read('coverage_register.json')}
    branches = {x['id']:x for x in read('branch_coverage_register.json')}
    policies = read('conflict_policies.json')
    parsed, templates, deffacts, rules, issues = [], [], [], [], []
    hashes = {}
    for path in sorted((root/'clips').glob('*.clp')):
        source = path.read_text()
        filename = str(path.relative_to(root))
        hashes[filename] = hashlib.sha256(path.read_bytes()).hexdigest()
        scope = 'seed' if path.name == 'seed.clp' else 'application'
        for expr in parse(source):
            parsed.append((expr, source, filename, scope))
            if expr.head in {'deftemplate','deffacts'}:
                row = dict(name=expr.children[1].value, source_file=filename, scope=scope,
                           expression=expr.raw(source))
                (templates if expr.head == 'deftemplate' else deffacts).append(row)
            elif expr.head not in {'defrule','defmodule','deffunction','defglobal'}:
                issues.append(f'{filename}: unresolved top-level construct {expr.head}')
    for expr, source, filename, scope in parsed:
        if expr.head != 'defrule':
            continue
        name = expr.children[1].value
        detail = inspect_rule(expr, source, {t['name'] for t in templates if t['scope']==scope}, {e.children[1].value for e,_,_,s in parsed if s==scope and e.head=='deffunction'})
        m = mapping.get(name, {}) if scope == 'application' else {}
        status = 'advisory_only' if m.get('kind') == 'advisory' else 'partially_implemented' if m else 'illustrative_seed'
        row = dict(id=rule_id(name,scope), name=name, source_file=filename, scope=scope,
                   module=m.get('module',Path(filename).stem), clips_module=name.split('::')[0] if '::' in name else 'MAIN',
                   status=status, mapping=m, **detail)
        row['books'] = sorted({s.split('-')[0] for s in m.get('source_ids',[])})
        row['references'] = [s for s in sources if s['id'] in m.get('source_ids',[])]
        row['explanation'] = m.get('validation','Isolated illustrative seed; excluded by app.engine.environment. No application coverage credit.')
        rules.append(row)
    application = {r['name'] for r in rules if r['scope']=='application'}
    if application != set(mapping):
        issues.append('Rule-map mismatch: '+str(sorted(application ^ set(mapping))))
    crosswalk = list(csv.DictReader((root/'knowledge/rule_crosswalk.csv').open(encoding='utf-8-sig')))
    if {(x['master_id'],x['source_rule_id']) for x in crosswalk} != {(f['id'],s) for f in families for s in f['source_ids']}:
        issues.append('Source crosswalk disagrees with family membership')
    nodes, edges = {}, {}
    def node(id, label, type, **extra):
        if id in nodes:
            raise ValueError('Duplicate graph identifier: '+id)
        nodes[id] = dict(id=id,label=label,type=type,**extra)
    def edge(a,b,type,evidence,**extra):
        key = json.dumps([a,b,type,evidence],sort_keys=True)
        id = 'edge:'+hashlib.sha256(key.encode()).hexdigest()[:24]
        edges[id] = dict(id=id,source=a,target=b,type=type,evidence=evidence,**extra)
    for bid,book in read('source_index.json').items():
        node('book:'+bid,bid,'book',module='Reference sources',books=[bid],status='source_evidence',detail=book)
    for f in families:
        node('family:'+f['id'],f['id']+' · '+f['title'],'family',module=f['module'],
             status=coverage[f['id']]['status'],books=sorted({s.split('-')[0] for s in f['source_ids']}),detail=f)
    for s in sources:
        node('source:'+s['id'],s['id'],'source',module=s['source_module'],books=[s['source']],status=branches[s['id']]['status'],detail=s)
    for p in policies:
        node('policy:'+p['id'],p['id']+' · '+p['title'],'policy',module='Conflict policies',books=[],status='scoped_policy',detail=p)
    for t in templates:
        kind = 'input' if t['name'] in {'input','parameter','candidate','swatch','review','room','phase','cursor','champion'} else 'fact'
        node(f"fact:{t['scope']}:{t['name']}",t['name'],'input' if kind=='input' else 'fact',module='Fact templates',books=[],status='schema',scope=t['scope'],detail=t)
    for source in sources:
        edge('book:'+source['source'],'source:'+source['id'],'BOOK_CONTAINS_RECORD','knowledge/source_index.json:'+source['source'])
    for f in families:
        for sid in f['source_ids']:
            edge('source:'+sid,'family:'+f['id'],'SOURCE_SUPPORTS_FAMILY','knowledge/master_rules.json:'+f['id'])
    for r in rules:
        node(r['id'],r['name'],'rule',module=r['module'],books=r['books'],status=r['status'],scope=r['scope'],detail=r)
        for fid in r['mapping'].get('families',[]):
            edge('family:'+fid,r['id'],'FAMILY_IMPLEMENTED_BY_RULE','knowledge/executable_rule_map.json:'+r['name'],qualification='Scoped partial/advisory mapping only')
        for sid in r['mapping'].get('source_ids',[]):
            edge('source:'+sid,r['id'],'SOURCE_SUPPORTS_RULE','knowledge/executable_rule_map.json:'+r['name'])
        for pid in r['mapping'].get('policies',[]):
            edge('policy:'+pid,r['id'],'POLICY_GOVERNS_RULE','knowledge/executable_rule_map.json:'+r['name'])
        for pattern in r['reads']:
            edge(f"fact:{r['scope']}:{pattern['template']}",r['id'],'FACT_REQUIRED_BY_RULE',pattern['expression'],context=pattern['context'],qualification='Structural pattern; NOT means absence, OR is alternative')
        for write in r['writes']:
            et={'assert':'RULE_ASSERTS_FACT','modify':'RULE_MODIFIES_FACT','retract':'RULE_RETRACTS_FACT','duplicate':'RULE_ASSERTS_FACT'}[write['operation']]
            edge(r['id'],f"fact:{r['scope']}:{write['template']}",et,write['expression'])
            if write['template'] in {'chosen','advice','support'} and write['operation']=='assert':
                oid='outcome:'+r['id']+':'+hashlib.sha256(write['expression'].encode()).hexdigest()[:12]
                if oid not in nodes:
                    kind='rejection' if write['template']=='support' else 'recommendation'
                    node(oid,('Rejection support' if kind=='rejection' else 'Selection' if write['template']=='chosen' else 'Advisory')+' · '+r['name'],kind,
                         module=r['module'],books=r['books'],status=r['status'],scope=r['scope'],detail=write)
                edge(r['id'],oid,'RULE_SUPPORTS_RECOMMENDATION' if kind=='recommendation' else 'RULE_SUPPORTS_REJECTION',write['expression'],qualification='Potential output expression, not a recorded consultation result')
    dependencies = []
    for producer in rules:
        for consumer in rules:
            if producer['scope'] != consumer['scope']:
                continue
            common = sorted({w['template'] for w in producer['writes']} & {r['template'] for r in consumer['reads']})
            if common:
                dependencies.append(dict(source=producer['id'],target=consumer['id'],type='POTENTIAL_TEMPLATE_DEPENDENCY',
                                         templates=common,evidence='Shared written/read template; slot compatibility, phases, negation and reachability not solved'))
    module_rows=[]
    for module in sorted({f['module'] for f in families}):
        fs=[f for f in families if f['module']==module]
        ss={s for f in fs for s in f['source_ids']}
        rs={r['id'] for r in rules for f in fs if f['id'] in r['mapping'].get('families',[])}
        linked=sum(bool(branches[s]['rules']) for s in ss)
        counts=Counter(coverage[f['id']]['status'] for f in fs)
        module_rows.append(dict(module=module,families=len(fs),source_records=len(ss),linked_sources=linked,
                                source_link_percent=round(100*linked/len(ss),2),mapped_productions=len(rs),**counts))
    return dict(schema_version='1.0',rules=rules,templates=templates,deffacts=deffacts,
                families=families,sources=sources,books=read('source_index.json'),policies=policies,
                coverage=list(coverage.values()),branches=list(branches.values()),modules=module_rows,
                nodes=list(nodes.values()),edges=list(edges.values()),dependencies=dependencies,
                issues=issues,hashes=hashes,precise_dependencies=compatible_dependencies(rules),
                counts=dict(application_rules=len(application),seed_rules=len(rules)-len(application),all_rules=len(rules),
                            templates=len(templates),families=len(families),sources=len(sources),policies=len(policies),
                            family_statuses=dict(Counter(x['status'] for x in coverage.values())),
                            branch_statuses=dict(Counter(x['status'] for x in branches.values()))))


def dependency_analysis(model):
    """Tarjan SCC on conservative template edges, not a proof of runtime loops."""
    ids={r['id'] for r in model['rules']}
    adjacency={i:set() for i in ids}
    incoming={i:set() for i in ids}
    for e in model['dependencies']:
        adjacency[e['source']].add(e['target']);incoming[e['target']].add(e['source'])
    indices,low,stack,onstack,components={},{},[],set(),[]
    def visit(v):
        indices[v]=low[v]=len(indices);stack.append(v);onstack.add(v)
        for w in sorted(adjacency[v]):
            if w not in indices:
                visit(w);low[v]=min(low[v],low[w])
            elif w in onstack:low[v]=min(low[v],indices[w])
        if low[v]==indices[v]:
            component=[]
            while True:
                w=stack.pop();onstack.remove(w);component.append(w)
                if w==v:break
            components.append(sorted(component))
    for v in sorted(ids):
        if v not in indices:visit(v)
    return dict(potential_cycles=[c for c in components if len(c)>1 or c[0] in adjacency[c[0]]],
                isolated=sorted(v for v in ids if not adjacency[v] and not incoming[v]),
                terminal=sorted(v for v in ids if not adjacency[v]))


def compatible_dependencies(rules):
    """Conservative slot/phase refinement; variable predicates are never guessed."""
    order={name:i for i,name in enumerate(['elicit','infer','evaluate','complete','tally','rank','explain'])}
    def literals(expression):
        expr=parse(expression)[0];out={}
        for slot in expr.children[1:]:
            if slot.children and len(slot.children)==2:
                value=slot.children[1].value
                if value and not any(x in value for x in '?&|:~'):
                    out[slot.head]=value
        return out
    def phase(rule):
        return next((literals(x['expression']).get('name') for x in rule['reads'] if x['template']=='phase'),None)
    edges=[]
    for a in rules:
        for b in rules:
            if a['scope']!=b['scope']:continue
            pa,pb=phase(a),phase(b)
            if pa in order and pb in order and order[pa]>order[pb]:continue
            matches=[]
            for write in a['writes']:
                for read in b['reads']:
                    if write['template']!=read['template']:continue
                    left,right=literals(write['expression']),literals(read['expression'])
                    if any(left[k]!=right[k] for k in left.keys()&right.keys()):continue
                    matches.append(dict(template=write['template'],producer_literals=left,consumer_literals=right,conditional_context=read['context']))
            if matches:
                edges.append(dict(source=a['id'],target=b['id'],type='POTENTIAL_COMPATIBLE_DEPENDENCY',templates=sorted({x['template'] for x in matches}),evidence='No conflicting fixed slot values; phase order compatible. Variable constraints, negation, OR alternatives and reachability are still conditional, not observed execution.',constraints=matches))
    return edges


def domain_graph(model):
    """Actual intermediate-template and domain production links, not a decorative flowchart."""
    templates={'input','contextual-observation','design-requirement','design-strategy','candidate','swatch','criterion','unresolved-requirement','tally','chosen','assurance'}
    rules={r['id'] for r in model['rules'] if r['scope']=='application' and any(w['template'] in {'contextual-observation','design-requirement','design-strategy','criterion','chosen'} for w in r['writes'])}
    nodes=[n for n in model['nodes'] if n['id'] in rules or n['id'] in {'fact:application:'+t for t in templates}]
    ids={n['id'] for n in nodes};edges=[e for e in model['edges'] if e['source'] in ids and e['target'] in ids]
    return dict(nodes=nodes,edges=edges)


def consultation_conflict_graph(result):
    """Render actual criterion outcomes for selected candidates and one rejected alternative."""
    chosen=[c for c in result['candidates'] if c['id'] in result['selected_ids']]
    rejected=next((c for c in result['candidates'] if c['status']=='rejected'),None)
    if rejected:chosen.append(rejected)
    nodes=[];edges=[]
    for c in chosen:
        cid='decision:'+c['id'];nodes.append(dict(id=cid,label=c['id']+' · '+c['status'],type='recommendation',module='Actual decisions',status=c['status'],books=[],detail=c))
        for i,x in enumerate(c['criteria']):
            xid=cid+':criterion:'+str(i)
            nodes.append(dict(id=xid,label=x['key']+' · '+x['status'],type='fact',module=x['priority'],status=x['status'],books=[],detail=x))
            edges.append(dict(source=xid,target=cid,type='OBSERVED_CRITERION_OUTCOME',evidence=x['reason']))
    return dict(nodes=nodes,edges=edges)
