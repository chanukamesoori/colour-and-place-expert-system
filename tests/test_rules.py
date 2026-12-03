"""Every authored inquiry/advisory production is fired by a real CLIPS witness."""
import pytest
from app.data import read
from app.engine import run
from app.facts import CATALOG

WITNESSES=read('question_catalog.json') # vocabulary, not expected outputs
import json
from app.data import ROOT
CASES=json.loads((ROOT/'tests/rule_witnesses.json').read_text())
OVERRIDES={
'ask-spatial_priority':{'spatial_goal':'higher'},'ask-mood_priority':{'mood':'serene'},'ask-exclusion_scope':{'excluded_family':'green'},
'ask-moisture_exposure':{'room_type':'bathroom'},'ask-cleaning_frequency':{'room_type':'kitchen'},'ask-substrate_condition':{'room_type':'kitchen'},
'ask-slip_suitability':{'room_type':'bathroom'},'ask-moisture_suitability':{'room_type':'bathroom'},
**{'ask-retained_'+s:{'retained_material':'timber'} for s in ['wall','ceiling','floor','accent']}}
@pytest.mark.parametrize('rule',list(CASES))
def test_rule_witness(rule):
    values=CASES[rule]
    values={k:(CATALOG[k]['options'][0] if str(v).startswith('?') and CATALOG[k]['type']=='enum' else 3000 if str(v).startswith('?') else v.split('|')[0] if isinstance(v,str) else v) for k,v in values.items()}
    values.update(OVERRIDES.get(rule,{}))
    r=run(values,candidates=[])
    assert rule in r['fired_rules'],(rule,values,r['fired_rules'])
