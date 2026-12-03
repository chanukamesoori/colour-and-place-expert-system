"""Offline, dependency-free SVG/HTML documentation rendering."""
import csv
import html
import io
import json
import textwrap
from .data import ROOT
from .knowledge_graph import dependency_analysis

COLORS={'input':'#326879','fact':'#688673','rule':'#365846','family':'#94613f','source':'#777080','policy':'#9a6831','recommendation':'#357b68','rejection':'#aa4e49'}


def svg_document(title, body, width, height):
    return f'<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{html.escape(title,quote=True)}" viewBox="0 0 {width} {height}" width="{width}" height="{height}"><title>{html.escape(title)}</title><defs><marker id="arrow" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0L8 4L0 8" fill="#82958a"/></marker></defs><rect width="100%" height="100%" fill="#f8f6ef"/>{body}</svg>'


def text(x,y,value,size=14,color='#283d32'):
    return f'<text x="{x}" y="{y}" fill="{color}" font-family="DejaVu Sans, sans-serif" font-size="{size}" xml:space="preserve">{html.escape(str(value))}</text>'


def cards_svg(title, sections, width=1200, connectors=True):
    """Wrapped exact expressions; no semantic paraphrasing of rule conditions."""
    body=text(32,46,title,25);y=76
    for label,content in sections:
        lines=[]
        for line in str(content).splitlines():
            lines.extend(textwrap.wrap(line,width=128,replace_whitespace=False,drop_whitespace=False) or [''])
        h=60+len(lines)*20
        body+=f'<rect x="24" y="{y}" width="{width-48}" height="{h}" rx="12" fill="#ffffff" stroke="#d8dfd4"/>'
        body+=text(44,y+29,label,16,'#365846')
        body+=''.join(text(44,y+55+i*20,line,13) for i,line in enumerate(lines))
        y+=h+24
        if connectors:body+=f'<path d="M{width//2} {y-23}V{y-4}" stroke="#82958a" marker-end="url(#arrow)"/>'
    return svg_document(title,body,width,y+10)


def rule_svg(rule, model):
    related=[e['target'] if e['source']==rule['id'] else e['source'] for e in model['dependencies'] if rule['id'] in (e['source'],e['target'])]
    refs='\n'.join(f"{s['id']} · {s['source']} · {s['reference']}" for s in rule['references']) or 'No application source branch mapping; policy/engineering or isolated seed.'
    return cards_svg(rule['name'],[
        ('IDENTITY & PRIORITY',f"{rule['id']}\n{rule['source_file']} · CLIPS module {rule['clips_module']} · salience {rule['salience']} · {rule['status']}\n{rule['scope']} environment"),
        ('IF · implicit AND between top-level conditional elements','\n'.join(rule['conditions'])),
        ('THEN · exact actions, including procedural control','\n'.join(rule['actions'])),
        ('PROVENANCE',refs+'\nPolicies: '+', '.join(rule['mapping'].get('policies',[]))),
        ('POTENTIALLY RELATED RULES · template overlap, not execution order','\n'.join(sorted(set(related))) or 'None'),
        ('INTERPRETATION LIMITS','\n'.join(rule['unresolved']) or 'Syntax preserved. Slot compatibility, reachability and domain truth are not established by static analysis.')])


def graph_svg(nodes, edges, title):
    """Complete static atlas, arranged by node type with native SVG titles."""
    types=list(dict.fromkeys(n['type'] for n in nodes))
    positions={};body=text(30,40,title,24)
    for col,kind in enumerate(types):
        group=sorted((n for n in nodes if n['type']==kind),key=lambda n:n['label'])
        body+=text(30+col*350,80,f'{kind.upper()} · {len(group)}',16)
        for row,n in enumerate(group):positions[n['id']]=(30+col*350,105+row*46)
    for e in edges:
        if e['source'] not in positions or e['target'] not in positions:continue
        x,y=positions[e['source']];xx,yy=positions[e['target']]
        sx=x+320 if xx>x else x if xx<x else x+160
        ex=xx if xx>x else xx+320 if xx<x else xx+160
        sy=y+17 if xx!=x else y+34 if yy>y else y
        ey=yy+17 if xx!=x else yy if yy>y else yy+34
        body+=f'<path d="M{sx} {sy}L{ex} {ey}" stroke="#aab7aa" opacity="0.22" fill="none" marker-end="url(#arrow)"><title>{html.escape(e["type"])}</title></path>'
    for n in nodes:
        x,y=positions[n['id']]
        body+=f'<g><title>{html.escape(n["id"]+": "+n["label"])}</title><rect x="{x}" y="{y}" width="320" height="34" rx="{17 if n["type"] in {"input","fact"} else 4}" fill="{COLORS.get(n["type"],"#365846")}"/>'
        body+=text(x+9,y+22,n['label'][:43],12,'#ffffff')+'</g>'
    height=max((p[1] for p in positions.values()),default=100)+75
    return svg_document(title,body,max(800,len(types)*350+40),height)


def overview_sections(model):
    c=model['counts']
    return [
        ('KNOWLEDGE BASE',f"{c['sources']} source records → {c['families']} consolidated families → {c['application_rules']} application productions\n{c['seed_rules']} additional illustrative productions are isolated in seed.clp; not loaded in consultations."),
        ('FACTS → RULE MATCHING','Typed input facts + candidate/swatch data → native CLIPS pattern matching\nPython validates/imports data and performs deterministic colour arithmetic; CLIPS makes expert decisions.'),
        ('CONFLICT SET → AGENDA ORDER','Actual activations form the conflict set. CLIPS depth strategy and declared salience choose firing order.\nPython advances phases: elicit → infer → evaluate → complete → tally → rank → explain.'),
        ('RULE FIRING → NEW FACTS','Fired productions assert advice, questions, criteria, selections and assurance; ranking modifies tallies/cursors.\nNew facts can create or remove activations; native detailed traces record this forward-chaining cycle.'),
        ('DOMAIN CONFLICT RESOLUTION → RECOMMENDATIONS','Known essential failure → rejected. Unknown mandatory criterion → provisional. No aesthetic score rescues rejection.\nEligible before provisional → functional, valuable then optional satisfaction → stable candidate ID → up to three distinct alternatives.'),
        ('EXPLANATIONS & COVERAGE','Actual criteria and firing records join explicit source/policy mappings. Evidence coverage is not probability.\nFamily status: '+json.dumps(c['family_statuses'])+'\nSource branch status: '+json.dumps(c['branch_statuses'])),
        ('SCOPE','Forward chaining only; digital previews are conceptual. Source-page and professional validation remain pending.\nStatic graph edges are structural possibilities; only native fact-version evidence establishes observed support.')]


def timeline_svg(result, selected_order=None):
    total=max(1,result['firings']);offset=0
    body=text(30,38,'Native inference timeline',23)
    body+=text(30,65,'Position = actual firing order, not elapsed time. Phase bars use the complete firing counts.',13)
    for index,phase in enumerate(result['phases']):
        count=phase['firings'];y=100+index*58
        body+=text(30,y+17,phase['phase'],15)
        body+=text(30,y+36,f'Events {offset+1}–{offset+count}' if count else 'No firings',11)
        x=250+offset/total*880;w=max(1,count/total*880)
        body+=f'<rect x="250" y="{y}" width="880" height="26" rx="4" fill="#e5e9df"/><rect x="{x:.2f}" y="{y}" width="{w:.2f}" height="26" fill="#365846"/>'
        offset+=count
    if selected_order is not None:
        x=250+(selected_order-1)/total*880
        body+=f'<path d="M{x:.2f} 86V450" stroke="#a96536" stroke-width="3"/>'
        body+=text(250,480,f'Selected event: {selected_order} / {result["firings"]}',15)
    return svg_document('Actual native firing order by phase',body,1200,510)


def hierarchy_svg(model):
    rows=[(0,'Knowledge Base · actual source modules; repeated rules are references, not extra productions')]
    rules={r['name']:r for r in model['rules'] if r['scope']=='application'}
    coverage={c['id']:c for c in model['coverage']}
    for module in model['modules']:
        rows.append((1,f"{module['module']} · {module['families']} families · {module['linked_sources']}/{module['source_records']} sources linked · {module['mapped_productions']} distinct mapped productions"))
        for family in (f for f in model['families'] if f['module']==module['module']):
            c=coverage[family['id']]
            rows.append((2,f"{family['id']} · {family['title']} · {c['status']}"))
            for name in c['rules']:
                rows.append((3,f"{rules[name]['id']} · {rules[name]['status']}"))
                for sid in rules[name]['mapping'].get('source_ids',[]):
                    if sid in family['source_ids']:rows.append((4,sid+' · explicit executable source link'))
            linked={s for name in c['rules'] for s in rules[name]['mapping'].get('source_ids',[])}
            for sid in family['source_ids']:
                if sid not in linked:rows.append((3,sid+' · source evidence only; no executable branch link'))
    mapped={n for c in model['coverage'] for n in c['rules']}
    rows.append((1,'Application engineering/policy productions without family mappings'))
    rows.extend((2,r['id']) for r in model['rules'] if r['scope']=='application' and r['name'] not in mapped)
    rows.append((1,'Isolated seed environment · no application coverage credit'))
    rows.extend((2,r['id']) for r in model['rules'] if r['scope']=='seed')
    body=text(30,40,'Knowledge hierarchy',25)
    for i,(level,label) in enumerate(rows):
        y=80+i*29;x=35+level*42
        if level:body+=f'<path d="M{x-24} {y-25}V{y-5}H{x-6}" stroke="#aab7aa" fill="none"/>'
        body+=text(x,y,label,13)
    return svg_document('Complete knowledge hierarchy',body,1800,len(rows)*29+110)


def inventory_csv(model):
    output=io.StringIO()
    fields=['Executable rule ID','CLIPS rule name','Source file','Module','CLIPS module','Environment','Salience','IF conditions','THEN actions','Facts read','Facts asserted','Facts modified','Facts retracted','Related knowledge family IDs','Related source rule IDs','Conflict policy IDs','Implementation status','Source reference','Explanation','Unresolved constructs']
    writer=csv.DictWriter(output,fields);writer.writeheader()
    for r in model['rules']:
        writes=lambda op: '; '.join(sorted({w['template'] for w in r['writes'] if w['operation']==op}))
        values=[r['id'],r['name'],r['source_file'],r['module'],r['clips_module'],r['scope'],r['salience'], '\n'.join(r['conditions']),'\n'.join(r['actions']),
                json.dumps(r['reads']),writes('assert'),writes('modify'),writes('retract'),'; '.join(r['mapping'].get('families',[])),
                '; '.join(r['mapping'].get('source_ids',[])),'; '.join(r['mapping'].get('policies',[])),r['status'],
                '; '.join(s['id']+': '+s['reference'] for s in r['references']),r['explanation'],'\n'.join(r['unresolved'])]
        writer.writerow(dict(zip(fields,values)))
    return output.getvalue()


def graph_html(model, nodes=None, edges=None, title='Complete rule network'):
    payload=dict(nodes=model['nodes'] if nodes is None else nodes, edges=model['edges'] if edges is None else edges, colors=COLORS)
    data=json.dumps(payload,ensure_ascii=False).replace('<','\\u003c').replace('>','\\u003e').replace('&','\\u0026')
    template=(ROOT/'app/assets/knowledge_graph.html').read_text()
    return template.replace('__TITLE__',html.escape(title)).replace('__DATA__',data)


def conflict_sections(model):
    sections=[('AGENDA ORDER IS SEPARATE','CLIPS depth strategy + salience order activations inside each phase. Priority 200 does not certify a candidate.\nSee exact production declarations in RULE_INVENTORY.csv.'),
              ('CANDIDATE GATES → RANKING','evaluate → complete: scoped criteria and mandatory gaps → create-tally → count-criterion\nKnown hard_safety/hard_client failure → rejected; mandatory unknown → provisional.\nconsider-candidate: eligible > provisional; functional > valuable > optional satisfaction; stable-ID enumeration breaks ties.\nselect-champion: requires room and a contextual brief, avoids duplicate parents/signatures; maximum three choices.\nassurance-* derives evidence qualifications independently of rejection.')]
    for p in model['policies']:
        rules=[r['name'] for r in model['rules'] if p['id'] in r['mapping'].get('policies',[])]
        sections.append((p['id']+' · '+p['title'],p['resolution']+'\nMapped rules: '+', '.join(rules)+'\n'+p['status']))
    return sections


def coverage_report(model):
    c=model['counts']; linked=sum(bool(b['rules']) for b in model['branches']); families=sum(bool(f['rules']) for f in model['coverage'])
    lines=['# Knowledge coverage audit','',f"Application productions: {c['application_rules']}; isolated seed: {c['seed_rules']}; visualized: {len(model['rules'])}/{c['all_rules']} (100%).",
           f"Families with any partial/advisory mapping: {families}/{c['families']} ({100*families/c['families']:.2f}%). Fully implemented families: 0/{c['families']} (0%).",
           f"Source branches with explicit partial/advisory executable links: {linked}/{c['sources']} ({100*linked/c['sources']:.2f}%). Deferred: {c['sources']-linked}/{c['sources']} ({100*(c['sources']-linked)/c['sources']:.2f}%).",
           '', 'These denominators measure different things. A mapped production does not implement every branch in its family. No family receives full implementation credit. Advisory is an executable advice action, not a verified physical specification.',
           '', '| Actual source module | Families | Partial | Advisory | Unimplemented | Linked / total source records | Distinct mapped productions |', '|---|---:|---:|---:|---:|---:|---:|']
    for m in model['modules']:
        lines.append(f"| {m['module']} | {m['families']} | {m.get('partially_implemented',0)} | {m.get('advisory_only',0)} | {m.get('not_implemented',0)} | {m['linked_sources']} / {m['source_records']} | {m['mapped_productions']} |")
    lines += ['', 'Productions can map to multiple families/modules; do not sum the last column to obtain the application rule count.', '', '## Every family', '', '| ID | Module | Status | Executable mappings |', '|---|---|---|---|']
    lines += [f"| {f['id']} | {f['module']} | {f['status']} | {', '.join(f['rules']) or 'None'} |" for f in model['coverage']]
    lines += ['', '## Every source branch', '', '| Source | Family | Status | Explicit rule links |', '|---|---|---|---|']
    lines += [f"| {b['id']} | {b['family']} | {b['status']} | {', '.join(b['rules']) or 'None'} |" for b in model['branches']]
    return '\n'.join(lines)+'\n'


def overview_pdf(sections):
    """Small vector PDF from the same overview content; standard PDF 1.4, no fonts/assets fetched."""
    commands=['0.97 0.96 0.94 rg 0 0 842 1100 re f']
    def draw(x,y,line,size):
        value=line.replace('→',' -> ').replace('·',' | ').encode('ascii','replace').decode().replace('\\','\\\\').replace('(','\\(').replace(')','\\)')
        commands.append(f'BT /F1 {size} Tf 0.16 0.24 0.2 rg {x} {y} Td ({value}) Tj ET')
    draw(35,1050,'Colour & Place | Knowledge base overview',24);y=1005
    for label,content in sections:
        draw(35,y,label,14);y-=25
        for line in content.replace('→',' -> ').splitlines():
            for wrapped in textwrap.wrap(line,110):
                draw(42,y,wrapped,11);y-=16
        y-=25
    stream='\n'.join(commands).encode()
    objects=[b'<< /Type /Catalog /Pages 2 0 R >>',b'<< /Type /Pages /Kids [3 0 R] /Count 1 >>',
             b'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 842 1100] /Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>',
             b'<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>',b'<< /Length '+str(len(stream)).encode()+b' >>\nstream\n'+stream+b'\nendstream']
    result=b'%PDF-1.4\n';offsets=[0]
    for i,obj in enumerate(objects,1):
        offsets.append(len(result));result+=f'{i} 0 obj\n'.encode()+obj+b'\nendobj\n'
    start=len(result);result+=f'xref\n0 {len(objects)+1}\n0000000000 65535 f \n'.encode()
    result+=b''.join(f'{o:010} 00000 n \n'.encode() for o in offsets[1:])
    result+=f'trailer\n<< /Size {len(objects)+1} /Root 1 0 R >>\nstartxref\n{start}\n%%EOF\n'.encode()
    return result
