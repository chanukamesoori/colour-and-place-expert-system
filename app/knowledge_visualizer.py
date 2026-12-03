"""Read-only knowledge exploration and optional capture of the current consultation."""
import json
import gzip
import streamlit as st
import streamlit.components.v1 as components
from .data import ROOT
from .knowledge_graph import build_model, dependency_analysis
from .graph_exports import graph_html, rule_svg, cards_svg, overview_sections, conflict_sections, inventory_csv, timeline_svg
from .inference_trace import native_events, observed_graph

EXPORTS=ROOT/'docs/knowledge_visualization'


@st.cache_data(show_spinner=False)
def cached_model(signature):
    return build_model()


def model_current():
    paths=[*sorted((ROOT/'clips').glob('*.clp')),*sorted((ROOT/'knowledge').glob('*.json')),ROOT/'knowledge/rule_crosswalk.csv']
    return cached_model(tuple((str(p),p.stat().st_mtime_ns,p.stat().st_size) for p in paths))


def svg_view(svg,height=600):
    components.html('<div style="overflow:auto;height:'+str(height-20)+'px">'+svg.replace('<svg ','<svg style="max-width:100%;height:auto" ',1)+'</div>',height=height,scrolling=True)


def render_graph(model,nodes=None,edges=None,title='Complete rule network'):
    content=graph_html(model,nodes,edges,title)
    components.html(content,height=920,scrolling=True)
    return content


def live_trace(session,model):
    from .evidence import bundle_hashes
    signature=json.dumps([session.snapshot(),bundle_hashes()],sort_keys=True)
    previous=st.session_state.get('visualizer_capture')
    if previous and previous['signature']!=signature:
        st.session_state.pop('visualizer_capture');previous=None
        st.info('The consultation changed. Capture a fresh trace to inspect the revised facts.')
    st.write('Capture the current answers and full candidate pool with native rule, fact and activation watches. This runs the existing engine and leaves the consultation unchanged.')
    if st.button('Capture current consultation trace',key='capture-knowledge-trace'):
        with st.spinner('Recording native CLIPS events for the current consultation…'):
            result=session.evaluate(trace_details=True)
            previous=dict(signature=signature,result=result,trace=native_events(result))
            st.session_state.visualizer_capture=previous
    mode=st.radio('Trace source',['Current consultation','Recorded demonstration'],horizontal=True,key='visualizer-trace-source')
    if mode=='Recorded demonstration':
        path=EXPORTS/'EXAMPLE_CONSULTATION.json.gz'
        if not path.exists():st.info('Run the documentation generator to create the demonstration.');return
        st.caption('Actual CLIPS execution of a fictional living-room brief. No physical evidence or sign-off was supplied.')
        result,trace=demo_trace(path.stat().st_mtime_ns)
    elif previous:
        result,trace=previous['result'],previous['trace']
    else:
        st.info('Capture a trace or choose the recorded demonstration. No current consultation trace has been invented.')
        return
    st.caption(trace['limitation'])
    cols=st.columns(4)
    for col,label,value in zip(cols,['Firings','Candidates evaluated','Rejected','Selected alternatives'],[len(trace['events']),len(result['candidates']),sum(c['status']=='rejected' for c in result['candidates']),len(result['selected_ids'])]):col.metric(label,value)
    st.dataframe([dict(phase=p['phase'],firings=p['firings'],initial_activations=p['activation_count'],agenda_snapshot_limit=p['snapshot_limit']) for p in result['phases']],hide_index=True,width='stretch')
    st.bar_chart([dict(phase=p['phase'],firings=p['firings']) for p in result['phases']],x='phase',y='firings',horizontal=True)
    st.caption('Phase timeline counts; event order below is the actual native firing sequence. Agenda snapshots retain their original 100-entry limit; detailed activation events are complete.')
    selected_phase=st.selectbox('Trace phase',['All']+[p['phase'] for p in result['phases']],key='trace-phase')
    events=[e for e in trace['events'] if selected_phase=='All' or e['phase']==selected_phase]
    query=st.text_input('Filter fired rule',key='trace-rule-filter')
    events=[e for e in events if query.lower() in e['rule'].lower()]
    if events:
        if st.session_state.get('visualizer-event-step',1)>len(events):
            st.session_state['visualizer-event-step']=1
        pos=st.number_input('Event step',min_value=1,max_value=len(events),value=1,step=1,key='visualizer-event-step')
        left,right=st.columns(2)
        def advance(delta):
            st.session_state['visualizer-event-step']=max(1,min(len(events),st.session_state['visualizer-event-step']+delta))
        left.button('Previous event',on_click=advance,args=(-1,),disabled=pos==1)
        right.button('Next event',on_click=advance,args=(1,),disabled=pos==len(events))
        e=events[pos-1]
        svg_view(timeline_svg(result,e['order']),300)
        st.subheader(f"Event {e['order']} · {e['rule']} · {e['phase']}")
        st.code(e['native'],language='text')
        with st.expander('Supporting fact versions',expanded=True):st.json(e['supporting_facts'])
        with st.expander('Actual asserted / retracted facts',expanded=True):st.json(e['changes'])
        with st.expander('Activation changes during this firing'):st.json([trace['activations'][i] for i in e['activations']])
        rule=next((r for r in model['rules'] if r['scope']=='application' and r['name']==e['rule']),None)
        if rule:
            with st.expander('Exact fired production and provenance'):
                st.code(rule['source_expression'],language='clips');st.json(rule['mapping'])
        st.dataframe([dict(order=x['order'],phase=x['phase'],rule=x['rule'],fact_changes=len(x['changes'])) for x in events[max(0,pos-6):pos+5]],hide_index=True,width='stretch')
    with st.expander('User input facts and final candidate decisions'):
        st.json(result['inputs'])
        st.dataframe([dict(id=c['id'],status=c['status'],rank=c['rank'],valuable=c['valuable'],optional=c['optional'],coverage=c['coverage']) for c in result['candidates']],hide_index=True,width='stretch')
        st.write('Selected alternatives, in CLIPS rank order:',result['selected_ids'])
        cid=st.selectbox('Inspect evaluated candidate',[c['id'] for c in result['candidates']],index=None,key='trace-candidate')
        if cid:st.json(next(c for c in result['candidates'] if c['id']==cid))
    if st.checkbox('Show observed execution graph',key='trace-observed-graph'):
        graph=observed_graph(trace,model)
        render_graph(model,graph['nodes'],graph['edges'],'Observed fact-version support for this run')
    st.download_button('Download full native event trace',result['native_trace'],'consultation-native-trace.txt','text/plain')
    if st.checkbox('Prepare complete JSON trace download',key='trace-prepare-json'):
        st.download_button('Download full structured trace',json.dumps(trace),'consultation-events.json','application/json')


@st.cache_resource(show_spinner=False)
def demo_trace(version):
    # Read-only shared demonstration; avoid copying a complete event history on every widget change.
    return tuple(json.loads(gzip.decompress((EXPORTS/name).read_bytes())) for name in ['EXAMPLE_CONSULTATION.json.gz','EXAMPLE_TRACE.json.gz'])


def page(session):
    model=model_current();c=model['counts']
    st.caption('COLOUR & PLACE / KNOWLEDGE ENGINEERING')
    st.title('Knowledge Base Visualizer')
    st.write('Explore the source evidence, exact productions and native inference behind a colour decision.')
    tabs=st.tabs(['Overview','Complete Rule Network','Knowledge Hierarchy','Rule Explorer','Dependency Graph','Conflict Resolution','Live Inference Trace','Coverage Audit'])
    with tabs[0]:
        cols=st.columns(4)
        for col,label,value in zip(cols,['Application productions','Knowledge families','Source records','Adopted policies'],[c['application_rules'],c['families'],c['sources'],c['policies']]):col.metric(label,value)
        st.caption(f"{c['seed_rules']} additional illustrative seed rules are isolated; {c['all_rules']} total flowcharts. {c['templates']} template declarations across both environments.")
        svg_view(cards_svg('Knowledge → inference → explanation',overview_sections(model)),700)
        st.dataframe(model['modules'],hide_index=True,width='stretch')
        for name in ['KNOWLEDGE_BASE_OVERVIEW.pdf','KNOWLEDGE_BASE_VISUAL_REPORT.md']:
            if (EXPORTS/name).exists():st.download_button('Download '+name,(EXPORTS/name).read_bytes(),name)
    with tabs[1]:
        from .knowledge_graph import domain_graph
        mode=st.selectbox('Network view',['Complete production and source network','Source provenance','Domain reasoning chain'])
        nodes=model['nodes'];edges=model['edges']
        if mode=='Source provenance':
            nodes=[n for n in nodes if n['type'] in {'book','source','family','rule'}]
            ids={n['id'] for n in nodes};edges=[e for e in edges if e['source'] in ids and e['target'] in ids and e['type'] in {'BOOK_CONTAINS_RECORD','SOURCE_SUPPORTS_FAMILY','FAMILY_IMPLEMENTED_BY_RULE','SOURCE_SUPPORTS_RULE'}]
        elif mode=='Domain reasoning chain':
            graph=domain_graph(model);nodes,edges=graph['nodes'],graph['edges']
        content=render_graph(model,nodes,edges,mode)
        st.download_button('Download complete interactive network',content,'COMPLETE_RULE_NETWORK.html','text/html')
    with tabs[2]:
        st.write('Actual source categories are preserved. A production can belong to several families; repeated references are not additional productions.')
        module=st.selectbox('Knowledge module',[m['module'] for m in model['modules']],key='visualizer-knowledge-module')
        families=[f for f in model['families'] if f['module']==module]
        fid=st.selectbox('Knowledge family',[f['id'] for f in families],format_func=lambda id:next(f['id']+' · '+f['title'] for f in families if f['id']==id))
        family=next(f for f in families if f['id']==fid);coverage=next(c for c in model['coverage'] if c['id']==fid)
        st.write('Implementation status:',coverage['status'])
        for name in coverage['rules']:
            rule=next(r for r in model['rules'] if r['name']==name and r['scope']=='application')
            with st.expander('Executable rule → '+name):
                st.code(rule['source_expression'],language='clips')
                st.write('Explicit source links in this family:',[s for s in rule['mapping']['source_ids'] if s in family['source_ids']])
        st.dataframe([dict(id=b['id'],source=b['source'],reference=b['reference'],status=next(x['status'] for x in model['branches'] if x['id']==b['id'])) for b in family['branches']],hide_index=True)
        with st.expander('Original family branches and wording'):st.json(family)
        st.download_button('Download complete hierarchy SVG',hierarchy_export(model),'KNOWLEDGE_HIERARCHY.svg','image/svg+xml')
    with tabs[3]:
        query=st.text_input('Search production name or exact expression',key='visualizer-rule-search')
        scope=st.selectbox('Rule environment',['application','seed','All'])
        rules=[r for r in model['rules'] if (scope=='All' or r['scope']==scope) and query.lower() in (r['name']+' '+r['source_expression']).lower()]
        if rules:
            rid=st.selectbox('Executable production',[r['id'] for r in rules])
            r=next(r for r in rules if r['id']==rid)
            st.caption(f"{r['source_file']} · CLIPS {r['clips_module']} · salience {r['salience']} · {r['status']}")
            svg=rule_svg(r,model);svg_view(svg)
            st.code(r['source_expression'],language='clips')
            with st.expander('Source mapping, conditions, actions and unresolved constructs'):st.json(r)
            st.download_button('Download this rule flowchart',svg,r['scope']+'--'+r['name'].replace('::','--')+'.svg','image/svg+xml')
        else:st.info('No matching productions.')
        st.download_button('Download complete rule inventory',inventory_csv(model),'RULE_INVENTORY.csv','text/csv')
        with st.expander('Every fact template and deffacts construct'):st.json(dict(templates=model['templates'],deffacts=model['deffacts']))
    with tabs[4]:
        st.write('Potential dependencies use explicit written/read templates. They do not prove matching slot values, reachable cycles or execution order.')
        graph_mode=st.radio('Dependency evidence',['Potential static relationships','Compatible slots and phases','Observed demonstration relationships'],horizontal=True)
        if graph_mode=='Compatible slots and phases':
            content=render_graph(model,[n for n in model['nodes'] if n['type']=='rule'],model['precise_dependencies'],'Slot/phase-compatible potential dependencies')
            st.caption('Fixed literal conflicts are excluded. Variable constraints, negation, OR and reachability remain conditional; this is not observed execution.')
        elif graph_mode=='Potential static relationships':
            content=render_graph(model,[n for n in model['nodes'] if n['type']=='rule'],model['dependencies'],'Potential rule dependencies')
            st.json(dependency_analysis(model),expanded=False)
        else:
            if (EXPORTS/'EXAMPLE_TRACE.json.gz').exists():
                _,trace=demo_trace((EXPORTS/'EXAMPLE_CONSULTATION.json.gz').stat().st_mtime_ns);graph=observed_graph(trace,model)
                content=render_graph(model,graph['nodes'],graph['edges'],'Observed support · fictional demonstration run')
                st.caption(trace['limitation'])
            else:content='';st.info('Generate the documentation to create demonstration evidence.')
        if content:st.download_button('Download this dependency graph',content,'dependency-graph.html','text/html')
    with tabs[5]:
        if st.checkbox('Show actual current conflict outcomes'):
            from .knowledge_graph import consultation_conflict_graph
            result=st.session_state.get('result')
            if result and result.get('consultation_id')==session.identifier:
                graph=consultation_conflict_graph(result);render_graph(model,graph['nodes'],graph['edges'],'Actual candidate constraints and outcomes')
            else:st.info('Evaluate the current consultation first to inspect actual outcomes.')
        st.write('Agenda ordering schedules firings. Domain policies decide rejection, provisional status and ranking. These are separate mechanisms.')
        policy=st.selectbox('Conflict policy',[p['id'] for p in model['policies']])
        p=next(p for p in model['policies'] if p['id']==policy);st.subheader(p['title']);st.write(p['resolution']);st.caption(p['status'])
        st.dataframe([dict(rule=r['name'],file=r['source_file'],salience=r['salience'],kind=r['mapping'].get('kind')) for r in model['rules'] if policy in r['mapping'].get('policies',[])],hide_index=True,width='stretch')
        svg_view(cards_svg('Candidate gates and ranking',conflict_sections(model)[:2]),460)
        st.download_button('Download all policy relationships',cards_svg('Conflict resolution map',conflict_sections(model),connectors=False),'CONFLICT_RESOLUTION_MAP.svg','image/svg+xml')
    with tabs[6]:live_trace(session,model)
    with tabs[7]:
        linked=sum(bool(b['rules']) for b in model['branches']);mapped=sum(bool(f['rules']) for f in model['coverage'])
        st.write(f"Visualized productions: {c['all_rules']}/{c['all_rules']} (100%). Families with any partial/advisory mapping: {mapped}/{c['families']} ({100*mapped/c['families']:.2f}%). Explicitly linked source branches: {linked}/{c['sources']} ({100*linked/c['sources']:.2f}%).")
        st.write(f"Fully implemented families: 0/{c['families']} (0%). Visualization completeness does not mean complete knowledge implementation.")
        status=st.selectbox('Coverage status',['All','partially_implemented','advisory_only','not_implemented'])
        st.dataframe([x for x in model['coverage'] if status=='All' or x['status']==status],hide_index=True,width='stretch')
        st.dataframe(model['branches'],hide_index=True,width='stretch')
        st.caption('No deferred source families are hidden. See the downloadable report for all source rows and denominator definitions.')
        if (EXPORTS/'KNOWLEDGE_COVERAGE_REPORT.md').exists():st.download_button('Download coverage report',(EXPORTS/'KNOWLEDGE_COVERAGE_REPORT.md').read_bytes(),'KNOWLEDGE_COVERAGE_REPORT.md')


def hierarchy_export(model):
    from .graph_exports import hierarchy_svg
    return hierarchy_svg(model)
