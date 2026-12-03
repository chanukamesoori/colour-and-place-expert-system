"""Reconcile manually reviewed family dispositions with explicit native-rule mappings.
Documentation only: this does not generate inference rules from source prose.
"""
import json,sys
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from app.knowledge_graph import build_model

def main():
 model=build_model();read=lambda n:json.loads((ROOT/'knowledge'/n).read_text())
 previous={x['id']:x for x in read('completion_audit.json')}
 coverage={x['id']:x for x in model['coverage']}
 new=set(read('reasoning_upgrade_changes.json')['new_rules'])
 labels={'A':'Explicit CLIPS reasoning','B':'Retain/merge existing scoped rules','C':'Questionnaire workflow','D':'Calculation-assisted reasoning','E':'Physical verification workflow','F':'Background/reference','G':'Insufficient evidence or representation'}
 rows=[]
 for family in model['families']:
  fid=family['id'];old=previous[fid];cov=coverage[fid]
  rules=[r for r in model['rules'] if r['scope']=='application' and fid in r['mapping'].get('families',[])]
  names={r['name'] for r in rules};kinds={r['mapping']['kind'] for r in rules}
  category=old['classification']
  if names & new and kinds-{'advisory'}:category='A'
  elif names and category not in {'C','D','E'}:category='B'
  if fid in {'MR-175','MR-176'}:category='D'
  notes=old['justification']
  if names & new:notes='Extended only the explicit branches listed below. Intermediate observations/requirements/strategies, inquiry or evaluation now have native witnesses. Deferred branches and physical validation remain open.'
  elif names:notes='Retained existing scoped productions. Shared criterion keys are now merged before tallying; family-wide equivalence is not assumed. '+old['justification']
  consumers=sorted({next(r['name'] for r in model['rules'] if r['id']==e['target']) for r in rules for e in model['precise_dependencies'] if e['source']==r['id']})
  row=dict(id=fid,title=family['title'],module=family['module'],classification=category,classification_label=labels[category],current_coverage=cov['status'],decision=notes,
    relevance=old['relevance'],original_triggers=[dict(id=b['id'],condition=b['condition'],action=b['action']) for b in family['branches']],
    source_references=[dict(id=b['id'],source=b['source'],reference=b['reference']) for b in family['branches']],
    duplication='Merge only identical candidate/key/surface/scene criteria; preserve criterion-origin. Distinct objectives and contextual branches are not duplicates.',
    required_inputs=[dict(rule=r['name'],conditions=r['reads']) for r in rules],
    unimplemented_input_needs='For each deferred original trigger above, obtain explicit scoped user/product/measurement facts and review its predicate before implementation; source prose is not an executable specification.',
    measurement_dependency=old['measurements'],symbolic_representation=[r['name'] for r in rules],
    derived_facts=[dict(rule=r['name'],outputs=r['writes']) for r in rules],downstream_consumers=consumers,
    consumer_qualification='Slot/phase-compatible potential consumers; native tests prove witnessed paths, not every graph edge. Advice and question are terminal user workflows, not candidate ranking.',
    policies=sorted({p for r in rules for p in r['mapping']['policies']}),tests=cov['tests'],
    linked_branches=cov['linked_source_branches'],deferred_branches=cov['deferred_source_branches'],
    validation='Native software witnesses for mapped rules; no independent source-page revalidation, professional suitability or full-family implementation.',
    priority='Implemented scoped increment' if names & new else 'Retained tested subset' if names else 'Deferred: '+labels[category],
    expected_benefit=family['title']+'; benefit is a proposed objective for deferred branches, not a demonstrated outcome.')
  rows.append(row)
 assert len(rows)==len({r['id'] for r in rows})==240
 (ROOT/'knowledge/family_implementation_audit.json').write_text(json.dumps(rows,indent=2)+'\n')
 text=['# Knowledge family implementation audit — 3 December 2026','',
 'All 240 families are accounted for. A–G below describe implementation disposition, **not completeness**. Existing source records and family aggregations are unchanged. The prior manually reviewed `completion_audit.json` dispositions are reconciled with the current explicit rule map; this audit never compiles natural-language triggers. Deferred classifications are proposals, not workflow implementation credit.',
 '', '| Class | Disposition | Families |','|---|---|---:|']
 counts=Counter(r['classification'] for r in rows)
 text += [f'| {c} | {label} | {counts[c]} |' for c,label in labels.items()]
 text += ['', '**Current implementation:** 30 partial, 52 advisory-only, 158 unimplemented; zero fully implemented. The machine-readable [family audit](../knowledge/family_implementation_audit.json) contains exact input patterns, output expressions, potential consumers, original triggers/references, tests, evidence dependencies, policy links and deferred branches for every family. This document summarizes the same records.', '',
 'The current source-linked task, role, spatial and lighting chains improve decision sensitivity. Material/shading/CRI/exterior workflows prescribe specific review actions; they do not prove physical compatibility or earn extra ranking votes. Calculation dispositions retain authored Python arithmetic with CLIPS interpretation. Advice-only families stay advisory. Counts are not a quality score.', '',
 '| Family | Disposition | Current coverage | Explicit productions | Deferred branches |','|---|---|---|---|---|']
 for r in rows:text.append(f"| {r['id']} — {r['title']} | {r['classification']} | {r['current_coverage']} | {', '.join(r['symbolic_representation']) or 'None'} | {', '.join(r['deferred_branches']) or 'None; family validation still pending'} |")
 text+=['','## Per-family rationale and evidence']
 for r in rows:
  text+=['',f"### {r['id']} — {r['title']}",'',r['decision'],
   '', 'References: '+ '; '.join(f"{s['id']} ({s['source']}, {s['reference']})" for s in r['source_references'])+'.',
   '', 'Inputs/outputs: '+('; '.join(f"{x['rule']}: "+', '.join(sorted({p['template'] for p in x['conditions']})) for x in r['required_inputs']) or r['unimplemented_input_needs']),
   '', 'Tests: '+(', '.join(r['tests']) or 'No executable mapping; no implementation credit.')+' Validation: '+r['validation']]
 (ROOT/'docs/KNOWLEDGE_FAMILY_IMPLEMENTATION_AUDIT.md').write_text('\n'.join(text)+'\n')
 print(json.dumps(dict(counts=counts,families=len(rows))))
if __name__=='__main__':main()
