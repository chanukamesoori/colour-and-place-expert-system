"""Useful behavior, counterexamples and provenance through actual CLIPS inference."""
import csv
import json
import clips
import pytest
from app.data import ROOT,read
from app.engine import run,environment
from app.facts import Answer
from app.consultation import Consultation
from app.explanations import provenance
from .completion_cases import WITNESSES
from .conftest import verified


def outcomes(r,key):
    return [x for c in r['candidates'] for x in c['criteria'] if x['key']==key]


def test_every_new_production_fires(candidates):
    changes=read('completion_rule_changes.json')
    assert set(WITNESSES)==set(changes['new_rules'])
    for rule,(values,section,key,trigger) in WITNESSES.items():
        r=run({'room_type':'living_room','theme':'contemporary',**values},candidates=candidates)
        assert rule in r['fired_rules'],rule
        rows=outcomes(r,key) if section=='criteria' else [x for x in r[section] if x['key']==key]
        assert rows and all(x['rule']==rule for x in rows),(rule,rows)
        assert all(x.get('reason') or x.get('text') for x in rows)
        # Missing the actual observation must not produce its conclusion, even
        # while the remaining context and candidates are unchanged.
        unknown={**values,trigger:Answer(trigger,status='unknown')}
        negative=run({'room_type':'living_room','theme':'contemporary',**unknown},candidates=candidates)
        assert rule not in negative['fired_rules'],rule


def test_new_questions_respect_unknown_and_skip(candidates):
    for rule,(values,section,key,_) in WITNESSES.items():
        if section!='questions':continue
        for status in ['unknown','skipped','not_applicable']:
            r=run({**values,key:Answer(key,status=status)},candidates=[])
            assert not any(q['key']==key for q in r['questions']),(rule,status)
    r=run({'tone_goal':'bright','colour_relationship':'analogous'},candidates=[])
    assert len([q for q in r['questions'] if q['key']=='composition_priority'])==1


def relationship_status(goal,wall,accent,priority=True):
    """Synthetic numeric swatches isolate boundaries; no physical readings claimed."""
    env=environment();S=clips.Symbol
    env.find_template('phase').assert_fact(name=S('evaluate'))
    for key,value in [('colour_relationship',goal),('composition_priority','valuable' if priority else 'unknown')]:
        env.find_template('input').assert_fact(key=S(key),value=S(value),status=S('known' if value!='unknown' else 'unknown'))
    for key,value in read('prototype_parameters.json')['parameters'].items():env.find_template('parameter').assert_fact(key=S(key),value=value)
    for surface,(l,c,h) in [('wall',wall),('accent',accent)]:
        env.find_template('swatch').assert_fact(candidate=S('test'),surface=S(surface),hex='#000000',l=l,c=c,h=h)
    env.run()
    rows=[f for f in env.facts() if f.template.name=='criterion' and f['key']=='colour-relationship']
    assert len(rows)==1
    return str(rows[0]['status'])


def test_hue_relationship_wrap_neutral_boundaries_and_variation():
    assert relationship_status('monochromatic',(60,40,350),(40,30,10))=='satisfied'
    assert relationship_status('monochromatic',(60,40,10),(60,40,10))=='unsatisfied'
    assert relationship_status('analogous',(60,40,30),(40,30,90))=='unknown'
    assert relationship_status('analogous',(60,40,30),(40,30,120))=='unsatisfied'
    assert relationship_status('analogous',(60,8,30),(40,30,50))=='unknown'
    assert relationship_status('complementary',(60,40,20),(40,30,200))=='satisfied'
    assert relationship_status('complementary',(60,40,20),(40,30,170))=='unknown'
    assert relationship_status('complementary',(60,40,20),(40,30,200),priority=False)=='unknown'


def test_tonal_priority_changes_rank_without_overriding_safety(candidates):
    before=run({'room_type':'living_room','theme':'contemporary'},candidates=candidates)
    after=run({'room_type':'living_room','tone_goal':'dark','composition_priority':'valuable'},candidates=candidates)
    assert before['selected_ids'][0]=='A'
    assert after['selected_ids'][0]=='B'
    assert next(x for x in after['candidates'] if x['id']=='B')['valuable']==1
    for extra in [{'local_safety_status':'unsuitable'}, {'room_type':'bathroom','slip_suitability':'unsuitable'},
                  {'traffic_level':'high','floor_wear_suitability':'unsuitable'},
                  {'visual_difficulty':'locating_controls','visual_review':'unsuitable'}]:
        r=run({'room_type':'living_room','tone_goal':'dark','composition_priority':'valuable',**extra},candidates=candidates)
        assert not r['selected_ids'] and all(c['status']=='rejected' for c in r['candidates'])


def test_grounded_goal_and_retained_surface_conflict(candidates):
    r=run({'room_type':'living_room','spatial_goal':'grounded','spatial_priority':'essential'},candidates=candidates)
    assert r['selected_ids']==['A']
    assert [c['status'] for c in r['candidates']]==['provisional','rejected','rejected']
    r=run({'room_type':'living_room','spatial_goal':'grounded'},candidates=candidates)
    assert all(x['status']=='unknown' for x in outcomes(r,'grounded-balance'))
    from app.candidates import enumerate_candidates
    answers={k:Answer(k,v) for k,v in {'room_type':'living_room','spatial_goal':'grounded','spatial_priority':'essential','retained_floor':'#FFFFFF','retained_wall':'#222222'}.items()}
    pool=enumerate_candidates(answers,palettes=[]);r=run(answers,candidates=pool)
    assert not r['selected_ids']
    assert all(c['colors']['floor']=='#FFFFFF' and c['colors']['wall']=='#222222' for c in r['candidates'])


def test_soft_preferences_unknown_free_and_no_duplicate_votes(candidates):
    r=run({'room_type':'living_room','tone_goal':'dark','colour_relationship':'analogous'},candidates=candidates)
    assert all(x['status']=='unknown' for x in outcomes(r,'wall-tone')+outcomes(r,'colour-relationship'))
    assert all(c['valuable']==0 and c['optional']==0 for c in r['candidates'])
    r=run({'room_type':'living_room','theme':'contemporary','colour_relationship':'free'},candidates=candidates)
    assert not outcomes(r,'colour-relationship')
    r=run({'room_type':'living_room','colour_relationship':'complementary','composition_priority':'optional','mood':'serene','mood_priority':'valuable'},candidates=candidates)
    assert 'calm-complementary-allocation' in r['fired_rules']
    for c in r['candidates']:
        scopes=[(x['key'],x['surface'],x['scene']) for x in c['criteria']]
        assert len(scopes)==len(set(scopes))
        assert len([x for x in c['criteria'] if x['key']=='colour-relationship'])==1


def test_new_evidence_gates_and_validation(candidates):
    for trigger,evidence,key in [('traffic_level','floor_wear_suitability','floor-wear'),('visual_difficulty','visual_review','visual-needs')]:
        value='high' if trigger=='traffic_level' else 'locating_controls'
        for evidence_value,expected in [(Answer(evidence,status='unknown'),'unknown'),(Answer(evidence,status='skipped'),'unknown'),('unsuitable','unsatisfied'),(verified(evidence),'satisfied')]:
            r=run({trigger:value,evidence:evidence_value,'critical_boundary':'no'},candidates=candidates)
            assert all(x['status']==expected for x in outcomes(r,key))
            if expected=='unsatisfied':assert all(c['status']=='rejected' for c in r['candidates'])
        with pytest.raises(ValueError):Answer(evidence,'verified_suitable').validated()
        with pytest.raises(ValueError):Answer(evidence,'verified_suitable',provenance='manufacturer').validated()


def test_humid_timber_suitability_is_independent_of_wet_slip(candidates):
    for state,expected in [('unsuitable','unsatisfied'),(Answer('moisture_suitability',status='unknown'),'unknown'),(verified('moisture_suitability'),'satisfied')]:
        r=run({'room_type':'living_room','floor_material':'timber','moisture_exposure':'humid','moisture_suitability':state},candidates=candidates)
        assert all(x['status']==expected for x in outcomes(r,'wet-assembly-check'))
        assert outcomes(r,'wet-assembly-check') and not outcomes(r,'wet-slip')
    r=run({'room_type':'living_room','floor_material':'tile','moisture_exposure':'humid'},candidates=candidates)
    assert not outcomes(r,'wet-assembly-check')
    r=run({'room_type':'living_room','floor_material':'timber','moisture_exposure':'humid'},candidates=[])
    assert 'moisture_suitability' in {q['key'] for q in r['questions']}
    assert 'moisture_suitability' in {q['key'] for q in r['missing_inputs']}


def test_wall_and_floor_sheen_are_not_interchangeable(candidates):
    values={'gloss':'glossy','cleaning_frequency':'frequent','glare':'reflected'}
    assert 'washable-wall-glare-tradeoff' not in run(values,candidates=candidates)['fired_rules']
    r=run({**values,'wall_sheen':'glossy'},candidates=candidates)
    assert 'washable-wall-glare-tradeoff' in r['fired_rules']
    assert all(x['status']=='unknown' for x in outcomes(r,'washability-check'))


def test_revision_and_independent_consultations(candidates):
    session=Consultation();session.answer('activity','reading');session.answer('task_location','fixed')
    a=session.evaluate(candidates=candidates);assert 'fixed-task-lighting' in a['fired_rules']
    session.answer('task_location','changing');b=session.evaluate(candidates=candidates)
    assert 'fixed-task-lighting' not in b['fired_rules'] and 'flexible-task-lighting' in b['fired_rules']
    session.back();assert 'fixed-task-lighting' in session.evaluate(candidates=candidates)['fired_rules']
    assert 'fixed-task-lighting' not in Consultation().evaluate(candidates=candidates)['fired_rules']
    restored=Consultation.restore(session.snapshot());assert restored.export()==session.export()


def test_merged_source_links_have_firing_witnesses(candidates):
    cases={
     'ask-spatial_priority':{'spatial_goal':'higher'},'ask-mood_priority':{'mood':'serene'},'opposite-goals':{'spatial_goal':'higher_and_lower'},
     **{'ask-retained_'+s:{'retained_material':'timber'} for s in ['wall','ceiling','floor','accent']},
     'mood-quiet':{'mood':'serene','mood_priority':'valuable'},'mood-earthy':{'mood':'earthy','mood_priority':'valuable'},
     'mood-drama':{'mood':'dramatic','mood_priority':'valuable'},'mood-energy':{'mood':'energetic','mood_priority':'valuable'},
     'difference-not-harmony':{},'screen-limit':{}}
    assert set(cases)==set(read('completion_rule_changes.json')['merged_rules'])
    for name,values in cases.items():
        r=run({'room_type':'living_room',**values},candidates=candidates)
        assert name in r['fired_rules']
        p=provenance(name);assert p['sources'] and all(s['reference'] for s in p['sources'])
        for c in r['candidates']:
            assert len(c['criteria'])==len({(x['key'],x['surface'],x['scene']) for x in c['criteria']})


def test_family_audit_is_complete_and_does_not_upgrade_full_coverage():
    audit=read('completion_audit.json');assert len(audit)==240
    assert {r['id'] for r in audit}=={f['id'] for f in read('master_rules.json')}
    assert all(r['classification'] in 'ABCDEFG' and r['justification'] and r['source_references'] for r in audit)
    assert all(s['reference'] for r in audit for s in r['source_references'])
    inventory=list(csv.DictReader((ROOT/'docs/UNIMPLEMENTED_FAMILY_INVENTORY.csv').open()))
    assert len(inventory)==184 and len({x['id'] for x in inventory})==184
    assert not any(r['status']=='fully_implemented' for r in audit)


def test_new_inputs_work_in_existing_application():
    from streamlit.testing.v1 import AppTest
    at=AppTest.from_file(str(ROOT/'app.py'),default_timeout=60).run()
    session=at.session_state['consultation'];session.answer('room_type','living_room');session.answer('visual_difficulty','locating_controls')
    at.radio(key='page').set_value('Room Analysis').run();assert not at.exception
    assert at.session_state['result']['next_question']=='visual_review'
    next(s for s in at.selectbox if s.label=='Evidence status').select('pending')
    next(b for b in at.button if b.label=='Save and continue').click().run();assert not at.exception
    assert session.answers['visual_review'].status=='unknown'
    assert any(g['key']=='visual_review' for g in at.session_state['result']['missing_inputs'])
