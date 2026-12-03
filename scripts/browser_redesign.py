"""Local Chromium CDP smoke test. No browser security flags disabled."""
import json,time,base64,urllib.request
from pathlib import Path
from websockets.sync.client import connect
ROOT=Path.cwd()
page=json.load(urllib.request.urlopen('http://127.0.0.1:9222/json/list'))[0]
connection=connect(page['webSocketDebuggerUrl']);ws=connection.__enter__();serial=0;errors=[]
def cdp(method,params=None):
 global serial
 serial+=1;rid=serial;ws.send(json.dumps({'id':rid,'method':method,'params':params or {}}))
 while True:
  msg=json.loads(ws.recv(timeout=30))
  if msg.get('method')=='Runtime.exceptionThrown':errors.append(msg['params'])
  if msg.get('id')==rid:
   if 'error' in msg:raise RuntimeError(msg['error'])
   return msg.get('result',{})
def js(expression):
 result=cdp('Runtime.evaluate',{'expression':expression,'returnByValue':True,'awaitPromise':True})
 if 'exceptionDetails' in result:raise RuntimeError(result['exceptionDetails'])
 return result.get('result',{}).get('value')
def wait(text,timeout=40):
 deadline=time.monotonic()+timeout
 while time.monotonic()<deadline:
  if text in (js('document.body?.innerText') or ''):return
  time.sleep(.25)
 raise AssertionError(f'Missing text: {text}\n'+str(js('document.body?.innerText'))[:3000])
def click(text):
 expr="(() => {const el=[...document.querySelectorAll('button,label,[role=tab]')].find(e=>e.innerText.trim()==="+json.dumps(text)+" || [...e.querySelectorAll('p')].some(p=>p.innerText.trim()==="+json.dumps(text)+"));if(!el)throw Error('missing '+"+json.dumps(text)+");el.click();return true})()"
 js(expr)
 time.sleep(.7)
 deadline=time.monotonic()+60
 while time.monotonic()<deadline and js("[...document.querySelectorAll('[data-testid=stStatusWidget] button')].some(b=>b.innerText.includes('Stop'))"):
  time.sleep(.2)
 time.sleep(.2)
def screenshot(name):
 deadline=time.monotonic()+60
 while time.monotonic()<deadline:
  running=js("[...document.querySelectorAll('button')].some(b=>b.innerText.trim()==='Stop')")
  if not running:
   time.sleep(.5)
   if not js("[...document.querySelectorAll('button')].some(b=>b.innerText.trim()==='Stop')"):break
  time.sleep(.2)
 else:raise AssertionError('Streamlit did not become idle')
 data=cdp('Page.captureScreenshot',{'format':'png','captureBeyondViewport':False})['data'];(ROOT/'artifacts/screenshots'/name).write_bytes(base64.b64decode(data))

def select(label,text):
 js('document.querySelector('+json.dumps('input[aria-label="'+label+'"]')+').focus()')
 cdp('Input.dispatchKeyEvent',{'type':'keyDown','key':'a','code':'KeyA','modifiers':2,'windowsVirtualKeyCode':65})
 cdp('Input.dispatchKeyEvent',{'type':'keyUp','key':'a','code':'KeyA','modifiers':2,'windowsVirtualKeyCode':65})
 cdp('Input.insertText',{'text':text})
 deadline=time.monotonic()+5
 while time.monotonic()<deadline:
  found=js("[...document.querySelectorAll('[role=option]')].some(e=>e.innerText.trim()==="+json.dumps(text)+")")
  if found:break
  time.sleep(.1)
 js("(() => {const e=[...document.querySelectorAll('[role=option]')].find(e=>e.innerText.trim()==="+json.dumps(text)+");if(!e)throw Error('Option missing '+"+json.dumps(text)+");e.click();})()")
 time.sleep(.2)

def answer(value):select('Your answer',value);click('Save and continue');time.sleep(.3)
def scroll_top():js("document.querySelector('[data-testid=stMain]').scrollTop=0")
def inspect_layout():return js("({width:innerWidth,document:document.documentElement.scrollWidth,main:document.querySelector('[data-testid=stMain]').scrollWidth})")

cdp('Page.enable');cdp('Runtime.enable');cdp('Emulation.setDeviceMetricsOverride',{'width':1440,'height':1000,'deviceScaleFactor':1,'mobile':False})
cdp('Page.navigate',{'url':'http://127.0.0.1:8517'});wait('Start New Consultation');screenshot('dashboard.png')
click('Start New Consultation');wait('Which space are we designing?');screenshot('room-analysis.png')
click('Bathroom');click('Save and continue');wait('Is the floor assembly suitable')
select('Evidence status','Professional assessment pending');click('Save and continue');wait('Has the flooring been checked')
click('Skip this question');wait('What happens here most often?');click('Back');wait('Has the flooring been checked');screenshot('dynamic-safety-question.png')
# Expand the local session controls before resetting.
js("[...document.querySelectorAll('summary')].find(e=>e.innerText.includes('Open or reset')).click()")
click('Reset consultation');wait('Which space are we designing?')
click('Living Room');click('Save and continue');wait('What happens here most often?')
answer('Resting');wait('How would you like the space to feel?')
answer('A higher ceiling');wait('How much natural light')
click('Limited daylight');click('Save and continue');wait('What design direction feels like you?')
answer('Tropical natural');wait('What atmosphere would you like')
click('Explore recommendations');wait('Three ways to see your space.',60);wait('Wada',60);scroll_top();screenshot('colour-recommendations.png')
assert js("document.querySelectorAll('.palette-preview svg[role=img]').length")==3
# Clicking a swatch reveals its digital value; the palette remains a CLIPS result.
js("document.querySelector('.colour-chip summary').click()")
assert js("document.querySelector('.colour-chip').open")
click('View this room');wait('See the palette in place.');scroll_top();screenshot('room-visualization.png')
for room in ['Bedroom','Kitchen','Office','Bathroom','Living Room']:
 select('Viewed room template',room)
 time.sleep(.4)
screenshot('room-visualization.png')
click('Expert Explanation');wait('Follow the thinking.');scroll_top();screenshot('expert-explanations.png')
click('CLIPS agenda & trace');wait('The actual match–select–fire cycle');screenshot('clips-agenda.png')
click('Knowledge Explorer');wait('The knowledge behind the colour.');scroll_top();screenshot('knowledge-explorer.png')
select('Explore','Palettes');wait('Catalogue page');screenshot('palette-library.png')
cdp('Emulation.setDeviceMetricsOverride',{'width':390,'height':844,'deviceScaleFactor':1,'mobile':False})
time.sleep(.5);scroll_top();screenshot('mobile-knowledge.png');mobile=inspect_layout()
assert mobile['document']<=mobile['width'],mobile
assert not errors,errors
(ROOT/'artifacts/browser-redesign.json').write_text(json.dumps({'url':'http://127.0.0.1:8517','browser':'Installed Chromium CDP; browser sandbox retained','checks':['dashboard','visual question cards','explicit pending evidence','skip/back/reset','five actual consultation inputs','three CLIPS recommendations','interactive swatch','view this room navigation','five room templates','explanation overview','native agenda','searchable library','390px layout'],'javascript_errors':errors,'mobile_layout':mobile,'screenshots':sorted(p.name for p in (ROOT/'artifacts/screenshots').glob('*.png'))},indent=2)+'\n')
print('REDESIGN BROWSER PASS',mobile)
connection.__exit__(None,None,None)
