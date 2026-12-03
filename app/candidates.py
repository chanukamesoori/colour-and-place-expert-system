"""Finite data enumeration. CLIPS decides fit and selection, never this module."""
from dataclasses import dataclass, asdict
from .data import read
from .colour_math import features, validate_hex
SURFACES = ("wall", "ceiling", "floor", "accent")
@dataclass
class Candidate:
    id: str
    parent: str
    origin: str
    colors: dict
    edits: list
    name: str
    def to_dict(self): return asdict(self)

def enumerate_candidates(answers, palettes=None):
    palettes=read("palette_library.json")["palettes"] if palettes is None else palettes
    anchors={k.removeprefix('retained_'):a.value for k,a in answers.items() if k.startswith('retained_') and k!='retained_material' and a.status=='known'}
    out=[];seen=set()
    for p in palettes:
        colors=p['colors'];n=len(colors)
        # Every swatch is offered as dominant; independent ceiling alternatives.
        for i in range(n):
            for ceiling in (colors[(i+1)%n], '#F3EEE3'):
                schedule={'wall':colors[i],'ceiling':ceiling,'floor':colors[(i+1)%n], 'accent':colors[(i+2)%n]}
                edits=[]
                if ceiling not in colors: edits.append('Added ivory #F3EEE3 for ceiling')
                for surface,color in anchors.items():
                    if schedule[surface]!=color: edits.append(f'Retained {surface}: {schedule[surface]} → {color}')
                    schedule[surface]=color
                signature=(p['id'],tuple(schedule.values()))
                if signature in seen: continue
                seen.add(signature)
                out.append(Candidate(f"{p['id']}-V{i+1}-{len(out):04d}",p['id'],'adapted' if edits else 'catalogue',schedule,edits,f"Wada {p['source_palette']} · arrangement {i+1}"))
    for i,cols in enumerate([['#E8E3D6','#F3EEE3','#604A34','#637B4C'],['#D9D9D3','#F4F3EF','#85837C','#3E6395'],['#D8C7AD','#EEE2CC','#A45F43','#765344']]):
        schedule=dict(zip(SURFACES,cols));edits=[]
        for s,c in anchors.items():
            edits.append(f'Retained {s}: {schedule[s]} → {c}');schedule[s]=c
        out.append(Candidate(f'GEN-{i+1:03d}',f'GEN-{i+1:03d}','generated',schedule,edits,f'Generated neutral {i+1}'))
    return out

def candidate_facts(candidate):
    for surface,color in candidate.colors.items():
        yield {"surface":surface,"hex":validate_hex(color),**features(color)}
