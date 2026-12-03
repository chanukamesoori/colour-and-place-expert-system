"""Run the same offline CLIPS consultation without Streamlit."""
import argparse,json
from pathlib import Path
from app.consultation import Consultation
from app.facts import CATALOG, EVIDENCE_KEYS
from app.report import report_json

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--answers',type=Path,help='Saved answer JSON (same schema as the UI export)')
    parser.add_argument('--report',type=Path,help='Write complete JSON inference and source evidence')
    parser.add_argument('--trace',type=Path,help='Write native CLIPS firing trace')
    parser.add_argument('--interactive',action='store_true')
    args=parser.parse_args()
    session=Consultation.restore(json.loads(args.answers.read_text())) if args.answers else Consultation()
    if args.interactive:
        while True:
            questions=session.evaluate(candidates=[],reviews=());key=questions['next_question']
            if not key:break
            q=CATALOG[key];request=next(x for x in questions['questions'] if x['key']==key)
            print('\n'+q['label']);print(q['help']);print('Options:',', '.join(q['options']) or q['type'])
            value=input('Answer, ? why, /skip, /back, /done: ').strip()
            if value=='/done':break
            if value=='?':print(request['reason'],'CLIPS:',request['rule']);continue
            if value=='/back':session.back();continue
            if value=='/skip':session.skip(key);continue
            try:
                provenance='user';reference=''
                if key in EVIDENCE_KEYS:
                    provenance=input('Provenance (user/measured/manufacturer): ').strip()
                    reference=input('Evidence reference (required for verified data): ').strip()
                session.answer(key,value,provenance=provenance,reference=reference)
            except ValueError as exc:print(exc)
    result=session.evaluate()
    print(f"Compiled {result['compiled_rules']} productions; {result['firings']} actual CLIPS firings; {len(result['candidates'])} candidates.")
    print('Next question:',result['next_question'] or 'none')
    if not result['selected_ids']:print('No selected concept. Complete the brief or revise client-changeable conflicts; safety cannot be waived.')
    for cid in result['selected_ids']:
        c=next(x for x in result['candidates'] if x['id']==cid)
        print(f"{c['rank']}. {c['name']} [{cid}] {c['status']} / {c['assurance']['level']} / coverage {c['coverage']}% (not confidence)")
        print(c['colors'])
    for a in result['advice']:
        if a['kind'] in {'conflict','limitation'}:print(a['text'])
    if args.report:args.report.write_text(report_json(result),encoding='utf-8')
    if args.trace:args.trace.write_text(result['native_trace'],encoding='utf-8')
    print('Conceptual digital colours only; no professional validation or compliance certification.')
if __name__=='__main__':main()
