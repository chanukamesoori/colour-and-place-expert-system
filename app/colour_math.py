"""Deterministic sRGB D65, 2-degree observer arithmetic; never physical LRV."""
import math
import re

def validate_hex(value):
    if not isinstance(value, str) or not re.fullmatch(r"#[0-9a-fA-F]{6}", value):
        raise ValueError("Use a six-digit HEX colour, for example #604A34.")
    return value.upper()

def lab(value):
    value = validate_hex(value)
    rgb = [int(value[i:i+2],16)/255 for i in (1,3,5)]
    r,g,b = [v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4 for v in rgb]
    xyz = [(r*.4124564+g*.3575761+b*.1804375)/.95047,
           r*.2126729+g*.7151522+b*.0721750,
           (r*.0193339+g*.1191920+b*.9503041)/1.08883]
    x,y,z = [v**(1/3) if v > (6/29)**3 else v/(3*(6/29)**2)+4/29 for v in xyz]
    return (116*y-16, 500*(x-y), 200*(y-z))

def features(value):
    l,a,b=lab(value)
    c=math.hypot(a,b)
    return {"l": l, "c": c, "h": math.degrees(math.atan2(b,a))%360}

def delta_e_2000(first, second):
    """CIEDE2000 with unit parametric factors; inputs must share a Lab reference."""
    l1,a1,b1=first; l2,a2,b2=second
    c1=math.hypot(a1,b1);c2=math.hypot(a2,b2);cm=(c1+c2)/2
    g=.5*(1-math.sqrt(cm**7/(cm**7+25**7)))
    ap1=(1+g)*a1;ap2=(1+g)*a2
    cp1=math.hypot(ap1,b1);cp2=math.hypot(ap2,b2)
    hp1=math.degrees(math.atan2(b1,ap1))%360;hp2=math.degrees(math.atan2(b2,ap2))%360
    dl=l2-l1;dc=cp2-cp1
    dh=hp2-hp1
    if cp1*cp2 == 0: dh=0
    elif dh>180: dh-=360
    elif dh < -180: dh+=360
    dH=2*math.sqrt(cp1*cp2)*math.sin(math.radians(dh/2))
    lm=(l1+l2)/2; cpm=(cp1+cp2)/2
    if cp1*cp2==0: hm=hp1+hp2
    elif abs(hp1-hp2)<=180: hm=(hp1+hp2)/2
    elif hp1+hp2<360: hm=(hp1+hp2+360)/2
    else: hm=(hp1+hp2-360)/2
    t=1-.17*math.cos(math.radians(hm-30))+.24*math.cos(math.radians(2*hm))+.32*math.cos(math.radians(3*hm+6))-.20*math.cos(math.radians(4*hm-63))
    sl=1+.015*(lm-50)**2/math.sqrt(20+(lm-50)**2);sc=1+.045*cpm;sh=1+.015*cpm*t
    rt=-2*math.sqrt(cpm**7/(cpm**7+25**7))*math.sin(math.radians(60*math.exp(-((hm-275)/25)**2)))
    return math.sqrt((dl/sl)**2+(dc/sc)**2+(dH/sh)**2+rt*(dc/sc)*(dH/sh))

def illuminance_ratio(indoor, outdoor):
    if not math.isfinite(indoor) or not math.isfinite(outdoor) or indoor < 0 or outdoor <= 0:
        raise ValueError("Illuminance requires finite indoor >=0 and outdoor >0.")
    return 100*indoor/outdoor
