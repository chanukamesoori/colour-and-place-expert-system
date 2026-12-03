import pytest
from app.consultation import Consultation
from app.engine import run
from app.candidates import enumerate_candidates

REF='Synthetic workflow test record only; not an actual physical assessment'

def session():
    s=Consultation();s.answer('room_type','living_room');s.answer('theme','contemporary');return s

def test_sample_record_is_candidate_and_scene_specific():
    s=session();s.record_review('GEN-001','day','satisfied',REF)
    pool=[c for c in enumerate_candidates(s.answers) if c.id in {'GEN-001','GEN-002'}]
    r=s.evaluate(candidates=pool)
    def outcome(candidate,scene):
        return next(x['status'] for c in r['candidates'] if c['id']==candidate for x in c['criteria'] if x['key']=='sample-review' and x['scene']==scene)
    assert outcome('GEN-001','day')=='satisfied'
    assert outcome('GEN-001','evening')=='unknown'
    assert outcome('GEN-002','day')=='unknown'
    assert all(c['status']=='provisional' for c in r['candidates'])
    assert 'sample-day-recorded' in r['fired_rules']

def test_sample_failure_rejects_only_assessed_candidate():
    s=session();s.record_review('GEN-001','day','unsatisfied',REF)
    pool=[c for c in enumerate_candidates(s.answers) if c.id in {'GEN-001','GEN-002'}]
    r=s.evaluate(candidates=pool)
    assert {c['id']:c['status'] for c in r['candidates']}=={'GEN-001':'rejected','GEN-002':'provisional'}

def test_review_revision_replaces_one_record_and_recomputes():
    s=session();s.record_review('GEN-001','day','unsatisfied',REF);s.record_review('GEN-001','day','satisfied',REF)
    assert len(s.reviews)==1
    pool=[c for c in enumerate_candidates(s.answers) if c.id=='GEN-001']
    r=s.evaluate(candidates=pool)
    assert r['candidates'][0]['status']=='provisional'
    assert not any(c['status']=='unsatisfied' for c in r['candidates'][0]['criteria'])

@pytest.mark.parametrize('action',['answer','back','reset'])
def test_brief_revision_invalidates_reviews(action):
    s=session();s.record_review('GEN-001','day','satisfied',REF)
    if action=='answer':s.answer('daylight_level','low')
    else:getattr(s,action)()
    if action=='back':
        assert len(s.reviews)==1  # Removing an unrelated theme preserves the sample.
    else:assert s.reviews==[]
    if action!='reset':assert len(s.review_history)==1

def test_snapshot_restores_reviews_and_identifier():
    s=session();s.record_review('GEN-001','evening','satisfied',REF)
    restored=Consultation.restore(s.snapshot())
    assert restored.snapshot()==s.snapshot()
    assert Consultation.restore(s.export()).export()==s.export()

@pytest.mark.parametrize('candidate,scene,status,ref',[
 ('NOT-A-CANDIDATE','day','satisfied',REF),('GEN-001','other','satisfied',REF),('GEN-001','day','reviewed',REF),('GEN-001','day','satisfied','')])
def test_review_requires_current_candidate_scene_outcome_and_reference(candidate,scene,status,ref):
    with pytest.raises(ValueError):session().record_review(candidate,scene,status,ref)

def test_restore_rejects_duplicate_reviews():
    s=session();s.record_review('GEN-001','day','satisfied',REF);payload=s.snapshot();payload['reviews']*=2
    with pytest.raises(ValueError):Consultation.restore(payload)
