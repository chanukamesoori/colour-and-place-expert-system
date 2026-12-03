"""Document recorded before/after executions without inventing domain validation."""
import json,gzip,statistics,sys
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
OUT=ROOT/'artifacts/upgrade';DOC=ROOT/'docs'
read=lambda p:json.loads(p.read_text())

def main():
 parity=read(OUT/'tally-parity.json');assert len(parity)==16 and all(x['semantic_parity'] for x in parity)
 lines=['# Before and after recommendations — 3 December 2026','',
 'Sixteen identical fictional input briefs were captured before semantic edits and rerun after the upgrade. The baseline had 182 productions / 2,067 candidates; the final implementation has 219 productions / 6,531 candidates before retained-surface deduplication. Candidate IDs changed to canonical schedule identities, so comparison below uses parent IDs **and actual surface schedules**, not ID equality. Changed output is evidence of decision sensitivity, not proof of professional quality.', '',
 'Each raw `.json.gz` contains the input facts, initial facts, phase agendas (first 100 entries), complete actual firing log, final derived criteria, all rejected candidates, selected alternatives, advice, assurance and missing information. Final files also include structured observations/requirements/strategies and the inference-time source bundle. These are normal runs; only the separate detailed visualization demonstration records every intermediate fact/activation change.', '',
 'Inputs/harness: `artifacts/upgrade/cases.py`, `compare.py`. Baseline: `artifacts/upgrade/baseline/`; final: `artifacts/upgrade/final/`. The companion native regressions exercise assurance transitions, duplicate evidence and actual material-review revisions; a single static brief cannot demonstrate those state transitions.', '',
 '| Case | Before pool / rejected / selected | After pool / rejected / selected | Engine seconds before → after | New criterion keys |','|---|---|---|---|---|']
 details=[];records=[]
 for path in sorted((OUT/'final').glob('*.json')):
  name=path.stem;b=read(OUT/'baseline'/path.name);a=read(path)
  old=json.loads(gzip.decompress((OUT/'baseline'/(name+'.json.gz')).read_bytes()));new=json.loads(gzip.decompress((OUT/'final'/(name+'.json.gz')).read_bytes()))
  # The new schema adds no input values to these fixed briefs.
  assert old['inputs']==new['inputs'],name
  bc=Counter(c['status'] for c in old['candidates']);ac=Counter(c['status'] for c in new['candidates'])
  keys=lambda r:{x['key'] for c in r['candidates'] for x in c['criteria']}
  added=sorted(keys(new)-keys(old))
  lines.append(f"| {name} | {b['pool']} / {bc['rejected']} / {len(b['selected'])} | {a['pool']} / {ac['rejected']} / {len(a['selected'])} | {b['seconds']:.3f} → {a['seconds']:.3f} | {', '.join(added) or 'None'} |")
  schedules=lambda xs:[dict(parent=c['parent'],colors=c['colors'],status=c['status'],assurance=c['assurance']['level']) for c in xs]
  record=dict(case=name,identical_inputs=True,before_statuses=dict(bc),after_statuses=dict(ac),before=schedules(b['selected']),after=schedules(a['selected']),added_criteria=added,requirements=new.get('requirements',[]),strategies=new.get('strategies',[]),new_fired_rules=sorted(set(a['fired'])-set(b['fired'])))
  records.append(record)
  details+=['',f'## {name}', '',f"Actual firings: {b['firings']:,} → {a['firings']:,}. Final statuses: {dict(ac)}. Next question: {old['next_question']} → {new['next_question']}.", '', 'Input facts (values supplied by the fictional brief):', '```json',json.dumps({k:dict(value=v['value'],status=v['status']) for k,v in new['inputs'].items()},indent=2),'```','', '| Stage | Parent | Wall | Ceiling | Floor | Accent | Suitability / assurance |','|---|---|---|---|---|---|---|']
  for label,data in [('Before',b),('After',a)]:
   for c in data['selected']:
    colors=c['colors'];details.append(f"| {label} | {c['parent']} | {colors['wall']} | {colors['ceiling']} | {colors['floor']} | {colors['accent']} | {c['status']} / {c['assurance']['level']} |")
   if not data['selected']:details.append(f'| {label} | No selected alternative | — | — | — | — | See hard failures / brief conflicts in raw criteria |')
  details+=['','New fired productions: '+(', '.join(record['new_fired_rules']) or 'None')+'.', '', 'Structured objective keys: '+(', '.join(sorted({r['key'] for r in new.get('requirements',[])})) or 'None')+'. Strategies: '+(', '.join(sorted({r['key'] for r in new.get('strategies',[])})) or 'None')+'.', '',f"Recorded evidence: [before](../artifacts/upgrade/baseline/{name}.json.gz), [after](../artifacts/upgrade/final/{name}.json.gz)."]
 (OUT/'comparison-summary.json').write_text(json.dumps(records,indent=2)+'\n')
 lines+=['','## Interpretation','',
 'Essential width now has an explicit candidate outcome; previously absent assessment is not treated as success. Wet-floor and contradictory-essential-goal cases still reject. New task, role, brightness and retained-anchor criteria account for additional sensitivity. Retained materials remain unchanged in eligible/provisional proposals. Missing physical evidence still prevents a specification claim; tests do not insert fabricated evidence to make these cases pass.', '',
 'The `review-change` static row is supplemented by `test_failed_review_survives_preference_and_restore`, `test_review_reassessment_retains_history` and the material-evidence regression. The `assurance` row is supplemented by native tally transitions: known=0/unknown=0 now yields only insufficient, known>0/unknown=0 conditional, and known>0/unknown>0 limited. Duplicate-criterion and boundary regressions exercise states not naturally generated by every catalogue brief.', '',
 'No expert-rated optimum or held-out professional dataset was provided. These are reproducible software and sensitivity comparisons. They establish repaired constraints and meaningful downstream effects, not measured aesthetic improvement.']+details
 (DOC/'BEFORE_AFTER_RECOMMENDATIONS.md').write_text('\n'.join(lines)+'\n')
 before=[r['before_seconds'] for r in parity];after=[r['after_seconds'] for r in parity]
 final=[read(p)['seconds'] for p in (OUT/'final').glob('*.json')]
 perf=['# Performance comparison — 3 December 2026','',
 'The measured bottleneck was the native criterion tally join. The original rule joined each criterion against an absence-of-counted fact keyed through its fact index. The isolated repair stores a `counted` marker on the criterion itself and matches `counted no`, then modifies it once. Eligibility, counts and selection remain native CLIPS decisions.', '',
 '**Pure performance experiment:** before adding domain semantics or expanding candidates, the same sixteen briefs and same 2,067-candidate pools were run against the isolated tally refactor. All sixteen semantic comparisons passed: candidate identity, eligibility, criterion outcomes, ranking, assurance, selected alternatives, questions, missing inputs and explanations. Only engine fact IDs and the internal counting marker were normalized. Native firing/event order is not claimed identical.', '',
 '| Case | Original seconds | Tally-only seconds | Semantic parity |','|---|---:|---:|---|']
 perf += [f"| {r['case'].removesuffix('.json')} | {r['before_seconds']:.3f} | {r['after_seconds']:.3f} | Pass |" for r in parity]
 perf+=['',f'Median original {statistics.median(before):.3f} s; tally-only {statistics.median(after):.3f} s. Observed per-case speed ratios range {min(b/a for b,a in zip(before,after)):.2f}–{max(b/a for b,a in zip(before,after)):.2f}×. These are single observations per brief on this machine, not repeated-trial statistics or an SLA.', '',
 f'**Final expanded system:** {min(final):.3f}–{max(final):.3f} s (median {statistics.median(final):.3f} s) across the same sixteen input briefs, now evaluating up to 6,531 schedules and additional criteria. This is a different-workload result; it must not be merged with the pure optimization speedup.', '',
 'Timings wrap `app.engine.run`, including setup/import/assertions/inference/result serialization into Python objects; writing compressed evidence files is outside the timer. Existing detailed profiling in `artifacts/deep-audit/` isolated the tally scaling problem. Phase firing counts/agenda records and complete results for the original and tally-only runs are retained in `artifacts/upgrade/baseline/` and `tally-only/`; the explicit equality result is `tally-parity.json`.', '',
 'Other bounded improvements: question-only evaluation avoids proposal expansion; normal evaluation defers candidate assertion until after context inference; existing Streamlit result caches now include knowledge hashes; detailed native watches remain opt-in. No semantic candidate pruning or approximate inference was introduced. Full native fact/activation traces cost substantially more memory and export time than normal runs.', '',
 'Reproduction: restore the local baseline checkpoint in an isolated checkout, run the fixed brief harness, apply only the `counted`-slot/count-criterion optimization, and compare the preserved candidate outcomes before applying any domain/ranking/proposal changes. `compare.py final` reruns current outcomes; it cannot recreate the historical isolated code merely by changing its output directory name. The preserved before/tally-only raw results are the experiment evidence.']
 (DOC/'PERFORMANCE_COMPARISON.md').write_text('\n'.join(perf)+'\n')
 print(json.dumps(dict(cases=len(records),pure_parity=len(parity),final_seconds=[min(final),max(final)])))
if __name__=='__main__':main()
