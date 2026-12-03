"""Identical fictional briefs/pools before and after the authored CLIPS changes.

The baseline uses the extended input schema with the original 151 productions:
new fields are accepted but ignored by those original rules. Never infer baseline
outputs or regenerate them after the rules have changed.
"""
import argparse
import hashlib
import json
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from app.data import ROOT
from app.engine import run
from app.candidates import enumerate_candidates
from app.facts import Answer

SCENARIOS={
 'grounded-room':{'spatial_goal':'grounded','spatial_priority':'valuable'},
 'deep-tones':{'tone_goal':'deep','composition_priority':'valuable'},
 'analogous-colours':{'colour_relationship':'analogous','composition_priority':'valuable'},
 'calm-complements':{'colour_relationship':'complementary','composition_priority':'valuable','mood':'serene','mood_priority':'optional'},
 'furniture-blocks-daylight':{'daylight_level':'low','daylight_obstruction':'furniture'},
 'courtyard-reflection':{'window_arrangement':'courtyard','courtyard_visible':'yes','exterior_reflection':'vegetation'},
 'reading-place':{'activity':'reading','task_location':'fixed'},
 'visual-difficulty-unreviewed':{'visual_difficulty':'locating_controls'},
 'visual-difficulty-failure':{'visual_difficulty':'locating_controls','visual_review':'unsuitable'},
 'high-traffic-floor-failure':{'traffic_level':'high','floor_wear_suitability':'unsuitable','floor_material':'tile'},
 'humid-timber-failure':{'floor_material':'timber','moisture_exposure':'humid','moisture_suitability':'unsuitable'},
 'washable-glare-conflict':{'glare':'reflected','wall_sheen':'glossy','cleaning_frequency':'frequent'},
 'wet-safety-preserved':{'room_type':'bathroom','slip_suitability':'unsuitable','colour_relationship':'analogous','composition_priority':'valuable'},
 'retained-colour-preserved':{'retained_floor':'#604A34','colour_relationship':'analogous','composition_priority':'valuable'},
 'incomplete-preferences':{'tone_goal':'dark','colour_relationship':'complementary'},
}

def collect():
    output={}
    for name,extra in SCENARIOS.items():
        values={'room_type':'living_room','theme':'contemporary',**extra}
        answers={k:Answer(k,v) for k,v in values.items()}
        # Full original palette library and immutable retained-colour enumeration.
        pool=enumerate_candidates(answers)
        r=run(answers,candidates=pool,consultation_id='fictional-comparison-'+name)
        selected=[c for cid in r['selected_ids'] for c in r['candidates'] if c['id']==cid]
        output[name]=dict(inputs=values,candidate_count=len(pool),pool_hash=hashlib.sha256(json.dumps([c.to_dict() for c in pool],sort_keys=True).encode()).hexdigest(),
                         compiled_rules=r['compiled_rules'],firings=r['firings'],selected=selected,selected_ids=r['selected_ids'],
                         rejected=sum(c['status']=='rejected' for c in r['candidates']),provisional=sum(c['status']=='provisional' for c in r['candidates']),
                         questions=r['questions'],advice=r['advice'],missing_inputs=r['missing_inputs'],fired_rules=r['fired_rules'])
        print(name,r['compiled_rules'],r['selected_ids'],flush=True)
    return output

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--baseline',action='store_true');args=parser.parse_args()
    path=ROOT/'artifacts'/('knowledge-completion-before.json' if args.baseline else 'knowledge-completion-after.json')
    if args.baseline:
        if path.exists():raise SystemExit('Refusing to overwrite recorded baseline')
        from app.engine import environment
        env=environment()
        if len(list(env.rules()))!=151:raise SystemExit('Baseline requires the original 151-rule environment')
    output=collect()
    if not args.baseline:
        before=json.loads((ROOT/'artifacts/knowledge-completion-before.json').read_text())
        assert all(output[k]['inputs']==before[k]['inputs'] and output[k]['pool_hash']==before[k]['pool_hash'] for k in output)
    path.write_text(json.dumps(output,indent=2)+'\n')

if __name__=='__main__':main()
