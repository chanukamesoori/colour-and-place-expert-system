"""Rebuild all offline knowledge documentation from source and a real CLIPS run."""
import hashlib
import gzip
import json
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from app.data import ROOT
from app.knowledge_graph import build_model, dependency_analysis, domain_graph, consultation_conflict_graph
from app.graph_exports import (cards_svg, graph_svg, rule_svg, overview_sections, overview_pdf,
                               hierarchy_svg, inventory_csv, graph_html, coverage_report, conflict_sections, timeline_svg)
from app.engine import run, environment
from app.inference_trace import native_events, observed_graph


def filename(rule):
    return rule['scope']+'--'+rule['name'].replace('::','--')+'.svg'


def main():
    out=ROOT/'docs/knowledge_visualization';out.mkdir(exist_ok=True)
    individual=out/'individual_rules';individual.mkdir(exist_ok=True)
    model=build_model()
    env=environment()
    if {r.name for r in env.rules()} != {r['name'] for r in model['rules'] if r['scope']=='application'}:
        raise ValueError('Parser inventory differs from native application environment')
    import clips
    seed=clips.Environment();seed.load(str(ROOT/'clips/seed.clp'))
    if {r.name for r in seed.rules()} != {r['name'] for r in model['rules'] if r['scope']=='seed'}:
        raise ValueError('Parser inventory differs from native seed environment')
    if model['issues']:raise ValueError(model['issues'])
    def write(name,content):
        (out/name).write_text(content,encoding='utf-8')
    write('MODEL.json',json.dumps(model,indent=2,ensure_ascii=False)+'\n')
    write('RULE_INVENTORY.csv',inventory_csv(model))
    write('TEMPLATE_INVENTORY.json',json.dumps(dict(templates=model['templates'],deffacts=model['deffacts']),indent=2)+'\n')
    overview=overview_sections(model)
    write('KNOWLEDGE_BASE_OVERVIEW.svg',cards_svg('Colour & Place · knowledge base overview',overview))
    (out/'KNOWLEDGE_BASE_OVERVIEW.pdf').write_bytes(overview_pdf(overview))
    write('COMPLETE_RULE_NETWORK.html',graph_html(model))
    domain=domain_graph(model)
    write('DOMAIN_KNOWLEDGE_GRAPH.html',graph_html(model,domain['nodes'],domain['edges'],'Domain reasoning: actual intermediate template dependencies'))
    provenance_nodes=[n for n in model['nodes'] if n['type'] in {'book','source','family','rule'}]
    ids={n['id'] for n in provenance_nodes}
    write('SOURCE_PROVENANCE_GRAPH.html',graph_html(model,provenance_nodes,[e for e in model['edges'] if e['source'] in ids and e['target'] in ids],'Source evidence and scoped executable links'))
    write('COMPATIBLE_DEPENDENCY_GRAPH.html',graph_html(model,[n for n in model['nodes'] if n['type']=='rule'],model['precise_dependencies'],'Slot/phase-compatible potential dependencies'))
    write('COMPLETE_RULE_NETWORK.svg',graph_svg(model['nodes'],model['edges'],'Complete static network · use HTML to filter and inspect'))
    write('KNOWLEDGE_HIERARCHY.svg',hierarchy_svg(model))
    rule_nodes=[n for n in model['nodes'] if n['type']=='rule']
    write('RULE_DEPENDENCY_GRAPH.svg',graph_svg(rule_nodes,model['dependencies'],'Potential template dependencies · not execution order'))
    write('RULE_DEPENDENCY_GRAPH.html',graph_html(model,rule_nodes,model['dependencies'],'Potential rule dependencies'))
    write('DEPENDENCY_ANALYSIS.json',json.dumps(dependency_analysis(model),indent=2)+'\n')
    write('CONFLICT_RESOLUTION_MAP.svg',cards_svg('Conflict resolution · agenda versus design decisions',conflict_sections(model),connectors=False))
    write('KNOWLEDGE_COVERAGE_REPORT.md',coverage_report(model))
    for rule in model['rules']:write('individual_rules/'+filename(rule),rule_svg(rule,model))
    # Actual engine execution, fictional brief explicitly labelled; no fabricated physical evidence.
    answers={'room_type':'living_room','theme':'tropical_natural','daylight_level':'low','spatial_goal':'higher','spatial_priority':'valuable'}
    result=run(answers,consultation_id='visualization-demonstration',trace_details=True)
    conflicts=consultation_conflict_graph(result)
    write('ACTUAL_CONFLICT_OUTCOMES.html',graph_html(model,conflicts['nodes'],conflicts['edges'],'Actual fictional consultation criteria and decisions'))
    trace=native_events(result)
    if len(trace['events'])!=result['firings'] or trace['unresolved']:raise ValueError('Detailed native trace did not reconcile')
    graph=observed_graph(trace,model)
    write('EXAMPLE_NATIVE_TRACE.txt',result['native_trace'])
    write('INFERENCE_TIMELINE.svg',timeline_svg(result))
    # Complete result allows independent replay of all events; never truncate exported evidence.
    for name,payload in [('EXAMPLE_CONSULTATION.json',result),('EXAMPLE_TRACE.json',trace)]:
        (out/(name+'.gz')).write_bytes(gzip.compress((json.dumps(payload,ensure_ascii=False)+'\n').encode(),mtime=0))
        # Superseded generated files only, never original evidence.
        (out/name).unlink(missing_ok=True)
    write('OBSERVED_DEPENDENCY_GRAPH.html',graph_html(model,graph['nodes'],graph['edges'],'Observed fact-version support · demonstration'))
    write('OBSERVED_DEPENDENCY_GRAPH.svg',graph_svg(graph['nodes'],graph['edges'],'Observed fact-version support · demonstration run only'))
    examples=[]
    for phase in result['phases']:
        event=next((e for e in trace['events'] if e['phase']==phase['phase']),None)
        if event:examples.append((f"{phase['phase'].upper()} · event {event['order']} · {event['rule']}",event['native']+'\n'+'\n'.join(c['operation']+' '+c['expression'] for c in event['changes'])))
    examples.append(('ACTUAL OUTCOME',f"{len(result['candidates'])} evaluated; {sum(c['status']=='rejected' for c in result['candidates'])} rejected.\nSelected IDs: {', '.join(result['selected_ids'])}\nNo physical sample/manufacturer evidence was invented; selections remain provisional."))
    write('ACADEMIC_INFERENCE_EXAMPLE.svg',cards_svg('Actual CLIPS execution · fictional room brief',examples))
    write('ACADEMIC_PRESENTATION.md', '# Lecturer walkthrough\n\n1. Open KNOWLEDGE_BASE_OVERVIEW.svg or PDF: distinguish source records, families and executable productions.\n2. Explain Facts → matching → conflict set → agenda ordering → firing → new facts → recommendations → explanations. Python advances the explicit phases; CLIPS forward chaining operates within each.\n3. Open COMPLETE_RULE_NETWORK.html and focus count-criterion. Inspect exact gates and actions, then upstream/downstream dependencies.\n4. Explain that C01/C14 hard gates are different from salience. Open CONFLICT_RESOLUTION_MAP.svg.\n5. Open ACADEMIC_INFERENCE_EXAMPLE.svg and EXAMPLE_NATIVE_TRACE.txt. This is a real run of a fictional living-room brief, not an observed physical room.\n6. In Streamlit, use Knowledge Base Visualizer → Live Inference Trace → capture current consultation. Inspect an assertion and its later positive support edge. Change an answer and recapture; old traces are invalidated.\n7. Show Coverage Audit: deferred records remain visible, and no fully implemented family or professional compliance is claimed.\n')
    # Inventory every stored legacy firing log without inventing intermediate fact provenance.
    archive=[]
    for path in sorted((ROOT/'artifacts').rglob('*')):
        if not path.is_file() or path.suffix not in {'.json','.txt'}:continue
        raw=path.read_text(errors='replace')
        payload=None
        if path.suffix=='.json':
            try:payload=json.loads(raw)
            except ValueError:continue
        if isinstance(payload,dict) and 'native_trace' in payload:
            parsed=native_events(payload)
        elif path.suffix=='.txt' and 'FIRE ' in raw:
            parsed=native_events(dict(native_trace=raw))
        else:continue
        archive.append(dict(file=str(path.relative_to(ROOT)),sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                            events=parsed['events'],detailed=parsed['detailed'],limitation=parsed['limitation']))
    write('RECORDED_TRACE_INDEX.json',json.dumps(archive,ensure_ascii=False)+'\n')
    write('GRAPH_LEGEND.md','''# Graph legend

Input/control/imported fact schemas: blue rounded nodes. Derived fact schemas: sage rounded nodes.
Rules: forest rectangles. Families: clay rectangles. Source records: grey rectangles.
Policies: ochre hexagons. Potential recommendation/advisory outputs: green rectangles. Rejection support: red hexagons.
The static SVG atlas uses rectangles/rounded rectangles; HTML adds hexagons and inspection controls.

FACT_REQUIRED_BY_RULE is a structural pattern edge. NOT means absence; OR is alternative; it does not mean the fact must be present.
RULE_ASSERTS_FACT / RULE_MODIFIES_FACT / RULE_RETRACTS_FACT name explicit RHS operations; conditional actions remain conditional.
RULE_SUPPORTS_RECOMMENDATION / RULE_SUPPORTS_REJECTION point to exact potential output expressions, not actual recommended candidates.
FAMILY_IMPLEMENTED_BY_RULE means only the scoped partial/advisory mapping, never complete family implementation.
SOURCE_SUPPORTS_FAMILY and SOURCE_SUPPORTS_RULE come from explicit registry/crosswalk/mapping IDs.
POLICY_GOVERNS_RULE comes from the executable rule map.
POTENTIAL_TEMPLATE_DEPENDENCY means shared write/read templates without slot compatibility, phase reachability or negative-CE solving.
OBSERVED_EXECUTION_DEPENDENCY requires a native fact version produced by one firing and a positive fact ID in another firing's basis. It does not prove causal necessity, negative support or consecutive execution.

Use search/module/book/status filters to choose a focus, then upstream/downstream depth to hide unrelated nodes. The focus view retains neighbors regardless of filters for context. All filtered nodes explicitly displays the full subset. Click/select a node for details; wheel/buttons zoom; drag pans; Reset restores the initial view. Source books use original B01–B12 identifiers; titles are in MODEL.json.

Fully implemented, partial, advisory, deferred and unimplemented are distinct coverage concepts. This repository has zero fully implemented families. Six seed productions are isolated and never receive application coverage credit. Legacy traces have unavailable intermediate facts, not reconstructed assertions.
''')
    c=model['counts'];analysis=dependency_analysis(model)
    report=f'''# Knowledge base visual report

Generated from repository source, explicit mappings and native clipspy environments. Rebuild with `.venv/bin/python scripts/generate_knowledge_visualization.py`.

## Inventory

{c['application_rules']} application productions and {c['seed_rules']} isolated seed productions: **{c['all_rules']} total**, all visualized individually. {c['templates']} explicit template declarations across both environments; {len(model['deffacts'])} deffacts constructs. All application constructs are in native CLIPS module MAIN; source file/mapping modules and the {len(model['modules'])} source-family categories are separate views.

{c['families']} families, {c['sources']} source records, {c['policies']} adopted conflict policies. Original source books are retained in MODEL.json. All source records have family membership; explicit source-to-rule edges use only executable_rule_map.json. No source prose becomes executable logic.

## Coverage

See KNOWLEDGE_COVERAGE_REPORT.md for every family and source branch and percentages with denominators. Fully implemented family count is zero. Every discovered production has an SVG; visualization completeness is not knowledge implementation completeness.

## Static dependencies and parsing

{len(model['dependencies'])} conservative template-level dependency edges; {len(analysis['potential_cycles'])} potential strongly connected components; {len(analysis['isolated'])} isolated productions; {len(analysis['terminal'])} terminal productions in this structural graph. See DEPENDENCY_ANALYSIS.json. These are possible write/read interactions, including negation and conditional writes, not a proof of compatible slot values, attainable cycles, consecutive firing or logical causality. All facts read retain their original conditional context.

A lexical, balanced S-expression parser preserves comments/strings, offsets, variable bindings, AND/OR/NOT, tests and nested actions. Unknown conditional constructs, indirect fact mutation and unknown function side effects are preserved and marked unresolved. Current unresolved production constructs: {sum(bool(r['unresolved']) for r in model['rules'])}/{len(model['rules'])}. Inventory names are cross-checked with actual application and isolated seed CLIPS environments. This parser is not a complete CLIPS evaluator or theorem prover.

## Conflict resolution and uncertainty

Salience and depth order native agenda activations; Python advances named phases. Criterion evaluation and tally/ranking rules implement domain policies separately. Essential failure cannot be offset by styling; mandatory unknown remains provisional. Ranking prefers eligible before provisional, then functional, valuable and optional satisfaction, with deterministic candidate-ID order and distinct parent/signature selection. Assurance and evidence coverage remain separate from fit; unknown is not false and coverage is not probability.

## Actual execution evidence

The documented demonstration uses a fictional living-room brief with low daylight, tropical-natural theme and a valuable higher-ceiling goal. This is actual CLIPS execution, with no invented physical measurements or sign-offs: {result['firings']} firings, {len(result['candidates'])} candidates, {len(result['selected_ids'])} selected alternatives. EXAMPLE_CONSULTATION.json.gz and EXAMPLE_NATIVE_TRACE.txt retain the full run. EXAMPLE_TRACE.json.gz contains {len(trace['events'])} firing events and {len(trace['activations'])} native activation additions/removals. Gzip is lossless and uses Python's standard library. {len(trace['edges'])} observed positive fact-version support events aggregate into {len(graph['edges'])} rule-pair edges. The academic figure selects explicitly numbered events; complete exports are not truncated.

Detailed capture is opt-in; native watches do not change the rules, agenda strategy or phases. Intermediate modifications appear as native retract/assert pairs. Trace versioning prevents linking a later modified fact to an earlier producer. Negative/test CE support is unavailable. Legacy recorded logs are indexed in RECORDED_TRACE_INDEX.json ({len(archive)} files); they cannot prove intermediate assertions. Duplicate saved runs are separate evidence files, not independent corroboration.

## Files and use

Open COMPLETE_RULE_NETWORK.html directly offline or use the new Streamlit page and its eight tabs. Search/select/filter, zoom/pan, show directional neighborhoods, inspect exact rules and download visible SVGs. Full static atlases are large by design; use the HTML for drill-down. KNOWLEDGE_HIERARCHY.svg lists all family branches and direct executable links, retaining evidence-only branches. Rules may appear under multiple families without becoming extra productions. Engineering/policy-only rules and the seed have explicit separate sections.

Overview SVG/PDF and ACADEMIC_INFERENCE_EXAMPLE.svg support a lecture explanation. individual_rules/ contains one SVG per environment-qualified rule ID. MODEL.json, TEMPLATE_INVENTORY.json, RULE_INVENTORY.csv and the coverage report support independent auditing. Source hashes are in MODEL.json and EXPORT_MANIFEST.json. Tests and actual browser/PDF verification are recorded in ../TEST_REPORT.md and ../../PROGRESS.md.

## Limits

Source page references retain the repository's original conventions and are not independently revalidated. No professional validation, code compliance, calibrated confidence, physical simulation or complete source-family implementation is claimed. Function calls and complex slot predicates are displayed faithfully; they are not executed by visualization code. This export reflects the upgraded reasoning productions; original source evidence remains unchanged. There are no remote scripts, fonts, CDN assets, API calls or runtime external services.
'''
    write('KNOWLEDGE_BASE_VISUAL_REPORT.md',report)
    manifest={str(p.relative_to(out)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(out.rglob('*')) if p.is_file() and p.name!='EXPORT_MANIFEST.json'}
    write('EXPORT_MANIFEST.json',json.dumps(dict(counts=c,files=manifest,source_hashes=model['hashes']),indent=2)+'\n')
    print(json.dumps(dict(**c,visualized=len(model['rules']),exported_files=len(manifest),trace_firings=len(trace['events']),trace_unresolved=len(trace['unresolved'])),indent=2))


if __name__=='__main__':main()
