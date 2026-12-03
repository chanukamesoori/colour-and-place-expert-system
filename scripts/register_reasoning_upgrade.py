"""Explicit authored crosswalk, never compile natural-language source records."""
import json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from app.engine import environment
from app.clips_parser import parse,inspect_rule
p=ROOT/'knowledge/executable_rule_map.json';mapping=json.loads(p.read_text())
# Specific source branches support qualitative scope; numeric proxies stay engineering assumptions.
LINKS={
'derive-accent-allocation':(['MR-004'],['B05-R017'],['C06','C08']),
'select-accent-allocation':(['MR-006'],['B03-R013'],['C08']),
'evaluate-accent-allocation':(['MR-004'],['B05-R017'],['C06','C08']),
'ask-retained_scope':(['MR-110'],['B04-R006'],['C08','C17']),
'ask-opposing-goal-revision':(['MR-088'],['B02-R013'],['C01','C02']),
'observe-limited-daylight':(['MR-026'],['B11-R008'],['C03','C11']),
'derive-brightness-support':(['MR-026'],['B11-R008','B12-R008'],['C03']),
'select-light-surface-strategy':(['MR-026'],['B06-R014'],['C03']),
'ceiling-light-support':([],[],['C03','C09']),
'derive-task-restraint':(['MR-034'],['B06-R005'],['C06']),
'select-restrained-base':(['MR-034'],['B06-R005'],['C06']),
'evaluate-task-field':(['MR-034'],['B06-R005'],['C06','C09']),
'task-mood-tradeoff':(['MR-088'],['B02-R013'],['C06','C07']),
'observe-retained-surface':(['MR-110'],['B04-R006'],['C08']),
'require-retained-anchor':([],[],['C08','C01']),
'evaluate-retained-anchor':([],[],['C08','C01']),
'select-material-adjacency-review':(['MR-019','MR-017'],['B04-R005','B03-R007'],['C08','C20']),
'material-review-action':(['MR-019','MR-017'],['B04-R005','B03-R007'],['C08','C20']),
'derive-spatial-direction':(['MR-009','MR-047','MR-048'],['B05-R012','B01-R019','B01-R020'],['C02']),
'evaluate-spatial-direction':(['MR-009','MR-047','MR-048'],['B05-R012','B01-R019','B01-R020'],['C02','C09']),
'calm-accent-strategy':(['MR-125'],['B05-R005'],['C06','C09']),
'evaluate-calm-complement':(['MR-125'],['B05-R005'],['C06','C09']),
'mood-priority-unresolved':(['MR-087'],['B02-R012'],['C07','C17']),
'shading-review-context':([],[],['C11']),
'sun-review-strategy':([],[],['C11','C20']),
'sun-review-action':([],[],['C11','C20']),
'rendering-data-action':(['MR-010'],['B01-R028'],['C10']),
'exterior-context-review':(['MR-172'],['B07-R005'],['C11','C20']),
'exterior-review-action':(['MR-172'],['B07-R005'],['C11','C20']),
'essential-spatial-requirement':(['MR-087','MR-021'],['B02-R012'],['C01','C02','C17']),
'mandatory-requirement-gap':([],[],['C01','C17']),
'normalize-criterion-priority':([],[],['C01']),
'merge-duplicate-criterion':([],[],['C01','C17']),
'unresolved-criterion':([],[],['C17']),
'zero-fit-disclosure':([],[],['C17']),
'tied-choice-disclosure':([],[],['C17']),
'invalidate-assurance':([],[],['C17']),
}
families=json.loads((ROOT/'knowledge/master_rules.json').read_text());membership={f['id']:set(f['source_ids']) for f in families}
# Avoid accidental unsupported IDs even if a similar-looking source number exists.
for name,(fs,ss,ps) in LINKS.items():
 assert set(ss)<=set().union(*(membership[f] for f in fs)),(name,ss)
new=[]
for path in (ROOT/'clips').glob('*.clp'):
 for expr in parse(path.read_text()):
  if expr.head!='defrule' or path.name=='seed.clp':continue
  name=expr.children[1].value
  if name in mapping:continue
  fs,ss,ps=LINKS.get(name,([],[],['C17']))
  kind='elicitation' if name.startswith('ask-') else 'advisory' if name.endswith('-action') or name=='task-mood-tradeoff' else 'evaluation' if name.startswith(('evaluate-','ceiling-light','mandatory-','mood-priority')) else 'derivation' if path.stem=='design_reasoning' else 'control'
  mapping[name]=dict(module=path.stem,families=fs,source_ids=ss,policies=ps,kind=kind,engineering_id='ENG-'+name,coverage='partial' if kind!='advisory' else 'advisory',validation='Scoped prototype interpretation; digital proxies and control contracts are engineering choices, not professional validation.',tests=['tests/test_upgrade.py','tests/test_production_coverage.py'])
  new.append(name)
native=environment()
assert set(mapping)=={r.name for r in native.rules()}
p.write_text(json.dumps(mapping,indent=2)+'\n')
(ROOT/'knowledge/reasoning_upgrade_changes.json').write_text(json.dumps(dict(new_rules=sorted(set(new)|set(json.loads((ROOT/'knowledge/reasoning_upgrade_changes.json').read_text())['new_rules']) if (ROOT/'knowledge/reasoning_upgrade_changes.json').exists() else new),baseline_rules=182,implementation='context/requirement/strategy chains, native integrity gates and evidence versioning'),indent=2)+'\n')
print(len(mapping),'mapped rules; new',len(new))
