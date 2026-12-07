"""Actual offline graph UI, focused on explicit source-linked rules."""
from capture_browser import *
def load(name):
 cdp('Page.navigate',{'url':(ROOT/'docs/knowledge_visualization'/name).as_uri()})
 for _ in range(50):
  if js('!!window.graphState'):break
  hold(.2)
 hold(1)
def value(id,val):js(f"document.getElementById({json.dumps(id)}).value={json.dumps(val)};document.getElementById({json.dumps(id)}).dispatchEvent(new Event('change'))");hold(1)
def search(term):js(f"document.getElementById('search').value={json.dumps(term)};document.getElementById('search').dispatchEvent(new Event('input'))");hold(1)
def snap(name):
 (P/'screenshots'/f'{name}.png').write_bytes(base64.b64decode(cdp('Page.captureScreenshot',dict(format='png'))['data']))
def graph_info():return js("({state:graphState,transform:document.getElementById('scene').getAttribute('transform'),bbox:document.getElementById('scene').getBoundingClientRect().toJSON(),svg:document.getElementById('graph').getBoundingClientRect().toJSON()})")
cdp('Page.enable');cdp('Runtime.enable');cdp('Emulation.setDeviceMetricsOverride',dict(width=1920,height=1080,deviceScaleFactor=1,mobile=False))
load('COMPLETE_RULE_NETWORK.html')
with Record('knowledge_focus_final'):
 value('mode','all');hold(2)
 search('derive-brightness-support');value('mode','focus');value('depth','1');js("document.getElementById('fit').click()");hold(2)
 print(json.dumps(graph_info()),flush=True);snap('16_knowledge_rule_neighborhood')
 # Real canvas drag, followed by fit. No graph data or application logic is changed.
 cdp('Input.dispatchMouseEvent',dict(type='mousePressed',x=1100,y=800,button='left',clickCount=1))
 for step in range(1,13):cdp('Input.dispatchMouseEvent',dict(type='mouseMoved',x=1100-step*3,y=800-step*2,button='left',buttons=1));hold(.05)
 cdp('Input.dispatchMouseEvent',dict(type='mouseReleased',x=1064,y=776,button='left',clickCount=1));hold(2)
load('SOURCE_PROVENANCE_GRAPH.html');search('derive-brightness-support');value('depth','2');js("document.getElementById('fit').click()");hold(1)
with Record('source_provenance_final'):
 hold(4);snap('18_source_provenance_detail');print(json.dumps(graph_info()),flush=True)
 value('direction','up');hold(3);snap('17_source_provenance')
ws.close();print('GRAPHS COMPLETE',flush=True)
