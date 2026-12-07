"""Additional genuine UI/graph captures, using the existing saved-session UI."""
from capture_browser import *
def restore(path):
 expand('Open or reset a consultation')
 doc=cdp('DOM.getDocument');node=cdp('DOM.querySelector',dict(nodeId=doc['root']['nodeId'],selector='input[type=file]'))['nodeId']
 cdp('DOM.setFileInputFiles',dict(nodeId=node,files=[str(path.resolve())]));idle();click('Restore consultation');wait('Let’s get to know your room.');top()
def graph_value(id,value):js(f"document.getElementById({json.dumps(id)}).value={json.dumps(value)};document.getElementById({json.dumps(id)}).dispatchEvent(new Event('change'))");hold(1)

cdp('Page.enable');cdp('Runtime.enable');cdp('Emulation.setDeviceMetricsOverride',dict(width=1920,height=1080,deviceScaleFactor=1,mobile=False));cdp('Page.navigate',{'url':URL});wait('Start New Consultation')
restore(P/'evidence/demo_consultation.json')
click('Room Visualization');wait('See the palette in place.');top()
with Record('palette_comparison_final'):
 hold(3);shot('06_palette_comparison')
 select('Compare alternative','Wada · 008',0);top();hold(5);shot('19_alternative_switched');scroll(250);hold(3)
(P/'evidence/comparison_interactions.json').write_text(json.dumps(log,indent=2));ws.close();print('COMPARISON COMPLETE',flush=True)
