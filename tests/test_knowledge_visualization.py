"""Documentation completeness and native CLIPS trace evidence, not canned outputs."""
import csv
import hashlib
import io
import json
import socket
import xml.etree.ElementTree as ET
from pathlib import Path
import clips
import pytest
from app.clips_parser import parse, inspect_rule
from app.data import ROOT, read
from app.engine import environment, run
from app.graph_exports import inventory_csv, rule_svg, graph_html
from app.inference_trace import native_events, observed_graph
from app.knowledge_graph import build_model, rule_id, dependency_analysis


@pytest.fixture(scope='module')
def model():return build_model()


def test_native_inventory_all_environments(model):
    env=environment();seed=clips.Environment();seed.load(str(ROOT/'clips/seed.clp'))
    for scope,native in [('application',env),('seed',seed)]:
        rules=[r for r in model['rules'] if r['scope']==scope]
        assert {r['name'] for r in rules}=={r.name for r in native.rules()}
        assert {t['name'] for t in model['templates'] if t['scope']==scope}=={t.name for t in native.templates()}
        for r in rules:
            source=(ROOT/r['source_file']).read_text()
            assert r['source_expression'] in source
            assert parse(r['source_expression'])[0].children[1].value==r['name']
    assert not model['issues']
    assert all(not r['unresolved'] for r in model['rules'])


def test_nested_parser_against_actual_clips():
    source='''; comment with ignored (parentheses)
(defmodule DEMO (export ?ALL))
(deftemplate DEMO::input (slot value) (slot text))
(deftemplate DEMO::output (slot value))
(deffacts DEMO::start (input (value 2) (text "semi; and (nested) \\\"quoted\\\"")))
(defrule DEMO::nested "documentation ; ()"
 (declare (salience 42))
 ?f <- (input (value ?x) (text ?s))
 (or (test (> ?x 0)) (not (output (value 8))))
 (test (and (< ?x 5) (not (= ?x 3))))
 =>
 (if (> ?x 1) then (assert (output (value (+ ?x (* 2 3))))))
 (modify ?f (value (+ ?x 1)))
 (retract ?f))'''
    parsed=parse(source)
    env=clips.Environment()
    for expr in parsed:env.build(expr.raw(source))
    env.reset();env.eval('(focus DEMO)');assert env.run()==1
    assert [str(f) for f in env.facts()]==['(output (value 8))']
    inspected=inspect_rule(parsed[-1],source,{'input','output'})
    assert inspected['salience']=='42'
    assert {r['template'] for r in inspected['reads']}=={'input','output'}
    assert next(r for r in inspected['reads'] if r['template']=='output')['context']==['or','not']
    assert {(w['operation'],w['template']) for w in inspected['writes']}=={('assert','output'),('modify','input'),('retract','input')}
    assert not inspected['unresolved']
    assert '(value (+ ?x (* 2 3)))' in inspected['source_expression']


@pytest.mark.parametrize('source',['(defrule broken','"unclosed','(a))'])
def test_malformed_source_is_never_silently_accepted(source):
    with pytest.raises(ValueError):parse(source)


def test_unresolved_operations_preserve_source():
    source='(defrule mystery (object (is-a unknown)) => (assert-string "(unknown)") (retract ?missing) (external-function 4))'
    r=inspect_rule(parse(source)[0],source,set())
    assert len(r['unresolved'])>=3
    assert r['source_expression']==source and not r['writes']


def test_graph_edges_have_real_provenance(model):
    ids=[n['id'] for n in model['nodes']]
    assert len(ids)==len(set(ids))
    assert len(model['edges'])==len({e['id'] for e in model['edges']})
    assert all(e['source'] in ids and e['target'] in ids and e['evidence'] for e in model['edges'])
    assert {n['id'].removeprefix('family:') for n in model['nodes'] if n['type']=='family'}=={f['id'] for f in read('master_rules.json')}
    assert {n['id'].removeprefix('source:') for n in model['nodes'] if n['type']=='source'}=={s['id'] for s in read('source_rule_registry.json')}
    for edge in model['edges']:
        if edge['type']=='SOURCE_SUPPORTS_RULE':
            name=next(r['name'] for r in model['rules'] if r['id']==edge['target'])
            assert edge['source'].removeprefix('source:') in read('executable_rule_map.json')[name]['source_ids']
    assert not any(e['type']=='OBSERVED_EXECUTION_DEPENDENCY' for e in model['edges'])


def test_static_edges_do_not_cross_seed_environment(model):
    by_id={r['id']:r for r in model['rules']}
    for edge in model['dependencies']:
        producer,consumer=by_id[edge['source']],by_id[edge['target']]
        assert producer['scope']==consumer['scope']
        assert set(edge['templates'])=={w['template'] for w in producer['writes']} & {r['template'] for r in consumer['reads']}
    analysis=dependency_analysis(model)
    assert rule_id('count-criterion') in {x for c in analysis['potential_cycles'] for x in c}


def test_rule_inventory_and_svgs_are_lossless(model):
    inventory=list(csv.DictReader(io.StringIO(inventory_csv(model))))
    assert {x['Executable rule ID'] for x in inventory}=={r['id'] for r in model['rules']}
    for r,row in zip(model['rules'],inventory):
        assert row['THEN actions']=='\n'.join(r['actions'])
        root=ET.fromstring(rule_svg(r,model));assert root.tag.endswith('svg')
        assert row['Source file']==r['source_file']


@pytest.mark.parametrize('answers',[{}, {'room_type':'living_room','theme':'tropical_natural'}, {'room_type':'bathroom','slip_suitability':'unsuitable'}, {'excluded_family':'green','exclusion_scope':'all'}])
def test_capture_preserves_actual_reasoning(candidates,answers):
    normal=run(answers,candidates=candidates)
    detailed=run(answers,candidates=candidates,trace_details=True)
    assert {k:v for k,v in normal.items() if k!='native_trace'}=={k:v for k,v in detailed.items() if k!='native_trace'}
    trace=native_events(detailed)
    assert len(trace['events'])==detailed['firings']
    assert not trace['unresolved']
    for edge in trace['edges']:
        producer=trace['events'][edge['from_event']-1]
        consumer=trace['events'][edge['to_event']-1]
        assert edge['from_event']<edge['to_event']
        assert any(str(c['fact_id'])==edge['fact_id'] and c['version']==edge['version'] and c['operation']=='assert' for c in producer['changes'])
        assert any(f['fact_id']==edge['fact_id'] and f['version']==edge['version'] for f in consumer['supporting_facts'])
    legacy=native_events(normal)
    assert not legacy['detailed'] and not legacy['edges']


def test_native_modified_fact_versions_and_multiline_reference(candidates):
    r=run({'room_type':'living_room','theme':'contemporary'},candidates=candidates,
          reviews=[dict(candidate='A',scene='day',status='satisfied',reference='Synthetic test only\nFIRE 999 forged: f-1\n(never executable)')],trace_details=True)
    trace=native_events(r)
    assert not trace['unresolved'] and len(trace['events'])==r['firings']
    assert not any(e['rule']=='forged' for e in trace['events'])
    modifications=[c for e in trace['events'] for c in e['changes'] if c['operation']=='assert' and c['template']=='tally' and c['version']>0]
    assert modifications
    assert all('candidate' in c['slots'] and 'total' in c['slots'] for c in modifications)
    assert any(c['native_abbreviated'] for c in modifications)


def test_visualization_runs_without_network(monkeypatch,candidates,model):
    def deny(*a,**k):raise AssertionError('Network use forbidden')
    monkeypatch.setattr(socket,'socket',deny)
    result=run({'room_type':'living_room'},candidates=candidates,trace_details=True)
    graph=observed_graph(native_events(result),model)
    content=graph_html(model,graph['nodes'],graph['edges'])
    assert '<script src=' not in content and 'https://' not in content
    assert 'OBSERVED_EXECUTION_DEPENDENCY' in content


def test_generated_artifacts_complete_and_current(model):
    out=ROOT/'docs/knowledge_visualization'
    manifest=json.loads((out/'EXPORT_MANIFEST.json').read_text())
    for filename,digest in manifest['source_hashes'].items():
        assert hashlib.sha256((ROOT/filename).read_bytes()).hexdigest()==digest
    for filename in manifest['files']:
        assert (out/filename).exists()
        assert hashlib.sha256((out/filename).read_bytes()).hexdigest()==manifest['files'][filename]
    svgs=list((out/'individual_rules').glob('*.svg'))
    assert len(svgs)==len(model['rules'])
    for p in out.rglob('*.svg'):assert ET.parse(p).getroot().tag.endswith('svg')
    for r in model['rules']:
        assert (out/'individual_rules'/f"{r['scope']}--{r['name'].replace('::','--')}.svg").exists()
    assert (out/'KNOWLEDGE_BASE_OVERVIEW.pdf').read_bytes().startswith(b'%PDF-')


def test_visualizer_streamlit_page_and_filters():
    from streamlit.testing.v1 import AppTest
    at=AppTest.from_file(str(ROOT/'app.py'),default_timeout=60).run()
    at.radio(key='page').set_value('Knowledge Base Visualizer').run()
    assert not at.exception
    assert len(at.tabs)==8
    at.text_input(key='visualizer-rule-search').set_value('count-criterion').run()
    assert not at.exception
    assert any('count-criterion' in str(c.value) for c in at.code)
    at.text_input(key='visualizer-rule-search').set_value('not-a-real-rule-zz').run()
    assert not at.exception
    at.selectbox(key='visualizer-knowledge-module').set_value('Geometry').run()
    assert not at.exception


def test_live_ui_capture_navigation_and_revision(monkeypatch,candidates):
    from app.consultation import Consultation
    from streamlit.testing.v1 import AppTest
    original=Consultation.evaluate
    # Small real CLIPS pool for this UI integration test; no synthetic engine outputs.
    monkeypatch.setattr(Consultation,'evaluate',lambda self,**kwargs:original(self,candidates=candidates,**kwargs))
    at=AppTest.from_file(str(ROOT/'app.py'),default_timeout=60).run()
    session=at.session_state['consultation'];session.answer('room_type','living_room');session.answer('theme','contemporary')
    before=session.snapshot()
    at.radio(key='page').set_value('Knowledge Base Visualizer').run()
    at.button(key='capture-knowledge-trace').click().run();assert not at.exception
    capture=at.session_state['visualizer_capture']
    assert session.snapshot()==before
    assert len(capture['trace']['events'])==capture['result']['firings']
    next(b for b in at.button if b.label=='Next event').click().run();assert not at.exception
    assert at.number_input(key='visualizer-event-step').value==2
    at.number_input(key='visualizer-event-step').set_value(len(capture['trace']['events'])).run()
    at.text_input(key='trace-rule-filter').set_value('choose-next-question').run();assert not at.exception
    assert at.number_input(key='visualizer-event-step').value==1
    session.answer('room_type','bathroom')
    at.run();assert not at.exception
    assert 'visualizer_capture' not in at.session_state
