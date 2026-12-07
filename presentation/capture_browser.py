"""Record the actual application through Chromium CDP, keeping its sandbox enabled.
Raw browser JPEG frame events + timestamps are retained. FFmpeg duplicates unchanged
frames to produce 30 fps; this is browser capture, never a reconstructed interface.
"""
import base64,json,time,threading,subprocess,urllib.request,argparse
from pathlib import Path
from websockets.sync.client import connect
ROOT=Path(__file__).resolve().parents[1]; P=ROOT/'presentation'
URL='http://127.0.0.1:8531'
page=next(p for p in json.load(urllib.request.urlopen('http://127.0.0.1:9231/json/list')) if p['type']=='page')
WS=page['webSocketDebuggerUrl'];ws=connect(WS,max_size=50_000_000);seq=0
log=[]
def cdp(method,params=None):
 global seq
 seq+=1;rid=seq;ws.send(json.dumps(dict(id=rid,method=method,params=params or {})))
 while True:
  m=json.loads(ws.recv(timeout=120))
  if m.get('id')==rid:
   if 'error' in m:raise RuntimeError(m['error'])
   return m.get('result',{})
def js(s):
 r=cdp('Runtime.evaluate',dict(expression=s,returnByValue=True,awaitPromise=True))
 if 'exceptionDetails' in r:raise RuntimeError(r['exceptionDetails'])
 return r.get('result',{}).get('value')
def idle():
 time.sleep(.5)
 end=time.monotonic()+180
 while time.monotonic()<end:
  if not js("[...document.querySelectorAll('[data-testid=stStatusWidget] button')].some(b=>b.innerText.includes('Stop'))"):
   time.sleep(.8)
   if not js("[...document.querySelectorAll('[data-testid=stStatusWidget] button')].some(b=>b.innerText.includes('Stop'))"):return
  time.sleep(.3)
 raise RuntimeError('Streamlit not idle')
def wait(text):
 end=time.monotonic()+180
 while time.monotonic()<end:
  if text in (js('document.body?.innerText') or ''):idle();return
  time.sleep(.3)
 raise RuntimeError('Missing '+text+' '+str(js('document.body.innerText'))[:4000])
def click(label,n=0):
 log.append({'action':'click','label':label,'time':time.time()})
 js("(()=>{let es=[...document.querySelectorAll('button,label,[role=tab]')].filter(e=>e.innerText.trim()==="+json.dumps(label)+"||[...e.querySelectorAll('p')].some(p=>p.innerText.trim()==="+json.dumps(label)+"));let e=es["+str(n)+"];if(!e)throw Error('Missing '+"+json.dumps(label)+");e.scrollIntoView({block:'center',behavior:'smooth'});e.click()})()")
 idle()
def expand(text):
 js("[...document.querySelectorAll('summary')].find(e=>e.innerText.includes("+json.dumps(text)+")).click()")
 time.sleep(.7)
def select(label,value,n=0):
 log.append({'action':'select','label':label,'value':value,'time':time.time()})
 js("document.querySelectorAll("+json.dumps('input[aria-label="'+label+'"]')+")["+str(n)+"].focus()")
 cdp('Input.dispatchKeyEvent',dict(type='keyDown',key='a',code='KeyA',modifiers=2,windowsVirtualKeyCode=65));cdp('Input.dispatchKeyEvent',dict(type='keyUp',key='a',code='KeyA',modifiers=2,windowsVirtualKeyCode=65));cdp('Input.insertText',dict(text=value));time.sleep(.5)
 js("(()=>{let e=[...document.querySelectorAll('[role=option]')].find(e=>e.innerText.trim()==="+json.dumps(value)+");if(!e)throw Error('Missing option '+"+json.dumps(value)+");e.click()})()")
 idle()
def answer(value):select('Your answer',value);click('Save and continue')
def top():js("document.querySelector('[data-testid=stMain]').scrollTo({top:0,behavior:'smooth'})");time.sleep(1)
def scroll(y):js("document.querySelector('[data-testid=stMain]').scrollTo({top:"+str(y)+",behavior:'smooth'})");time.sleep(1.5)
def shot(name):
 idle();(P/'screenshots'/f'{name}.png').write_bytes(base64.b64decode(cdp('Page.captureScreenshot',dict(format='png',captureBeyondViewport=False))['data']))
def hold(sec=3):time.sleep(sec)
class Record:
 def __init__(self,name):self.name=name;self.stop=False;self.frames=[];self.dir=P/'recordings'/'raw'/name;self.dir.mkdir(parents=True,exist_ok=True)
 def __enter__(self):
  self.thread=threading.Thread(target=self.run);self.thread.start();time.sleep(1);return self
 def run(self):
  with connect(WS,max_size=50_000_000) as rec:
   i=1;rec.send(json.dumps(dict(id=i,method='Page.startScreencast',params=dict(format='jpeg',quality=93,maxWidth=1920,maxHeight=1080,everyNthFrame=1))))
   start=time.monotonic();last=0
   while not self.stop:
    try:m=json.loads(rec.recv(timeout=.3))
    except TimeoutError:continue
    if m.get('method')=='Page.screencastFrame':
     p=m['params'];now=time.monotonic();path=self.dir/f'{len(self.frames):06d}.jpg';path.write_bytes(base64.b64decode(p['data']));self.frames.append((now-start,path.name,p['metadata']));i+=1;rec.send(json.dumps(dict(id=i,method='Page.screencastFrameAck',params={'sessionId':p['sessionId']})))
   self.duration=time.monotonic()-start;i+=1;rec.send(json.dumps(dict(id=i,method='Page.stopScreencast')))
 def __exit__(self,*args):
  self.stop=True;self.thread.join();assert self.frames
  (self.dir/'events.json').write_text(json.dumps(dict(duration=self.duration,frames=self.frames),indent=2))
  lines=[]
  for i,(t,f,_) in enumerate(self.frames):
   end=self.frames[i+1][0] if i+1<len(self.frames) else self.duration
   duration=max(.001,end-(0 if i==0 else t));lines.extend([f"file '{f}'",'option framerate 1000',f'duration {duration:.6f}'])
  lines.extend([f"file '{self.frames[-1][1]}'",'option framerate 1000']);(self.dir/'frames.ffconcat').write_text('\n'.join(lines)+'\n')
  with (self.dir/'encode.log').open('w') as out:subprocess.run(['ffmpeg','-y','-hide_banner','-loglevel','warning','-f','concat','-safe','0','-i',str(self.dir/'frames.ffconcat'),'-vf','scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=0xF4F0E8,fps=30','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-an',str(P/'recordings'/f'{self.name}.mp4')],stdout=out,stderr=out,check=True)
  (P/'evidence'/'browser_interactions.json').write_text(json.dumps(log,indent=2));print('CAPTURED',self.name,round(self.duration,2),'seconds',flush=True)
def edit(field,value):
 select('Revise or add an optional field',field);click('Edit selected field');answer(value)

def main():
 cdp('Page.enable');cdp('Runtime.enable');cdp('Emulation.setDeviceMetricsOverride',dict(width=1920,height=1080,deviceScaleFactor=1,mobile=False))
 cdp('Page.navigate',{'url':URL});wait('Start New Consultation')
 with Record('dashboard'):
  top();shot('01_dashboard');hold(4);scroll(500);hold(3);top()
 with Record('consultation'):
  click('Start New Consultation');wait('Which space are we designing?');top();shot('02_room_analysis');hold(2)
  click('Living Room');click('Save and continue');answer('Resting');answer('A higher ceiling');click('Limited daylight');click('Save and continue');answer('Tropical natural');top();shot('03_dynamic_questioning');hold(3)
  # Complete preferences using the ordinary answer/editor controls.
  answer('Serene & restful');hold(2)
 with Record('unknown_information'):
  top();expand('Why is the system asking?');hold(3);click('Skip this question');top();shot('04_missing_information');hold(3)
  edit('Which existing material should we work around?','Timber');top();hold(2)
 with Record('recommendations'):
  click('Explore recommendations');wait('Three ways to see your space.');top();hold(3);shot('05_recommendations')
  js("document.querySelector('.colour-chip summary').click()");hold(3);scroll(400);hold(3);top();hold(2)
 with Record('room_visualization'):
  click('Room Visualization');wait('See the palette in place.');top();hold(3);shot('07_room_visualization');scroll(350);hold(4)
 with Record('palette_comparison'):
  top();hold(3);shot('06_palette_comparison')
  # Actual comparison selector; options read from the real browser.
  js("document.querySelectorAll('input[aria-label=\"Compare alternative\"]')[0].click()");time.sleep(.5)
  options=js("[...document.querySelectorAll('[role=option]')].map(e=>e.innerText.trim())")
  if len(options)>1:
   js("[...document.querySelectorAll('[role=option]')][1].click()");idle();hold(4)
  else:cdp('Input.dispatchKeyEvent',dict(type='keyDown',key='Escape',windowsVirtualKeyCode=27))
  scroll(250);hold(3)
 with Record('expert_explanation'):
  click('Expert Explanation');wait('Follow the thinking.');top();hold(4);shot('08_expert_explanation');scroll(350);hold(4)
 with Record('inference_trace'):
  click('CLIPS agenda & trace');select('Inference phase','infer');scroll(400);hold(5);shot('09_clips_reasoning_trace');scroll(850);hold(5)
 with Record('knowledge_network'):
  click('Knowledge Base Visualizer');wait('Complete Rule Network');top();shot('10_knowledge_base_overview');hold(3)
  click('Complete Rule Network');scroll(500);hold(4)
  click('Knowledge Hierarchy');scroll(400);hold(4)
 with Record('rule_details'):
  click('Rule Explorer');select('Executable production','rule:application:MAIN::derive-brightness-support');scroll(450);hold(4);shot('12_individual_rule_details');scroll(900);hold(3)
  click('Dependency Graph');scroll(400);hold(4);shot('11_rule_dependency_graph')
 with Record('live_trace'):
  click('Live Inference Trace');click('Capture current consultation trace');wait('Event 1');select('Trace phase','infer');scroll(600);hold(4);click('Next event');hold(3)
 with Record('conflict_resolution'):
  click('Room Analysis');wait('Let’s get to know your room.');edit('How would you like the space to feel?','Both higher and lower');edit('How important is that spatial goal?','Essential');top();hold(4)
  # This is a fictional contradictory client brief, not fabricated product evidence.
  click('Explore recommendations');wait('No concept selected yet');top();hold(5);shot('13_conflict_resolution')
 print('BROWSER CAPTURE COMPLETE',flush=True)
if __name__=='__main__':
 try:main()
 except Exception:
  (P/'evidence'/'browser_failure.txt').write_text(str(js('document.body.innerText')))
  shot('capture_failure');raise
 finally:ws.close()
