"""Additional genuine UI/graph captures, using the existing saved-session UI."""
from capture_browser import *
def restore(path):
 expand('Open or reset a consultation')
 doc=cdp('DOM.getDocument');node=cdp('DOM.querySelector',dict(nodeId=doc['root']['nodeId'],selector='input[type=file]'))['nodeId']
 cdp('DOM.setFileInputFiles',dict(nodeId=node,files=[str(path.resolve())]));idle();click('Restore consultation');wait('Let’s get to know your room.');top()
def graph_value(id,value):js(f"document.getElementById({json.dumps(id)}).value={json.dumps(value)};document.getElementById({json.dumps(id)}).dispatchEvent(new Event('change'))");hold(1)
cdp('Page.enable');cdp('Runtime.enable');cdp('Emulation.setDeviceMetricsOverride',dict(width=1920,height=1080,deviceScaleFactor=1,mobile=False));cdp('Page.navigate',{'url':URL});wait('Start New Consultation')
restore(P/'evidence/conflict_consultation.json')
if not (P/'recordings/conflict_resolution.mp4').exists():
 with Record('conflict_resolution'):
  top();hold(3);click('Explore recommendations');wait('No concept selected yet');top();shot('13_conflict_resolution');hold(6)
click('Room Analysis');edit('How would you like the space to feel?','A higher ceiling');edit('What design direction feels like you?','Rich & luxurious');edit('What atmosphere would you like to create?','Dramatic & intimate')
with Record('dark_lighting_tradeoff'):
 top();hold(3);click('Explore recommendations');wait('Three ways to see your space.');top();hold(6);shot('15_dark_lighting_tradeoff');scroll(700);hold(4)
# Exact offline network artifacts: no app UI reconstructed.
cdp('Page.navigate',{'url':(ROOT/'docs/knowledge_visualization/COMPLETE_RULE_NETWORK.html').as_uri()});hold(3)
with Record('knowledge_zoom'):
 graph_value('mode','all');hold(3)
 js("document.getElementById('search').value='derive-brightness-support';document.getElementById('search').dispatchEvent(new Event('input'))");hold(3)
 graph_value('mode','focus');graph_value('depth','2');hold(3)
 js("document.getElementById('zoom-in').click()");hold(2)
 shot('16_knowledge_rule_neighborhood')
cdp('Page.navigate',{'url':(ROOT/'docs/knowledge_visualization/SOURCE_PROVENANCE_GRAPH.html').as_uri()});hold(3)
with Record('source_provenance'):
 hold(3);shot('17_source_provenance')
 js("document.getElementById('search').value='light-base';document.getElementById('search').dispatchEvent(new Event('input'))");hold(3)
 graph_value('depth','2');hold(3);shot('18_source_provenance_detail')
(P/'evidence/supplement_interactions.json').write_text(json.dumps(log,indent=2));print('SUPPLEMENT COMPLETE',flush=True);ws.close()
