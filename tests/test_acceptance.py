"""Executable interpretations of all 34 supplied acceptance scenarios; no fixtures of inferred output."""
import json
from app.facts import Answer
from app.engine import run
from app.consultation import Consultation
from app.candidates import enumerate_candidates
from app.data import ROOT,read
from app.explanations import why_not,provenance
from .conftest import verified

def keys(r):return {a['key'] for a in r['advice']}
def criteria(r,key):return [x for c in r['candidates'] for x in c['criteria'] if x['key']==key]

def test_T01(reason):
 r=reason({'spatial_goal':'higher','spatial_priority':'valuable'});assert 'ceiling-higher' in r['fired_rules'];assert criteria(r,'ceiling-direction')[0]['status']=='satisfied'
def test_T02(reason):
 r=reason({'spatial_goal':'higher_and_lower','spatial_priority':'valuable'});assert 'opposite-goals' in keys(r);assert not {'ceiling-higher','ceiling-lower'}&keys(r);assert all(x['status']=='unknown' for x in criteria(r,'ceiling-direction'))
def test_T03(reason):
 r=reason({'daylight_level':'low','theme':'luxury'});assert {'dim-light-review','dark-luxury'}<=keys(r);assert r['inputs']['theme']['value']=='luxury'
def test_T04(reason):
 r=reason({'room_type':'bathroom','gloss':'glossy','glare':'reflected'});assert {'reflected-glare','dark-gloss'}<=keys(r);assert all(c['status']=='provisional' for c in r['candidates']);assert criteria(r,'wet-slip')[0]['status']=='unknown'
def test_T05(reason):
 r=reason({'room_type':'bathroom','slip_suitability':'unsuitable','mood':'serene','mood_priority':'valuable'});assert not r['selected_ids'];assert all(c['status']=='rejected' for c in r['candidates'])
def test_T06(reason):
 r=reason({'room_type':'bathroom'});assert r['selected_ids'];assert all(c['status']=='provisional' for c in r['candidates']);assert any(q['key']=='slip_suitability' for q in r['questions'])
def test_T07(reason):
 r=reason({'excluded_family':'green','exclusion_scope':'changeable','theme':'tropical_natural'});assert r['selected_ids']==['B'];assert next(c for c in r['candidates'] if c['id']=='A')['status']=='rejected'
def test_T08():
 a={'room_type':Answer('room_type','living_room'),'theme':Answer('theme','tropical_natural'),'retained_wall':Answer('retained_wall','#137543'),'excluded_family':Answer('excluded_family','green'),'exclusion_scope':Answer('exclusion_scope','all')}
 candidates=enumerate_candidates(a,palettes=read('palette_library.json')['palettes'][:1]);r=run(a,candidates=candidates)
 assert all(c['colors']['wall']=='#137543' for c in r['candidates']);assert not r['selected_ids'];assert all(c['status']=='rejected' for c in r['candidates'])
def test_T09(reason):
 r=reason({'critical_boundary':'yes','boundary_visibility':'unsuitable','mood':'mellow','mood_priority':'valuable'});assert not r['selected_ids'];assert 'boundary-first' in keys(r)
def test_T10(candidates):
 s=Consultation();s.answer('room_type','living_room');r=s.evaluate(candidates=candidates);assert any(q['key']=='daylight_level' for q in r['questions']);s.skip('daylight_level');r=s.evaluate(candidates=candidates);assert not any(q['key']=='daylight_level' for q in r['questions']);assert 'dim-light-review' not in keys(r);assert not r['measures']
def test_T11(reason):
 r=reason({'window_orientation':'E'});assert 'east-west-inquiry' in keys(r);assert {'direct_sun','shading','occupancy_period'}<={q['key'] for q in r['questions']};assert 'sun-shading' not in keys(r)
def test_T12(reason):
 v={'indoor_lux':300,'outdoor_lux':10000};r=reason(v);assert r['measures'][0]['key']=='illuminance-ratio';r=reason({**v,**{k:'yes' for k in ['diffuse_sky','simultaneous','electric_off','horizontal']}});assert r['measures'][0]['key']=='daylight-factor' and r['measures'][0]['value']==3

def test_T13(reason):
 r=reason({'activity':'computer_work','retained_wall':'#FFFFFF'});assert 'computer-lrv' in keys(r);assert not any(f['key']=='measured_lrv' and f['status']=='known' for f in r['initial_facts'].values() if f['template']=='input')
def test_T14(reason):
 r=reason({'activity':'computer_work','measured_lrv':verified('measured_lrv',67)});assert 'computer-lrv' in keys(r);assert all(c['status']!='rejected' for c in r['candidates'])
def test_T15(reason):
 r=reason({'sample_difference':'yes'});assert 'metamerism-review' in keys(r);assert set(provenance('metamerism-review')['source_ids'])=={'B06-R026','B09-R020'}
def test_T16(reason):
 r=reason({'room_type':'bathroom','slip_suitability':'unsuitable'});cs=criteria(r,'wet-slip');assert len(cs)==3
 for c in r['candidates']:
  support=[x for x in r['support'] if x['candidate']==c['id'] and x['key']=='wet-slip'];assert {x['source'] for x in support}=={'B02-R011','B12-R013'};assert c['known']==1

def test_T17(candidates):
 s=Consultation();s.answer('room_type','living_room');s.answer('daylight_level','low');assert 'dim-light-review' in keys(s.evaluate(candidates=candidates));s.answer('daylight_level','high');assert 'dim-light-review' not in keys(s.evaluate(candidates=candidates))
def test_T18():
 a={'room_type':Answer('room_type','living_room'),'theme':Answer('theme','tropical_courtyard'),'retained_material':Answer('retained_material','timber'),'retained_floor':Answer('retained_floor','#604A34'),'courtyard_visible':Answer('courtyard_visible','yes')};r=run(a,candidates=enumerate_candidates(a,palettes=[])[:3]);assert {'retained-timber','courtyard-context'}<=keys(r);assert all(c['colors']['floor']=='#604A34' for c in r['candidates'])
def test_T19(reason):
 r=reason({'substrate_condition':'degraded','cleaning_frequency':'frequent'});assert {'substrate-repair','frequent-cleaning'}<=keys(r);assert all(x['status']=='unknown' for x in criteria(r,'substrate-ready'));assert criteria(r,'washability-check')
def test_T20():
 a={'room_type':Answer('room_type','living_room'),'daylight_level':Answer('daylight_level','low')};p={'id':'TEST','source_palette':0,'colors':['#111111','#EEEEEE']};r=run(a,candidates=enumerate_candidates(a,palettes=[p])[:-3]);chosen=next(c for c in r['candidates'] if c['id']==r['selected_ids'][0]);assert chosen['colors']['wall']=='#EEEEEE'
def test_T21(reason):
 r=reason({'local_safety_status':'unsuitable'});assert not r['selected_ids'];assert all(c['status']=='rejected' for c in r['candidates'])
def test_T22(reason):
 r=reason();assert all(c['status']!='rejected' for c in r['candidates']);assert 'difference-not-harmony' in keys(r)
def test_T23(candidates):
 a=run({'room_type':'bathroom'},candidates=candidates);b=run({'room_type':'office'},candidates=candidates);assert criteria(a,'wet-slip') and not criteria(b,'wet-slip');assert 'bath-finish' not in b['fired_rules']
def test_T24(reason):
 a=reason({'daylight_level':'low'});b=reason({'daylight_level':'low'});assert a['selected_ids']==b['selected_ids'];assert a['native_trace']==b['native_trace']
def test_T25(reason):
 r=reason({'room_type':'healthcare'});assert 'scope-referral' in keys(r);assert criteria(r,'professional-scope');assert all(c['status']=='provisional' for c in r['candidates'])
def test_T26(reason):
 r=reason({'budget':Answer('budget',status='skipped')});assert 'budget-review' not in keys(r);assert not any(f['key']=='life_cycle_cost' and f['status']=='known' for f in r['initial_facts'].values() if f['template']=='input')
def test_T27(reason):
 r=reason({'pattern_scale':'fine','viewing_distance_m':2});assert {'fine-pattern','distance-review'}<=keys(r)
def test_T28(reason):
 r=reason({'room_type':'bathroom','daylight_level':'low'});phase=next(x for x in r['phases'] if x['phase']=='infer');agenda=phase['agenda'];assert len({x['salience'] for x in agenda})>1;assert agenda[0]['salience']==max(x['salience'] for x in agenda);assert r['native_trace'].index('bath-finish:')<r['native_trace'].index('dim-light-review:')
def test_T29(reason):
 r=reason({'room_type':'bathroom','slip_suitability':'unsuitable'});assert all(q['reason'] and q['rule'] for q in r['questions']);why=why_not(r,'A');assert why['status']=='rejected';assert any(x['key']=='wet-slip' and x['status']=='unsatisfied' for x in why['criteria'])
def test_T30(reason):
 r=reason({'excluded_family':'green','exclusion_scope':'all'});assert r['selected_ids']==['B']
def test_T31(reason):
 r=reason({'cct_k':3000});assert any(q['key']=='cri_ra' for q in r['questions']);assert 'rendering-independent' in keys(r);assert not any(f['key']=='cri_ra' and f['status']=='known' for f in r['initial_facts'].values() if f['template']=='input')
def test_T32():
 c=enumerate_candidates({},palettes=read('palette_library.json')['palettes'][:1]);adapted=[x for x in c if x.origin=='adapted'];assert adapted and adapted[0].parent=='B03-P001';assert any('Added ivory' in e for e in adapted[0].edits)
def test_T33(reason):
 r=reason();c=r['candidates'][0];assert criteria(r,'mood-fit')[0]['status']=='unknown';assert c['known']==0 and c['coverage']==0 and c['optional']==0;assert c['assurance']['level']=='insufficient'
def test_T34(reason):
 r=reason({'local_safety_status':'unsuitable','mood':'serene','mood_priority':'valuable','theme':'tropical_natural'});assert not r['selected_ids'];assert all(c['status']=='rejected' for c in r['candidates'])

def test_all_original_scenarios_have_tests():
 cases=json.loads((ROOT/'tests/acceptance_cases.json').read_text());assert all('test_'+c['id'] in globals() for c in cases)
