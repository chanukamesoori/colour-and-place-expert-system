"""Ten requested design briefs, evaluated by actual CLIPS (synthetic test inputs)."""
from app.engine import run
from app.facts import Answer
from app.consultation import Consultation
from app.candidates import enumerate_candidates
from app.explanations import provenance,firing_events


def test_case01_small_dim_living_room_dark_furniture(reason):
    r=reason({'room_length_m':3,'room_width_m':3,'ceiling_height_m':2.4,'daylight_level':'low','retained_material':'timber','retained_accent':'#252525','spatial_goal':'wider'})
    assert {'dim-light-review','wider-room'}<=set(r['fired_rules'])
    # The injected fixture does not retain the required accent: CLIPS must reject it.
    assert not r['selected_ids']
    assert all(c['status']=='rejected' for c in r['candidates'])
    assert provenance('wider-room')['sources']
    # Furniture is represented by the retained accent role; geometry is a brief, not a 3D model.
    pool=enumerate_candidates({k:Answer(k,v['value']) for k,v in r['inputs'].items()})
    assert all(c.colors['accent']=='#252525' for c in pool)
    anchored=reason({k:Answer(k,v['value']) for k,v in r['inputs'].items()},candidates=pool[:36])
    assert anchored['selected_ids']
    assert all(c['status']=='provisional' for c in anchored['candidates'])


def test_case02_wet_bathroom_unsuitable_gloss(reason):
    r=reason({'room_type':'bathroom','moisture_exposure':'wet','gloss':'glossy','slip_suitability':'unsuitable'})
    assert not r['selected_ids'] and all(c['status']=='rejected' for c in r['candidates'])
    assert r['next_question']=='moisture_suitability'
    unknown=reason({'room_type':'bathroom','moisture_exposure':'wet','gloss':'glossy'})
    assert all(c['status']=='provisional' for c in unknown['candidates']) # gloss alone is not safety evidence


def test_case03_restful_bedroom_strong_sunlight(reason):
    # “Warm daylight” is a client's impression, not an invented measured CCT. Use observed strong/direct sun.
    r=reason({'room_type':'bedroom','activity':'resting','mood':'serene','mood_priority':'valuable','daylight_level':'high','direct_sun':'yes','glare':'direct','occupancy_period':'day_and_evening'})
    assert {'serene-guidance','direct-glare','two-scenes'}<=set(r['fired_rules'])
    assert r['selected_ids'] and 'cct_k' not in r['inputs']
    assert all(x['status']=='unknown' for c in r['candidates'] for x in c['criteria'] if x['key']=='sample-review')


def test_case04_sri_lankan_timber_terracotta(candidates):
    s=Consultation()
    for k,v in {'room_type':'living_room','theme':'tropical_natural','retained_material':'timber','retained_floor':'#9C4919','retained_accent':'#604A34','courtyard_visible':'yes'}.items():s.answer(k,v)
    pool=enumerate_candidates(s.answers)
    assert all(c.colors['floor']=='#9C4919' and c.colors['accent']=='#604A34' for c in pool)
    r=s.evaluate(candidates=pool[:3])
    assert 'material-led-theme' in r['fired_rules']
    assert provenance('material-led-theme')['policies'] # Explicit engineering policy, no invented source branch
    assert r['selected_ids']


def test_case05_dark_luxury_in_dim_room(reason):
    r=reason({'daylight_level':'low','theme':'luxury','mood':'dramatic','mood_priority':'optional'})
    assert {'dark-luxury','dim-light-review','dramatic-guidance'}<=set(r['fired_rules'])
    assert r['selected_ids'][0]=='A'
    assert all(c['status']=='provisional' for c in r['candidates'])


def test_case06_opposite_spatial_goals(reason):
    r=reason({'spatial_goal':'higher_and_lower','spatial_priority':'essential'})
    assert any(a['rule']=='opposite-goals' and a['kind']=='conflict' for a in r['advice'])
    assert not r['selected_ids']
    assert not {'ceiling-higher','ceiling-lower'} & set(r['fired_rules'])


def test_case07_important_missing_information(reason):
    r=reason({'room_type':'bathroom','slip_suitability':Answer('slip_suitability',status='unknown',evidence_state='pending')})
    assert any(g['key']=='slip_suitability' for g in r['missing_inputs'])
    assert r['next_question']=='moisture_suitability'
    assert all(c['status']=='provisional' and c['assurance']['level']!='reviewed' for c in r['candidates'])


def test_case08_revision_retracts_old_conclusions(candidates):
    s=Consultation();s.answer('room_type','bathroom');s.answer('theme','contemporary');s.answer('slip_suitability','unsuitable')
    before=s.evaluate(candidates=candidates);assert not before['selected_ids']
    s.answer('room_type','living_room');after=s.evaluate(candidates=candidates)
    assert after['selected_ids'] and 'wet-slip' not in after['fired_rules']
    assert not any(g['key']=='moisture_suitability' for g in after['missing_inputs'])
    s.back();assert not s.evaluate(candidates=candidates)['selected_ids']


def test_case09_actual_competing_activations(reason):
    r=reason({'spatial_goal':'higher_and_lower','spatial_priority':'optional','glare':'direct','mood':'serene'})
    agenda=next(p['agenda'] for p in r['phases'] if p['phase']=='infer')
    by_name={a['rule']:a for a in agenda}
    assert by_name['opposite-goals']['salience']>by_name['direct-glare']['salience']>by_name['serene-guidance']['salience']
    fired=[e['rule'] for e in firing_events(r) if e['phase']=='infer']
    assert fired.index('opposite-goals')<fired.index('direct-glare')<fired.index('serene-guidance')


def test_case10_entire_catalogue_rejected():
    r=run({'room_type':'bathroom','theme':'luxury','moisture_exposure':'wet','slip_suitability':'unsuitable','preferred_family':'green'})
    assert len(r['candidates'])==len(enumerate_candidates({}))==6531
    assert not r['selected_ids'] and all(c['status']=='rejected' for c in r['candidates'])
    assert all(any(x['key']=='wet-slip' and x['status']=='unsatisfied' for x in c['criteria']) for c in r['candidates'])
