"""Reproducible fictional design briefs, explicitly without fabricated measured evidence."""
import json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from app.engine import run
from app.consultation import Consultation
CASES={
 'courtyard':{'room_type':'living_room','theme':'tropical_courtyard','daylight_level':'moderate','mood':'earthy','mood_priority':'valuable','courtyard_visible':'yes','retained_material':'timber','retained_floor':'#604A34'},
 'dim-office':{'room_type':'office','activity':'computer_work','theme':'luxury','daylight_level':'low','glare':'reflected','spatial_goal':'higher','spatial_priority':'valuable'},
 'wet-floor-failure':{'room_type':'bathroom','theme':'tropical_natural','moisture_exposure':'wet','slip_suitability':'unsuitable'},
}
def main():
    summaries=[]
    for name,values in CASES.items():
        session=Consultation()
        for key,value in values.items():session.answer(key,value)
        (ROOT/'artifacts'/f'demo-{name}-consultation.json').write_text(json.dumps(session.snapshot(),indent=2)+'\n')
        r=run(values)
        row={'demo':name,'inputs':values,'selected_ids':r['selected_ids'],'next_question':r['next_question'],'compiled_rules':r['compiled_rules'],'firings':r['firings'],'advice_keys':[a['key'] for a in r['advice']],'statuses':{s:sum(c['status']==s for c in r['candidates']) for s in ['eligible','provisional','rejected']}}
        summaries.append(row);print(json.dumps(row,indent=2))
    (ROOT/'artifacts/demo-results.json').write_text(json.dumps(summaries,indent=2)+'\n')
if __name__=='__main__':main()
