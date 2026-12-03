"""Native correctness and chained domain counterexamples; synthetic evidence only."""
import clips,pytest
from app.engine import environment,run
from app.consultation import Consultation
from app.candidates import enumerate_candidates,Candidate
from app.facts import Answer
S=clips.Symbol

def test_assurance_boundary_and_transition():
 e=environment();t=e.find_template('tally').assert_fact(candidate=S('A'),parent=S('A'),seq=0)
 e.find_template('phase').assert_fact(name=S('explain'))
 for known,unknown,expected in [(0,0,'insufficient'),(1,0,'conditional'),(1,1,'limited'),(0,1,'insufficient')]:
  t.modify_slots(known=known,**{'mandatory-unknown':unknown});e.run()
  assert [str(f['level']) for f in e.facts() if f.template.name=='assurance']==[expected]

def test_duplicates_merge_without_votes_and_keep_sources():
 e=environment();e.find_template('candidate').assert_fact(id=S('A'),parent=S('A'),seq=0,signature='x')
 for rule in ['source-a','source-b']:
  e.find_template('criterion').assert_fact(candidate=S('A'),key=S('same'),priority=S('valuable'),status=S('satisfied'),rule=S(rule),reason='Synthetic duplicated evidence')
 for phase in ['complete','tally']:
  f=e.find_template('phase').assert_fact(name=S(phase));e.run();f.retract()
 assert len([f for f in e.facts() if f.template.name=='criterion'])==1
 assert next(f['valuable'] for f in e.facts() if f.template.name=='tally')==1
 assert {str(f['rule']) for f in e.facts() if f.template.name=='criterion-origin'}=={'source-a','source-b'}

def test_unrepresented_mandatory_requirement_has_unknown_criterion():
 e=environment();e.find_template('candidate').assert_fact(id=S('A'),parent=S('A'),seq=0,signature='x')
 e.find_template('design-requirement').assert_fact(key=S('unsupported'),**{'criterion-key':S('unsupported')},goal=S('unknown'),priority=S('hard_client'),rule=S('synthetic'),reason='Not assessed')
 for phase in ['complete','tally']:
  f=e.find_template('phase').assert_fact(name=S(phase));e.run();f.retract()
 assert next(str(f['status']) for f in e.facts() if f.template.name=='tally')=='provisional'

def test_priority_normalization_before_tally():
 e=environment();e.find_template('candidate').assert_fact(id=S('A'),parent=S('A'),seq=0,signature='x')
 e.find_template('criterion').assert_fact(candidate=S('A'),key=S('essential'),priority=S('essential'),status=S('unsatisfied'),rule=S('synthetic'),reason='Synthetic')
 for phase in ['complete','tally']:
  f=e.find_template('phase').assert_fact(name=S(phase));e.run();f.retract()
 assert next(str(f['status']) for f in e.facts() if f.template.name=='tally')=='rejected'

def test_failed_review_survives_preference_and_restore():
 s=Consultation();s.answer('room_type','living_room');s.answer('theme','contemporary');s.record_review('GEN-001','day','unsatisfied','Synthetic regression only')
 event=s.review_history[0].copy();s.answer('mood','serene')
 s=Consultation.restore(s.snapshot());r=s.evaluate(candidates=[c for c in enumerate_candidates(s.answers) if c.id=='GEN-001'])
 assert r['candidates'][0]['status']=='rejected' and s.review_history[0]==event
 s.answer('floor_material','stone');assert not s.reviews
 assert s.review_states()[0]['state']=='requires_reassessment'
 assert s.review_history[0]==event

def test_review_reassessment_retains_history():
 s=Consultation();s.record_review('GEN-001','day','unsatisfied','Synthetic failure');s.record_review('GEN-001','day','satisfied','Synthetic reassessment')
 assert len(s.review_history)==2
 assert [r['state'] for r in s.review_states()]==['superseded','active']
 assert len(s.reviews)==1
 s.clear_reviews();assert not s.reviews and len(s.review_history)==3

def test_task_strategy_changes_downstream_ranking():
 vivid=Candidate('A','A','generated',dict(wall='#FF0000',ceiling='#FFFFFF',floor='#00FF00',accent='#FF00FF'),[],'Synthetic vivid')
 quiet=Candidate('B','B','generated',dict(wall='#D9D9D3',ceiling='#F3EEE3',floor='#85837C',accent='#777777'),[],'Synthetic quiet')
 r=run(dict(room_type='office',activity='concentration',mood='energetic',mood_priority='valuable'),candidates=[vivid,quiet])
 assert r['selected_ids'][0]=='B'
 assert {'derive-task-restraint','select-restrained-base','evaluate-task-field'}<=set(r['fired_rules'])
 assert r['strategies'] and r['requirements']
 assert r['candidates'][1]['functional']==1

def test_light_strategy_evaluates_ceiling_separately(candidates):
 r=run(dict(room_type='bedroom',daylight_level='low'),candidates=candidates)
 assert {'observe-limited-daylight','derive-brightness-support','select-light-surface-strategy','light-base','ceiling-light-support'}<=set(r['fired_rules'])
 assert next(x for x in r['candidates'][2]['criteria'] if x['key']=='ceiling-light-support')['status']=='unsatisfied'

@pytest.mark.parametrize('goal',['wider','narrower','deeper','shorter','grounded','higher','lower','higher_and_lower'])
def test_every_essential_spatial_goal_has_native_outcome(goal,candidates):
 r=run(dict(room_type='living_room',spatial_goal=goal,spatial_priority='essential'),candidates=candidates)
 requirements=[x for x in r['requirements'] if x['priority']=='hard_client']
 assert requirements
 for c in r['candidates']:
  for req in requirements:assert any(x['key']==req['criterion-key'] and x['surface']==req['surface'] and x['priority']=='hard_client' for x in c['criteria'])

def test_anchor_rejection_even_for_custom_candidate(candidates):
 r=run(dict(room_type='living_room',theme='contemporary',retained_floor='#123456'),candidates=candidates)
 assert not r['selected_ids'] and all(c['status']=='rejected' for c in r['candidates'])
 assert 'evaluate-retained-anchor' in r['fired_rules']

def test_omitted_grounded_permutation_and_source_order():
 p=dict(id='SYNTHETIC',source_palette=0,colors=['#222222','#999999','#FFFFFF'])
 pool=enumerate_candidates({},palettes=[p])[:-3]
 reverse=enumerate_candidates({},palettes=[{**p,'colors':list(reversed(p['colors']))}])[:-3]
 assert {c.id for c in pool}=={c.id for c in reverse}
 target=dict(wall='#999999',ceiling='#FFFFFF',floor='#222222',accent='#999999')
 assert any(c.colors==target for c in pool)
 r=run(dict(room_type='living_room',spatial_goal='grounded',spatial_priority='essential'),candidates=pool)
 assert r['selected_ids']
 assert all(c['status']!='rejected' for c in r['candidates'] if c['id'] in r['selected_ids'])

def test_full_palette_proposal_bound_and_stable_anchor_identity():
 p=dict(id='TEST',source_palette=0,colors=['#222222','#999999','#FFFFFF','#FF0000'])
 pool=enumerate_candidates({},palettes=[p])[:-3]
 assert len(pool)<=36 and len({tuple(c.colors.values()) for c in pool})==len(pool)

def test_legacy_review_migration():
 payload={'schema_version':'1.1','consultation_id':'legacy','answers':{},'reviews':[dict(candidate='GEN-001',scene='day',status='unsatisfied',reference='Synthetic legacy review')]}
 s=Consultation.restore(payload);s.answer('mood','serene')
 r=s.evaluate(candidates=[c for c in enumerate_candidates(s.answers) if c.id=='GEN-001'])
 assert r['candidates'][0]['status']=='rejected'

UPGRADE_SCENARIOS=[
 dict(room_type='bedroom',daylight_level='low'),
 dict(room_type='office',activity='concentration',mood='energetic',mood_priority='valuable'),
 dict(room_type='living_room',retained_material='timber',retained_floor='#604A34'),
 dict(room_type='living_room',retained_material='stone',retained_wall='#DDDDDD'),
 dict(room_type='living_room',spatial_goal='wider',spatial_priority='essential'),
 dict(room_type='living_room',spatial_goal='higher_and_lower',spatial_priority='essential'),
 dict(room_type='living_room',colour_relationship='complementary',composition_priority='valuable',mood='serene',mood_priority='valuable'),
 dict(room_type='living_room',mood='serene'),
 dict(room_type='living_room',direct_sun='yes',shading='none'),
 dict(room_type='living_room',cct_k=3000,cri_ra=80),
 dict(room_type='living_room',exterior_reflection='vegetation'),
 dict(room_type='living_room',theme='contemporary'),
]

def integrity_firings():
 import re
 from app.engine import TraceRouter
 e=environment();router=TraceRouter();e.add_router(router);e.eval('(watch rules)')
 e.find_template('candidate').assert_fact(id=S('A'),parent=S('A'),signature='x',seq=0)
 e.find_template('design-requirement').assert_fact(key=S('missing'),**{'criterion-key':S('missing')},goal=S('unsupported'),priority=S('hard_client'),rule=S('synthetic'),reason='Synthetic missing requirement')
 for rule,status in [('a','satisfied'),('b','unsatisfied')]:
  e.find_template('criterion').assert_fact(candidate=S('A'),key=S('duplicate'),priority=S('essential'),status=S(status),rule=S(rule),reason='Synthetic duplicate')
 for phase in ['complete','tally','explain']:
  f=e.find_template('phase').assert_fact(name=S(phase));e.run();f.retract()
 t=next(f for f in e.facts() if f.template.name=='tally')
 f=e.find_template('phase').assert_fact(name=S('explain'))
 t.modify_slots(known=0,**{'mandatory-unknown':0});e.run()
 t.modify_slots(known=1);e.run()
 assert len([f for f in e.facts() if f.template.name=='assurance'])==1
 return set(re.findall(r'FIRE\s+\d+\s+(\S+):',''.join(router.parts)))

def test_every_added_production_has_native_witness(candidates):
 from app.data import read
 fired=integrity_firings()
 for values in UPGRADE_SCENARIOS:fired.update(run(values,candidates=candidates)['fired_rules'])
 assert set(read('reasoning_upgrade_changes.json')['new_rules'])<=fired

def test_work_stage_and_actual_orientation(candidates):
 r=run({'room_type':'office','occupancy_period':'evening','consultation_stage':'concept','window_orientation':'N'},candidates=[])
 assert 'ask-cct_k' not in r['fired_rules'] and 'ask-direct_sun' in r['fired_rules']
 r=run({'retained_material':'timber','retained_scope':'floor'},candidates=[])
 assert 'ask-retained_floor' in r['fired_rules'] and not {'ask-retained_wall','ask-retained_accent','ask-retained_ceiling'}&set(r['fired_rules'])
 r=run({'room_type':'living_room','spatial_goal':'higher_and_lower','spatial_priority':'essential'},candidates=candidates)
 assert r['next_question']=='spatial_goal' and not r['selected_ids']

def test_result_provenance_is_inference_time(candidates,monkeypatch):
 import json
 from app.report import report_json
 r=run({'room_type':'living_room'},candidates=candidates)
 import app.report as report
 monkeypatch.setattr(report,'read',lambda name: (_ for _ in ()).throw(AssertionError('Export read live metadata')))
 exported=json.loads(report_json(r));assert exported['knowledge_hashes']==r['knowledge_hashes']

def test_domain_dependencies_and_actual_outcomes(candidates):
 from app.knowledge_graph import build_model,domain_graph,consultation_conflict_graph
 m=build_model();g=domain_graph(m)
 assert any(n['label']=='design-requirement' for n in g['nodes'])
 assert any(e['constraints'] for e in m['precise_dependencies'])
 r=run({'room_type':'bathroom','slip_suitability':'unsuitable'},candidates=candidates)
 g=consultation_conflict_graph(r);assert g['edges'] and any(n['status']=='rejected' for n in g['nodes'])

def test_material_change_cannot_inherit_product_pass():
 s=Consultation();s.answer('room_type','bathroom');s.answer('floor_material','tile')
 s.answer('slip_suitability','verified_suitable',provenance='manufacturer',reference='Synthetic product test')
 s.answer('mood','serene');assert s.answers['slip_suitability'].status=='known'
 s.answer('floor_material','stone');assert s.answers['slip_suitability'].status=='unknown'
 assert s.material_evidence_history[-1]['event']=='requires_reassessment'
 assert Consultation.restore(s.snapshot()).snapshot()==s.snapshot()


def test_spatial_direction_changes_with_brief_and_neutral_stays_unknown():
 colors=lambda wall:dict(wall=wall,ceiling='#FFFFFF',floor='#604A34',accent=wall)
 pool=[Candidate('cool','cool','generated',colors('#B1D4E0'),[],'Synthetic cool'),Candidate('warm','warm','generated',colors('#E0B9A1'),[],'Synthetic warm'),Candidate('neutral','neutral','generated',colors('#CCCCCC'),[],'Synthetic neutral')]
 outcomes={}
 for goal in ['wider','narrower','deeper','shorter']:
  r=run(dict(room_type='living_room',theme='contemporary',spatial_goal=goal,spatial_priority='essential'),candidates=pool)
  outcomes[goal]={c['id']:next(x['status'] for x in c['criteria'] if x['key']=='spatial-direction') for c in r['candidates']}
  assert outcomes[goal]['neutral']=='unknown'
 assert outcomes['wider']==outcomes['deeper']==dict(cool='satisfied',warm='unsatisfied',neutral='unknown')
 assert outcomes['narrower']==outcomes['shorter']==dict(cool='unsatisfied',warm='satisfied',neutral='unknown')


def test_duplicate_hard_failure_dominates_and_retains_conflict():
 e=environment();e.find_template('candidate').assert_fact(id=S('A'),parent=S('A'),seq=0,signature='x')
 for state in ['satisfied','unsatisfied']:
  e.find_template('criterion').assert_fact(candidate=S('A'),key=S('same'),priority=S('hard_safety'),status=S(state),rule=S(state),reason='Synthetic conflicting evidence')
 for phase in ['complete','tally']:
  f=e.find_template('phase').assert_fact(name=S(phase));e.run();f.retract()
 assert next(str(f['status']) for f in e.facts() if f.template.name=='tally')=='rejected'
 assert 'Conflicting evidence' in next(str(f['reason']) for f in e.facts() if f.template.name=='criterion')
 assert len([f for f in e.facts() if f.template.name=='criterion-origin'])==2


def test_interactive_cli_resumes_saved_review(tmp_path):
 import subprocess,sys,json
 s=Consultation();s.answer('room_type','living_room');s.answer('theme','contemporary')
 s.record_review('GEN-001','day','unsatisfied','Synthetic CLI regression')
 path=tmp_path/'saved.json';path.write_text(json.dumps(s.snapshot()))
 process=subprocess.run([sys.executable,'cli.py','--answers',str(path),'--interactive'],input='/done\n',text=True,capture_output=True,timeout=90)
 assert process.returncode==0,process.stderr
 assert 'Compiled 219 productions' in process.stdout
