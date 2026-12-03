"""Native CLIPS orchestration, with no Python expert selection or ranking."""
import re
import clips
from .data import ROOT, read
from .facts import Answer, CATALOG
from .candidates import enumerate_candidates, candidate_facts
from .colour_math import illuminance_ratio

S = clips.Symbol

class TraceRouter(clips.Router):
    def __init__(self):
        super().__init__('native-trace', 30)
        self.parts=[]
    def query(self, name): return name in ('stdout','wtrace')
    def write(self, name, message): self.parts.append(message)

def environment():
    env=clips.Environment()
    env.strategy=clips.Strategy.DEPTH
    env.load(str(ROOT/'clips/templates.clp'))
    for path in sorted((ROOT/'clips').glob('*.clp')):
        if path.name not in {'templates.clp','seed.clp'}: env.load(str(path))
    env.reset()
    return env

def serial(value):
    if isinstance(value, clips.Symbol): return str(value)
    if isinstance(value, tuple): return [serial(v) for v in value]
    return value

def fact_record(fact):
    return {'fact_id':fact.index,'template':fact.template.name, **{k:serial(v) for k,v in fact}}

def run(answers=None, *, candidates=None, reviews=(), consultation_id="local", trace_details=False):
    """Fresh environment on every run. reviews are explicit per-candidate evidence."""
    if not isinstance(consultation_id,str) or not consultation_id or len(consultation_id)>200: raise ValueError("Invalid consultation identifier")
    reviews=tuple(reviews)
    answers=answers or {}
    validated={k:(v if isinstance(v,Answer) else Answer(k,v)).validated() for k,v in answers.items()}
    if any(k!=a.key for k,a in validated.items()): raise ValueError('Answer key mismatch')
    env=environment();router=TraceRouter();env.add_router(router)
    template=env.find_template('input')
    for key,q in CATALOG.items():
        a=validated.get(key,Answer(key,status='unknown'))
        value=a.value if isinstance(a.value,(int,float)) else (a.value if q['type']=='hex' and a.status=='known' else S(a.value))
        template.assert_fact(key=S(key),supplied=S('yes' if key in validated else 'no'),scope=S(q['scope']),**{'scope-id':S(q['scope_id']), 'consultation-id':consultation_id},value=value,status=S(a.status),provenance=S(a.provenance),reference=a.reference)
    for key,value in read('prototype_parameters.json')['parameters'].items():
        env.find_template('parameter').assert_fact(key=S(key),value=value)
    if all(k in validated and validated[k].status=='known' for k in ('indoor_lux','outdoor_lux')):
        env.find_template('parameter').assert_fact(key=S('illuminance-ratio'),value=illuminance_ratio(validated['indoor_lux'].value,validated['outdoor_lux'].value))
    def prepare_candidates():
        nonlocal candidates
        candidates=enumerate_candidates(validated) if candidates is None else candidates
        candidates=sorted(candidates,key=lambda c:c.id)
        if len({c.id for c in candidates})!=len(candidates): raise ValueError('Duplicate candidate IDs')
        for seq,c in enumerate(candidates):
            env.find_template('candidate').assert_fact(id=S(c.id),parent=S(c.parent),signature='|'.join(c.colors[k] for k in ('wall','ceiling','floor','accent')),seq=seq)
            for row in candidate_facts(c):
                surface=row.pop('surface')
                env.find_template('swatch').assert_fact(candidate=S(c.id),surface=S(surface),retained=S('yes' if validated.get('retained_'+surface,Answer('retained_'+surface,status='unknown')).status=='known' else 'no'),**row)
        candidate_ids={c.id for c in candidates};seen_reviews=set()
        for r in reviews:
            if r['candidate'] not in candidate_ids or r['scene'] not in {'day','evening'} or r['status'] not in {'satisfied','unsatisfied'} or not r.get('reference','').strip():
                raise ValueError('Review needs an existing candidate, day/evening scene, explicit outcome and evidence reference')
            identity=(r['candidate'],r['scene'])
            if identity in seen_reviews: raise ValueError('Duplicate candidate/scene review')
            seen_reviews.add(identity)
            env.find_template('review').assert_fact(candidate=S(r['candidate']),scene=S(r['scene']),status=S(r['status']),reference=r['reference'])
    initial_facts={str(f.index):fact_record(f) for f in env.facts()}
    env.eval('(watch rules)')
    if trace_details:
        env.eval('(watch facts)')
        env.eval('(watch activations)')
    phases=[];fired=0
    for name in ('elicit','infer','evaluate','complete','tally','rank','explain'):
        if trace_details: router.parts.append(f'\n@@PHASE {name}\n')
        if name=='evaluate':
            if trace_details:router.parts.append('\n@@CONTROL\n')
            prepare_candidates()
        if name=='rank':
            env.find_template('cursor').assert_fact()
            env.find_template('champion').assert_fact()
        phase=env.find_template('phase').assert_fact(name=S(name))
        agenda=list(env.activations())
        phases.append({'phase':name,'activation_count':len(agenda),'agenda':[{'rule':a.name,'salience':a.salience,'activation':str(a)} for a in agenda[:100]],'snapshot_limit':100})
        phase_firings=env.run()
        phases[-1]["firings"]=phase_firings
        fired+=phase_firings
        if trace_details: router.parts.append('\n@@CONTROL\n')
        phase.retract()
    records=[fact_record(f) for f in env.facts()]
    def rows(t): return [f for f in records if f['template']==t]
    tally={f['candidate']:f for f in rows('tally')}
    assurance={f['candidate']:f for f in rows('assurance')}
    criteria={c.id:[] for c in candidates}
    for item in rows('criterion'):criteria[item['candidate']].append(item)
    choice=sorted(rows('chosen'),key=lambda r:r['rank'])
    choices={r['candidate']:r['rank'] for r in choice}
    evaluations=[]
    for c in candidates:
        t=tally[c.id]
        evaluations.append({**c.to_dict(),**{k:v for k,v in t.items() if k not in {'template','fact_id','candidate'}},'rank':choices.get(c.id),'coverage':round(100*t['known']/t['total'],1) if t['total'] else None,'assurance':assurance[c.id], 'criteria':criteria[c.id]})
    trace=''.join(router.parts)
    from .evidence import bundle_hashes
    provenance_bundle={name:read(name) for name in ('executable_rule_map.json','source_index.json','source_rule_registry.json')}
    return {'provenance_bundle':provenance_bundle,'knowledge_hashes':bundle_hashes(),'schema_version':'2.0','consultation_id':consultation_id,'inputs':{k:{**a.to_dict(),'consultation_id':consultation_id,'scope':CATALOG[k]['scope'],'scope_id':CATALOG[k]['scope_id']} for k,a in validated.items()},'reviews':list(reviews),'next_question':next((r['key'] for r in rows('next-question')),None),'questions':rows('question-request'),'advice':rows('advice'),'missing_inputs':rows('information-gap'),'requirements':rows('design-requirement'),'strategies':rows('design-strategy'),'observations':rows('contextual-observation'),'unresolved_requirements':rows('unresolved-requirement'),'ranking_notes':rows('ranking-note'),'criterion_origins':rows('criterion-origin'),'hues':rows('hue'),'support':rows('support'),'measures':rows('measure'),'candidates':evaluations,'selected_ids':[r['candidate'] for r in choice],'phases':phases,'native_trace':trace,'fired_rules':list(dict.fromkeys(re.findall(r'FIRE\s+\d+\s+(\S+):',trace))),'firings':fired,'initial_facts':initial_facts,'compiled_rules':len(list(env.rules())),'ranking':'CLIPS: eligible before provisional; functional task fit, then valuable and optional satisfied criteria; stable candidate ID breaks ties. Rejected candidates never selected. Applicable criterion scopes are shared across the candidate pool.','limitations':['Conceptual digital colours; no physical lighting simulation.','No professional validation or compliance certification.','Source records are candidate knowledge; deferred coverage remains visible.']}
