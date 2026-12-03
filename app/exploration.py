"""Explicitly evaluate a visual exploration through the existing CLIPS engine."""
from hashlib import sha256
import json
from .candidates import Candidate, SURFACES, enumerate_candidates
from .colour_math import validate_hex
from .engine import run

def evaluate_exploration(session,parent_id,colors):
    pool=enumerate_candidates(session.answers)
    parent=next((c for c in pool if c.id==parent_id),None)
    if parent is None:raise ValueError('Choose an existing candidate from the current brief.')
    if set(colors)!=set(SURFACES):raise ValueError('Provide exactly wall, ceiling, floor and accent colours.')
    colors={k:validate_hex(colors[k]) for k in SURFACES}
    for surface,color in colors.items():
        retained=session.answers.get('retained_'+surface)
        if retained and retained.status=='known' and retained.value!=color:
            raise ValueError(f'The retained {surface} is locked. Revise the brief explicitly before changing it.')
    cid='EXP-'+sha256(json.dumps([parent_id,colors],sort_keys=True).encode()).hexdigest()[:12]
    edits=[*parent.edits,*[f'Visual exploration: {s} {parent.colors[s]} → {c}' for s,c in colors.items() if c!=parent.colors[s]]]
    candidate=Candidate(cid,parent.parent,'adapted',colors,edits,'Your explored palette')
    result=run(session.answers,candidates=[candidate],reviews=(),consultation_id=session.identifier)
    result['exploration_parent_candidate']=parent_id
    result['comparison_scope']='This exploration only; original consultation recommendations are unchanged.'
    return result
