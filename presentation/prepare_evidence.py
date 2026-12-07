"""Reproduce the recorded fictional consultation through the unchanged native engine."""
import sys,json,gzip,hashlib,xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from app.consultation import Consultation
from app.engine import environment
from app.inference_trace import native_events
from app.knowledge_graph import build_model
P=ROOT/'presentation';s=Consultation(identifier='presentation-fictional-living-room')
for k,v in dict(room_type='living_room',activity='resting',spatial_goal='higher',daylight_level='low',theme='tropical_natural',mood='serene').items():s.answer(k,v)
q=s.evaluate(candidates=[])['next_question'];s.skip(q);s.answer('retained_material','timber')
(P/'evidence/demo_consultation.json').write_text(json.dumps(s.snapshot(),indent=2));print('Skipped',q,flush=True)
r=s.evaluate(trace_details=True)
with gzip.open(P/'evidence/consultation_result.json.gz','wt') as f:json.dump(r,f)
(P/'evidence/native_trace.txt').write_text(r['native_trace'])
t=native_events(r)
chain_names=['observe-limited-daylight','derive-brightness-support','select-light-surface-strategy','ceiling-light-support','light-base']
chain=[next(e for e in t['events'] if e['rule']==name) for name in chain_names]
(P/'evidence/reasoning_chain.json').write_text(json.dumps(chain,indent=2))
selected=[c for c in r['candidates'] if c['id'] in r['selected_ids']]
(P/'evidence/selected_palettes.json').write_text(json.dumps(selected,indent=2))
conflict=Consultation.restore(s.snapshot());conflict.answer('spatial_goal','higher_and_lower');conflict.answer('spatial_priority','essential');cr=conflict.evaluate()
(P/'evidence/conflict_consultation.json').write_text(json.dumps(conflict.snapshot(),indent=2))
(P/'evidence/conflict_summary.json').write_text(json.dumps({'inputs':cr['inputs'],'selected_ids':cr['selected_ids'],'advice':cr['advice'],'rejected':sum(c['status']=='rejected' for c in cr['candidates']),'candidates':len(cr['candidates']),'fired_rules':cr['fired_rules']},indent=2))
model=build_model();counts={k:sum(c['status']==k for c in model['coverage']) for k in ['partially_implemented','advisory_only','not_implemented']}
root=ET.parse(P/'evidence/regression.xml').getroot();suite=root.find('testsuite');env=environment()
stats={'tests':int(suite.attrib['tests']),'failures':int(suite.attrib['failures']),'errors':int(suite.attrib['errors']),'skipped_tests':int(suite.attrib['skipped']),'test_seconds':float(suite.attrib['time']),'productions':len(list(env.rules())),'acceptance_scenarios':len(json.loads((ROOT/'tests/acceptance_cases.json').read_text())),'families':len(model['coverage']),'coverage':counts,'selected':r['selected_ids'],'firings':r['firings'],'candidate_count':len(r['candidates']),'skipped_question':q,'unparsed_native_records':len(t['unresolved']),'conflict_rejected':sum(c['status']=='rejected' for c in cr['candidates'])}
(P/'evidence/verified_statistics.json').write_text(json.dumps(stats,indent=2));print(stats,flush=True)
