from pathlib import Path
import hashlib,json
import pytest
from app.engine import environment,run
from app.data import read,ROOT
from app.facts import Answer
from app.consultation import Consultation
from app.candidates import enumerate_candidates
from app.report import report_json,report_html
from .conftest import verified

def test_rule_map():
    env=environment();mapping=read('executable_rule_map.json');families={x['id'] for x in read('master_rules.json')};sources={x['id'] for x in read('source_rule_registry.json')}
    assert {r.name for r in env.rules()}==set(mapping)
    assert {p for m in mapping.values() for p in m['policies']}=={f'C{i:02}' for i in range(1,21)}
    for rule in mapping.values():assert set(rule['families'])<=families and set(rule['source_ids'])<=sources

def test_original_evidence_intact():
    hashes=json.loads((ROOT/'artifacts/evidence_sha256.json').read_text())
    for path,checksum in hashes.items():assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==checksum

def test_full_catalogue():
    r=run({'room_type':'living_room','theme':'tropical_natural','daylight_level':'low'})
    assert {c['parent'] for c in r['candidates'] if c['origin']!='generated'}=={p['id'] for p in read('palette_library.json')['palettes']}
    assert len(r['selected_ids'])==3
    assert all(next(c for c in r['candidates'] if c['id']==i)['status']!='rejected' for i in r['selected_ids'])

def test_unknown_room_no_choices(candidates):
    assert run({},candidates=candidates)['selected_ids']==[]
    assert run({'room_type':'living_room'},candidates=candidates)['selected_ids']==[]

def test_eligible_ahead_of_better_aesthetic(reason):
    evidence=[dict(candidate='B',scene=scene,status='satisfied',reference='Synthetic review') for scene in ['day','evening']]
    r=reason({'critical_boundary':'no','local_safety_status':verified('local_safety_status'),'daylight_level':'low'},reviews=evidence)
    assert r['selected_ids'][0]=='B'
    assert next(c for c in r['candidates'] if c['id']=='B')['status']=='eligible'

def test_duplicate_criteria_absent(reason):
    r=reason({'room_type':'bathroom','moisture_exposure':'wet','slip_suitability':'unsuitable'})
    for c in r['candidates']:
        scopes=[(x['key'],x['surface'],x['scene']) for x in c['criteria']]
        assert len(scopes)==len(set(scopes))

def test_same_colours_not_duplicate_choices(reason,candidates):
    candidates[1].colors=candidates[0].colors.copy()
    r=reason(candidates=candidates)
    assert len(r['selected_ids'])==2

@pytest.mark.parametrize('answer',[
 Answer('slip_suitability','verified_suitable'),Answer('measured_lrv',50),Answer('room_depth_m',float('nan')),Answer('room_depth_m',-1),Answer('room_depth_m',True),Answer('retained_wall','<script>'),Answer('theme','(assert (evil))'),Answer('no_such_key','yes'),Answer('theme','rustic','assumed')])
def test_validation_rejects(answer):
    with pytest.raises(ValueError):answer.validated()

def test_untrusted_reference_is_only_data(reason):
    a=Answer('local_safety_status','verified_suitable',provenance='manufacturer',reference='\") (assert (hacked)) <script>')
    r=reason({'local_safety_status':a})
    assert 'hacked' in report_json(r)
    html=report_html(r);assert '<script>' not in html and '&lt;script&gt;' in html

def test_restore_and_back(candidates):
    s=Consultation();s.answer('room_type','bathroom');s.answer('theme','luxury');s.skip('daylight_level')
    restored=Consultation.restore(s.export());assert restored.export()==s.export()
    s.back();assert 'daylight_level' not in s.answers
    s.reset();assert not s.answers and not s.history

def test_conflicting_reviews_rejected(reason):
    with pytest.raises(ValueError):reason(reviews=[dict(candidate='A',scene='day',status='satisfied',reference='x')]*2)

def test_explicit_unknown_is_not_reasked(reason):
    r=reason({'daylight_level':Answer('daylight_level',status='unknown')})
    assert not any(q['key']=='daylight_level' for q in r['questions'])
    assert 'dim-light-review' not in r['fired_rules']

@pytest.mark.parametrize('hex_color,family',[('#FF0000','red'),('#F08000','orange'),('#FFFF00','yellow'),('#00FF00','green'),('#0000FF','blue'),('#800080','purple'),('#777777','neutral')])
def test_lab_categories_for_primary_swatches(reason,candidates,hex_color,family):
    candidates[0].colors={k:hex_color for k in candidates[0].colors}
    r=reason({'excluded_family':family,'exclusion_scope':'all'},candidates=candidates[:1])
    assert 'classify-'+family in r['fired_rules']
    assert r['candidates'][0]['status']=='rejected'

def test_offline_engine_uses_no_network(monkeypatch,reason):
    import socket
    def forbidden(*args,**kwargs):raise AssertionError('Runtime attempted a network connection')
    monkeypatch.setattr(socket,'create_connection',forbidden)
    monkeypatch.setattr(socket.socket,'connect',forbidden)
    r=reason({'room_type':'bathroom'})
    assert r['next_question'] and r['compiled_rules']>0

def test_ambiguous_hue_is_unknown(reason,candidates):
    candidates[0].colors['wall']='#361948'
    r=reason({'excluded_family':'purple','exclusion_scope':'all'},candidates=candidates[:1])
    assert 'classify-ambiguous' in r['fired_rules']
    outcome=next(x for x in r['candidates'][0]['criteria'] if x['key']=='essential-exclusion' and x['surface']=='wall')
    assert outcome['status']=='unknown'
    assert r['candidates'][0]['status']=='provisional'

def test_depth_screen_requires_single_sided_layout(reason):
    r=reason({'room_depth_m':7,'window_head_height_m':2})
    assert 'deep-room' not in r['fired_rules']
    r=reason({'room_depth_m':7,'window_head_height_m':2,'window_arrangement':'single_sided'})
    assert 'deep-room' in r['fired_rules']

def test_original_seed_compiles_and_fires():
    import clips
    e=clips.Environment();e.load(str(ROOT/'clips/seed.clp'));e.reset()
    e.find_template('room').assert_fact(id=clips.Symbol('demo'),**{'ceiling-goal':clips.Symbol('higher')})
    assert e.run()==2
    assert any(f.template.name=='advice' and str(f['family'])=='MR-045' for f in e.facts())

def test_fact_contract_identifiers(candidates):
    session=Consultation();session.answer('room_type','living_room');session.answer('retained_floor','#604A34')
    r=session.evaluate(candidates=[])
    for item in r['inputs'].values():
        assert {'consultation_id','scope','scope_id','key','value','status','provenance'}<=item.keys()
        assert item['consultation_id']==session.identifier
    assert r['inputs']['retained_floor']['scope']=='surface'
    assert r['inputs']['retained_floor']['scope_id']=='floor'
