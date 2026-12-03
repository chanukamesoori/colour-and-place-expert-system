"""Evidence identity and version validation; never a suitability decision."""
import hashlib,json
from .facts import Answer
# Preferences are deliberately absent. Unknown and missing context are equivalent.
CONTEXT_KEYS=('room_type','retained_material','floor_material','gloss','wall_sheen','substrate_condition',
 'daylight_level','direct_sun','shading','window_orientation','window_arrangement','glazing','exterior_reflection',
 'cct_k','cri_ra','occupancy_period','visual_difficulty','moisture_exposure','cleaning_frequency')
def identity(colors,answers,scene):
    context={k:answers[k].to_dict() if k in answers and answers[k].status=='known' else None for k in CONTEXT_KEYS}
    return dict(colors=dict(sorted(colors.items())),surface='room',scene=scene,context=context)
def fingerprint(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def bundle_hashes():
    from .data import ROOT
    files=sorted((ROOT/'clips').glob('*.clp'))+sorted((ROOT/'knowledge').glob('*.json'))
    return {str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
