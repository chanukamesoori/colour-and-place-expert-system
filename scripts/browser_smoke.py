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
 expr="(() => {const el=[...document.querySelectorAll('button,label,[role=tab]')].find(e=>e.innerText.trim()==="+json.dumps(text)+");if(!el)throw Error('missing '+"+json.dumps(text)+");el.click();return true})()"
 return js(expr)
def screenshot(name):
 deadline=time.monotonic()+60
 while time.monotonic()<deadline:
  running=js("[...document.querySelectorAll('button')].some(b=>b.innerText.trim()==='Stop')")
  if not running:
   time.sleep(.5)
   if not js("[...document.querySelectorAll('button')].some(b=>b.innerText.trim()==='Stop')"):break
  time.sleep(.2)
 else:raise AssertionError('Streamlit did not become idle')
 data=cdp('Page.captureScreenshot',{'format':'png','captureBeyondViewport':False})['data'];(ROOT/'artifacts'/name).write_bytes(base64.b64decode(data))
cdp('Page.enable');cdp('Runtime.enable');cdp('Emulation.setDeviceMetricsOverride',{'width':1440,'height':1000,'deviceScaleFactor':1,'mobile':False})
cdp('Page.navigate',{'url':'http://127.0.0.1:8517'});wait('Start Consultation');screenshot('dashboard.png')
click('Start Consultation');wait('Which room are we designing?');screenshot('room-analysis.png')
def select_answer(text):
 js("document.querySelector('input[aria-label=\"Your answer\"]').focus()")
 cdp('Input.dispatchKeyEvent',{'type':'keyDown','key':'a','code':'KeyA','modifiers':2,'windowsVirtualKeyCode':65})
 cdp('Input.dispatchKeyEvent',{'type':'keyUp','key':'a','code':'KeyA','modifiers':2,'windowsVirtualKeyCode':65})
 cdp('Input.insertText',{'text':text})
 deadline=time.monotonic()+5
 while time.monotonic()<deadline:
  options=js("[...document.querySelectorAll('[role=option]')].map(e=>e.innerText)")
  if options:break
  time.sleep(.1)
 print('OPTIONS',options)
 js("(() => {const e=[...document.querySelectorAll('[role=option]')].find(e=>e.innerText.trim()==="+json.dumps(text)+");if(!e)throw Error('Option missing');e.click();})()")
 click('Save and continue')
 time.sleep(.3)
select_answer('Bathroom');wait('Wet-use assembly suitability');click('Skip this question');wait('Wet-use slip performance');click('Back');wait('Wet-use assembly suitability')
screenshot('dynamic-safety-question.png')
click('Reset consultation');wait('Which room are we designing?')
select_answer('Living Room');wait('What is the main activity?')
select_answer('Resting');wait('How should the room feel spatially?')
select_answer('Higher');wait('How does daylight feel in this room?')
select_answer('Low');wait('Which design direction do you prefer?')
select_answer('Tropical Natural');wait('Which atmosphere would you like?')
click('Explore recommendations');wait('No confirmed feasible specification',timeout=60);wait('Generated' if False else 'Wada',timeout=60);screenshot('recommendations.png');assert js("document.querySelectorAll('svg[aria-labelledby=\"room-title room-desc\"]').length")==3
click('Room Visualization');wait('Compare alternative');screenshot('comparison.png');assert js("document.querySelectorAll('svg[aria-labelledby=\"room-title room-desc\"]').length")==2
click('Expert Explanation');wait('Inside the expert system');screenshot('explanation.png')
click('Physical sample records');wait('Actual sample, reviewer/date');screenshot('sample-review.png')
click('Knowledge Explorer');wait('Knowledge explorer');screenshot('knowledge-explorer.png')
# Check responsive layout without making a simulated-device claim about physical colours.
cdp('Emulation.setDeviceMetricsOverride',{'width':390,'height':844,'deviceScaleFactor':1,'mobile':False})
time.sleep(.3);screenshot('mobile-knowledge.png')
assert not errors,errors
(ROOT/'artifacts/browser-smoke.json').write_text(json.dumps({'url':'http://127.0.0.1:8517','browser':'installed Chromium headless via CDP, sandbox retained','checks':['dashboard','start consultation','bathroom safety inquiry','skip','back','reset','living-room answers','CLIPS recommendations','comparison SVG','explanation','physical sample record form','knowledge explorer','390px layout capture'],'javascript_errors':errors},indent=2)+'\n')
print('BROWSER SMOKE PASS')
connection.__exit__(None,None,None)
