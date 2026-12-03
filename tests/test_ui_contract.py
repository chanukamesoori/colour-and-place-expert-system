"""Presentation additions must retain actual CLIPS decisions and explicit evidence."""
import pytest
from xml.etree import ElementTree as ET
from app.engine import run
from app.facts import Answer
from app.consultation import Consultation
from app.candidates import enumerate_candidates
from app.exploration import evaluate_exploration
from app.explanations import firing_events,reasoning_summary
from app.views import room_svg,ROOM_TYPES

@pytest.mark.parametrize('status,state',[('unknown','pending'),('unknown','unknown'),('skipped',''),('not_applicable','not_applicable')])
def test_missing_evidence_remains_visible_after_answer(reason,status,state):
    a=Answer('slip_suitability',status=status,evidence_state=state)
    r=reason({'room_type':'bathroom','slip_suitability':a})
    assert 'slip_suitability' in {g['key'] for g in r['missing_inputs']}
    assert 'slip_suitability' not in {q['key'] for q in r['questions']}
    assert all(c['status']=='provisional' for c in r['candidates'])
    assert all(next(x for x in c['criteria'] if x['key']=='wet-slip')['status']=='unknown' for c in r['candidates'])

def test_gap_context_retracts_and_critical_question_flag():
    wet=run({'room_type':'bathroom'},candidates=[])
    assert next(q for q in wet['questions'] if q['key']=='slip_suitability')['critical']=='yes'
    assert 'missing-slip_suitability' in wet['fired_rules']
    dry=run({'room_type':'living_room'},candidates=[])
    assert not any(g['key']=='slip_suitability' for g in dry['missing_inputs'])

@pytest.mark.parametrize('answer',[
 Answer('slip_suitability','verified_suitable',evidence_state='pending'),
 Answer('slip_suitability','unsuitable',evidence_state='documented'),
 Answer('slip_suitability',status='unknown',provenance='manufacturer',reference='Synthetic',evidence_state='documented'),
 Answer('slip_suitability','verified_suitable',evidence_state='reported_failure')])
def test_evidence_labels_cannot_create_verification(answer):
    with pytest.raises(ValueError):answer.validated()

def test_evidence_state_roundtrip():
    s=Consultation();s.answer('slip_suitability',status='unknown',evidence_state='pending')
    restored=Consultation.restore(s.snapshot())
    assert restored.answers['slip_suitability'].evidence_state=='pending'
    assert restored.answers['slip_suitability'].status=='unknown'

def test_preference_is_optional_and_cannot_rescue_failure(reason):
    r=reason({'preferred_family':'green','room_type':'bathroom','slip_suitability':'unsuitable'})
    assert 'preferred-colour-fit' in r['fired_rules']
    assert any(x['status']=='satisfied' for c in r['candidates'] for x in c['criteria'] if x['key']=='preferred-family')
    assert all(c['status']=='rejected' for c in r['candidates']) and not r['selected_ids']

def test_exploration_rechecks_without_inheriting_reviews():
    s=Consultation();s.answer('room_type','living_room');s.answer('theme','contemporary');s.answer('excluded_family','red');s.answer('exclusion_scope','all')
    parent=next(c for c in enumerate_candidates(s.answers) if c.id=='GEN-001')
    s.record_review(parent.id,'day','satisfied','Synthetic test assessment only')
    before=s.snapshot();colors={**parent.colors,'wall':'#FF0000'}
    r=evaluate_exploration(s,parent.id,colors)
    assert s.snapshot()==before and r['reviews']==[]
    assert r['candidates'][0]['status']=='rejected' and not r['selected_ids']
    assert 'exclusion-check' in r['fired_rules']
    assert all(x['status']=='unknown' for x in r['candidates'][0]['criteria'] if x['key']=='sample-review')

def test_exploration_retained_lock():
    s=Consultation();s.answer('retained_floor','#604A34')
    parent=enumerate_candidates(s.answers)[0]
    with pytest.raises(ValueError,match='retained floor'):
        evaluate_exploration(s,parent.id,{**parent.colors,'floor':'#FFFFFF'})

@pytest.mark.parametrize('room',ROOM_TYPES)
def test_room_templates_preserve_surface_values(candidates,room):
    colors=candidates[0].colors.copy();svg=room_svg(colors,'<script>','%s'%room,'floor',instance=room)
    root=ET.fromstring(svg);ids={n.get('id'):n for n in root.iter() if n.get('id')}
    assert {'door','window','furniture','left-wall','right-wall','back-wall','ceiling','floor'}<=ids.keys()
    assert ids['floor'].get('fill')==colors['floor'] and ids['back-wall'].get('fill')==colors['wall']
    assert candidates[0].colors==colors and '<script>' not in svg
    assert root.get('aria-labelledby')

def test_actual_firing_flow_counts_and_phases(reason):
    r=reason({'spatial_goal':'higher_and_lower','spatial_priority':'essential'})
    events=firing_events(r);summary=reasoning_summary(r)
    assert len(events)==r['firings']==sum(p['firings'] for p in r['phases'])
    assert {e['rule'] for e in events}==set(r['fired_rules'])
    assert next(e for e in events if e['rule']=='opposite-goals')['phase']=='infer'
    assert summary['rejected']==len(r['candidates']) and summary['selected']==0
