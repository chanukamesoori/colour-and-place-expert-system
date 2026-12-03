"""Current answers plus append-only review events, with explicit applicability."""
from dataclasses import dataclass,field
from uuid import uuid4
from copy import deepcopy
from .facts import Answer,EVIDENCE_KEYS
from .engine import run
from .candidates import enumerate_candidates
from .evidence import identity,fingerprint,CONTEXT_KEYS

@dataclass
class Consultation:
    answers: dict=field(default_factory=dict)
    history: list=field(default_factory=list)
    identifier: str=field(default_factory=lambda:str(uuid4()))
    review_history: list=field(default_factory=list)
    material_evidence_history: list=field(default_factory=list)

    def answer(self,key,value='unknown',status='known',provenance='user',reference='',evidence_state=''):
        a=Answer(key,value,status,provenance,reference,evidence_state).validated()
        previous=self.answers.get(key)
        self.history.append(dict(self.answers));self.answers[key]=a
        if key in EVIDENCE_KEYS and a.status=='known':
            self.material_evidence_history.append(dict(id=str(uuid4()),event='recorded',key=key,answer=a.to_dict(),context={k:self.answers[k].to_dict() for k in CONTEXT_KEYS if k in self.answers}))
        if key in CONTEXT_KEYS and previous!=a:
            for evidence_key in EVIDENCE_KEYS:
                old=self.answers.get(evidence_key)
                if old and old.status=='known':
                    self.material_evidence_history.append(dict(id=str(uuid4()),event='requires_reassessment',key=evidence_key,answer=old.to_dict(),changed_context=key))
                    self.answers[evidence_key]=Answer(evidence_key,status='unknown',reference=old.reference,evidence_state='pending')
    def skip(self,key):self.answer(key,status='skipped')
    def back(self):
        if self.history:self.answers=self.history.pop()
    def reset(self):
        # Explicit new-consultation action; unlike answer/back, resets local records.
        self.answers.clear();self.history.clear();self.review_history.clear();self.material_evidence_history.clear();self.identifier=str(uuid4())

    def review_states(self,candidates=None):
        if not self.review_history:return []
        pool=enumerate_candidates(self.answers) if candidates is None else candidates
        by_schedule={tuple(sorted(c.colors.items())):c for c in pool}
        superseded={event.get('supersedes') for event in self.review_history}
        rows=[]
        for event in self.review_history:
            row=deepcopy(event);c=by_schedule.get(tuple(sorted(event['identity']['colors'].items())))
            current=identity(c.colors,self.answers,event['scene']) if c else None
            row['state']='superseded' if event['id'] in superseded else 'active' if current==event['identity'] else 'requires_reassessment'
            if event.get('withdrawn'):row['state']='superseded'
            if c:row['current_candidate']=c.id
            rows.append(row)
        return rows

    @property
    def reviews(self):
        return [{k:r[k] for k in ('candidate','scene','status','reference')} for r in self.review_states() if r['state']=='active' and not r.get('withdrawn')]

    def clear_reviews(self):
        # Explicit withdrawal is an event, not silent deletion of prior evidence.
        for r in self.review_states():
            if r['state']!='superseded':
                self.review_history.append({**{k:deepcopy(v) for k,v in r.items() if k not in {'state','current_candidate'}},'id':str(uuid4()),'supersedes':r['id'],'withdrawn':True})

    def record_review(self,candidate,scene,status,reference):
        pool={c.id:c for c in enumerate_candidates(self.answers)}
        if candidate not in pool:raise ValueError('Select a candidate belonging to the current brief.')
        if scene not in {'day','evening'} or status not in {'satisfied','unsatisfied'}:raise ValueError('Choose a lighting scene and explicit sample outcome.')
        if not isinstance(reference,str) or not reference.strip() or len(reference)>2000:raise ValueError('Provide an actual sample/evidence reference (1–2000 characters).')
        context=identity(pool[candidate].colors,self.answers,scene)
        previous=next((r for r in reversed(self.review_history) if r['identity']==context),None)
        self.review_history.append(dict(id=str(uuid4()),candidate=candidate,scene=scene,status=status,reference=reference.strip(),identity=context,fingerprint=fingerprint(context),supersedes=previous['id'] if previous else None))

    def evaluate(self,**kwargs):
        pool=kwargs.pop('candidates',None)
        if pool is None and self.review_history:pool=enumerate_candidates(self.answers)
        states=self.review_states(pool) if self.review_history else []
        active=[]
        # Same schedule under multiple catalogue parents is the same physical sample.
        for c in (pool or []) if states else []:
            for scene in ('day','evening'):
                context=identity(c.colors,self.answers,scene)
                match=next((r for r in reversed(states) if r['state']=='active' and not r.get('withdrawn') and r['identity']==context),None)
                if match:active.append(dict(candidate=c.id,scene=scene,status=match['status'],reference=match['reference']))
        result=run(self.answers,candidates=pool,consultation_id=self.identifier,reviews=kwargs.pop('reviews',active),**kwargs)
        result['review_history']=states
        result['material_evidence_history']=deepcopy(self.material_evidence_history)
        return result

    def export(self):return {k:a.to_dict() for k,a in self.answers.items()}
    def snapshot(self):
        return dict(schema_version='1.2',consultation_id=self.identifier,answers=self.export(),reviews=self.reviews,review_history=deepcopy(self.review_history),material_evidence_history=deepcopy(self.material_evidence_history))

    @classmethod
    def restore(cls,payload):
        if not isinstance(payload,dict):raise ValueError('Consultation must be a JSON object')
        version=payload.get('schema_version')
        if version is not None and version not in {'1.1','1.2'}:raise ValueError('Unsupported consultation snapshot version')
        raw=payload.get('answers') if version else payload
        if not isinstance(raw,dict):raise ValueError('Answers must be a JSON object')
        answers={k:Answer(**v).validated() for k,v in raw.items()}
        if any(k!=a.key for k,a in answers.items()):raise ValueError('Answer key mismatch')
        session=cls(answers=answers)
        if not version:return session
        identifier=payload.get('consultation_id')
        if not isinstance(identifier,str) or not identifier or len(identifier)>200:raise ValueError('Invalid consultation identifier')
        session.identifier=identifier
        reviews=payload.get('reviews',[])
        if not isinstance(reviews,list):raise ValueError('Reviews must be a list')
        keys=[(r.get('candidate'),r.get('scene')) for r in reviews if isinstance(r,dict)]
        if len(keys)!=len(reviews) or len(set(keys))!=len(keys):raise ValueError('Invalid or duplicate candidate/scene review')
        if version=='1.1':
            # Old IDs encode source order; resolve with the preserved legacy adapter.
            from .candidates import legacy_candidates
            legacy={c.id:c for c in legacy_candidates(answers)}
            for r in reviews:
                c=legacy.get(r.get('candidate'))
                if not c:raise ValueError('Legacy review candidate cannot be resolved; retain the original file for reassessment.')
                if r.get('scene') not in {'day','evening'} or r.get('status') not in {'satisfied','unsatisfied'} or not isinstance(r.get('reference'),str) or not r['reference'].strip():raise ValueError('Invalid legacy review')
                context=identity(c.colors,answers,r['scene'])
                session.review_history.append(dict(**r,id=str(uuid4()),identity=context,fingerprint=fingerprint(context),supersedes=None))
        else:
            events=payload.get('review_history',[])
            if not isinstance(events,list):raise ValueError('Review history must be a list')
            seen=set()
            for r in events:
                if not isinstance(r,dict) or not isinstance(r.get('id'),str) or r['id'] in seen:raise ValueError('Invalid review event identity')
                if r.get('supersedes') is not None and r['supersedes'] not in seen:raise ValueError('Invalid supersession history')
                if r.get('scene') not in {'day','evening'} or r.get('status') not in {'satisfied','unsatisfied'} or not isinstance(r.get('reference'),str) or not r['reference'].strip():raise ValueError('Invalid review event')
                context=r.get('identity',{})
                if not isinstance(context,dict) or context.get('scene')!=r['scene'] or not isinstance(context.get('colors'),dict) or r.get('fingerprint')!=fingerprint(context):raise ValueError('Invalid review fingerprint')
                from .colour_math import validate_hex
                if set(context['colors'])!={'wall','ceiling','floor','accent'}:raise ValueError('Invalid reviewed surface schedule')
                for h in context['colors'].values():validate_hex(h)
                seen.add(r['id']);session.review_history.append(deepcopy(r))
        events=payload.get('material_evidence_history',[])
        if not isinstance(events,list):raise ValueError('Invalid material evidence history')
        for event in events:
            if not isinstance(event,dict) or event.get('key') not in EVIDENCE_KEYS or event.get('event') not in {'recorded','requires_reassessment'}:raise ValueError('Invalid material evidence event')
            Answer(**event['answer']).validated()
        session.material_evidence_history=deepcopy(events)
        return session
