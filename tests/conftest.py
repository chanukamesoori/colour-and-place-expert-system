import pytest
from app.candidates import Candidate
from app.engine import run
from app.facts import Answer

@pytest.fixture
def candidates():
    return [Candidate('A','A','generated',dict(wall='#DDDDDD',ceiling='#FFFFFF',floor='#604A34',accent='#637B4C'),[],'Light concept'),Candidate('B','B','generated',dict(wall='#252525',ceiling='#FFFFFF',floor='#85837C',accent='#CD3C0B'),[],'Dark concept'),Candidate('C','C','generated',dict(wall='#CCC298',ceiling='#444444',floor='#9C4919',accent='#137543'),[],'Earth concept')]

@pytest.fixture
def reason(candidates):
    def execute(values=None,**kwargs):
        return run({'room_type':'living_room','theme':'contemporary',**(values or {})},candidates=kwargs.pop('candidates',candidates),**kwargs)
    return execute

def verified(key,value='verified_suitable'):
    return Answer(key,value,provenance='manufacturer',reference='Synthetic test evidence, not a real product verification')
