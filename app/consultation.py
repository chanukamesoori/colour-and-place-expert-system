"""Revision-safe state. Each result is recomputed from current answers only."""
from dataclasses import dataclass, field
from uuid import uuid4
from .facts import Answer
from .engine import run
from .candidates import enumerate_candidates

@dataclass
class Consultation:
    answers: dict = field(default_factory=dict)
    history: list = field(default_factory=list)
    identifier: str = field(default_factory=lambda:str(uuid4()))
    reviews: list = field(default_factory=list)

    def answer(self,key,value='unknown',status='known',provenance='user',reference='',evidence_state=''):
        a=Answer(key,value,status,provenance,reference,evidence_state).validated()
        self.history.append(dict(self.answers))
        if self.answers.get(key)!=a: self.reviews.clear()
        self.answers[key]=a

    def skip(self,key): self.answer(key,status='skipped')

    def back(self):
        if self.history:
            self.answers=self.history.pop()
            self.reviews.clear()

    def reset(self):
        self.answers.clear();self.history.clear();self.reviews.clear()
        self.identifier=str(uuid4())

    def record_review(self,candidate,scene,status,reference):
        if candidate not in {c.id for c in enumerate_candidates(self.answers)}:
            raise ValueError('Select a candidate belonging to the current brief.')
        if scene not in {'day','evening'} or status not in {'satisfied','unsatisfied'}:
            raise ValueError('Choose the lighting scene and an explicit sample outcome.')
        if not isinstance(reference,str) or not reference.strip() or len(reference)>2000:
            raise ValueError('Provide an actual sample/evidence reference (1–2000 characters).')
        record=dict(candidate=candidate,scene=scene,status=status,reference=reference.strip())
        self.reviews=[r for r in self.reviews if (r['candidate'],r['scene'])!=(candidate,scene)]+[record]

    def evaluate(self,**kwargs):
        return run(self.answers,consultation_id=self.identifier,reviews=kwargs.pop('reviews',self.reviews),**kwargs)

    def export(self):
        """Legacy answer-only export remains available for compatibility."""
        return {k:a.to_dict() for k,a in self.answers.items()}

    def snapshot(self):
        return {'schema_version':'1.1','consultation_id':self.identifier,'answers':self.export(),'reviews':[dict(r) for r in self.reviews]}

    @classmethod
    def restore(cls,payload):
        if not isinstance(payload,dict): raise ValueError('Consultation must be a JSON object')
        version=payload.get('schema_version')
        if version is not None and version!='1.1': raise ValueError('Unsupported consultation snapshot version')
        raw=payload.get('answers') if version else payload
        if not isinstance(raw,dict): raise ValueError('Answers must be a JSON object')
        answers={k:Answer(**v).validated() for k,v in raw.items()}
        if any(k!=a.key for k,a in answers.items()): raise ValueError('Answer key mismatch')
        session=cls(answers=answers)
        if version:
            identifier=payload.get('consultation_id')
            if not isinstance(identifier,str) or not identifier or len(identifier)>200:raise ValueError('Invalid consultation identifier')
            session.identifier=identifier
            reviews=payload.get('reviews',[])
            if not isinstance(reviews,list):raise ValueError('Reviews must be a list')
            seen=set()
            for review in reviews:
                if not isinstance(review,dict):raise ValueError('Invalid review record')
                identity=(review.get('candidate'),review.get('scene'))
                if identity in seen:raise ValueError('Duplicate candidate/scene review')
                seen.add(identity)
                session.record_review(**review)
        return session
