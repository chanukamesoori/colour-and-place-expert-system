import pytest
from app.colour_math import lab,delta_e_2000,illuminance_ratio,validate_hex

@pytest.mark.parametrize('a,b,expected',[
 ((50,2.6772,-79.7751),(50,0,-82.7485),2.0425),
 ((50,3.1571,-77.2803),(50,0,-82.7485),2.8615),
 ((50,2.8361,-74.0200),(50,0,-82.7485),3.4412),
 ((50,-1.3802,-84.2814),(50,0,-82.7485),1.0000),
 ((50,0,0),(50,-1,2),2.3669),
])
def test_ciede2000_reference_pairs(a,b,expected):
 assert delta_e_2000(a,b)==pytest.approx(expected,abs=.0001)
 assert delta_e_2000(b,a)==pytest.approx(expected,abs=.0001)

def test_d65_endpoints():
 assert lab('#FFFFFF')==pytest.approx((100,0,0),abs=.001)
 assert lab('#000000')==pytest.approx((0,0,0),abs=.001)
 assert delta_e_2000(lab('#604A34'),lab('#604A34'))==0

def test_ratio_validation():
 assert illuminance_ratio(300,10000)==3
 with pytest.raises(ValueError):illuminance_ratio(10,0)
 with pytest.raises(ValueError):illuminance_ratio(float('inf'),100)
