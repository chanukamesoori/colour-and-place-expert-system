"""Fire every compiled production across explicit synthetic contexts, not production count alone."""
import json
from app.engine import run
from app.facts import Answer
from app.data import ROOT,read
from .test_rules import CASES,OVERRIDES,CATALOG
from .conftest import verified

def test_all_productions_execute(candidates):
    fired=set()
    for name,values in CASES.items():
        values={k:(CATALOG[k]['options'][0] if str(v).startswith('?') and CATALOG[k]['type']=='enum' else 3000 if str(v).startswith('?') else v.split('|')[0] if isinstance(v,str) else v) for k,v in values.items()}
        values.update(OVERRIDES.get(name,{}));fired.update(run(values,candidates=[])['fired_rules'])
    scenarios=[{}, {"preferred_family":"green"}, {'room_type':'bathroom','moisture_exposure':'wet','floor_material':'leather','slip_suitability':'unsuitable'},
      {'critical_boundary':'yes','boundary_visibility':'unsuitable','cleaning_frequency':'frequent','substrate_condition':'degraded','acoustic_requirement':'essential'},
      {'room_type':'healthcare'}, {'spatial_goal':'higher','spatial_priority':'valuable'}, {'spatial_goal':'lower','spatial_priority':'essential'}, {'spatial_goal':'higher_and_lower','spatial_priority':'essential'}, {'spatial_goal':'higher'},
      {'daylight_level':'low'},*({'mood':m,'mood_priority':'valuable'} for m in ['serene','earthy','dramatic','energetic']),
      {'theme':'tropical_natural'}, {'theme':'tropical_expressive'}, {'excluded_family':'green','exclusion_scope':'all'}, {'excluded_family':'green'},
      {'indoor_lux':300,'outdoor_lux':10000}, {'indoor_lux':300,'outdoor_lux':10000,**{k:'yes' for k in ['diffuse_sky','simultaneous','electric_off','horizontal']}}]
    for values in scenarios:fired.update(run({'room_type':'living_room','theme':'contemporary',**values},candidates=candidates)['fired_rules'])
    # All hue sectors, duplicate-parent skip, and explicit candidate/scene reviews.
    from app.candidates import Candidate
    colors=['#F00000','#F08000','#FFFF00','#00FF00','#0000FF','#800080','#777777','#361948']
    more=[Candidate(f'H{i}','SAME','generated',dict(wall=c,ceiling=c,floor=c,accent=c),[],'Synthetic hue') for i,c in enumerate(colors)]
    fired.update(run({'room_type':'living_room','theme':'contemporary'},candidates=more)['fired_rules'])
    reviewed={'room_type':'living_room','theme':'contemporary','critical_boundary':'no','local_safety_status':verified('local_safety_status')}
    fired.update(run(reviewed,candidates=candidates,reviews=[{'candidate':c.id,'scene':scene,'status':'satisfied','reference':'Synthetic test only'} for c in candidates for scene in ['day','evening']])['fired_rules'])
    from .completion_cases import WITNESSES
    for values,_,_,_ in WITNESSES.values():
        fired.update(run({'room_type':'living_room','theme':'contemporary',**values},candidates=candidates)['fired_rules'])
    from .test_upgrade import UPGRADE_SCENARIOS,integrity_firings
    fired.update(integrity_firings())
    for values in UPGRADE_SCENARIOS:fired.update(run(values,candidates=candidates)['fired_rules'])
    compiled=set(read('executable_rule_map.json'))
    (ROOT/'artifacts/production-coverage.json').write_text(json.dumps({'compiled':len(compiled),'fired':len(fired),'missing':sorted(compiled-fired),'fired_rules':sorted(fired)},indent=2)+'\n')
    assert fired==compiled,sorted(compiled-fired)
