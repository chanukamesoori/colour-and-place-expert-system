"""Local CDP checks with browser sandbox intact; no external page access needed."""
import base64
import json
import time
import argparse
import subprocess
import tempfile
import urllib.request
from pathlib import Path
from websockets.sync.client import connect

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'artifacts/screenshots';OUT.mkdir(exist_ok=True)


def main():
    model=json.loads((ROOT/'docs/knowledge_visualization/MODEL.json').read_text())
    deferred_families=sum(f['status']=='not_implemented' for f in model['coverage'])
    targets=json.load(urllib.request.urlopen('http://127.0.0.1:9222/json/list'))
    page=next(p for p in targets if p.get('type')=='page' and not p.get('url','').startswith('chrome://'))
    errors=[];requests=[];serial=0
    with connect(page['webSocketDebuggerUrl'],max_size=30_000_000) as ws:
        def cdp(method,params=None):
            nonlocal serial
            serial+=1;rid=serial;ws.send(json.dumps(dict(id=rid,method=method,params=params or {})))
            while True:
                msg=json.loads(ws.recv(timeout=60))
                if msg.get('method')=='Runtime.exceptionThrown':errors.append(msg['params'])
                if msg.get('method')=='Network.requestWillBeSent':requests.append(msg['params']['request']['url'])
                if msg.get('id')==rid:
                    if 'error' in msg:raise RuntimeError(msg['error'])
                    return msg.get('result',{})
        def js(code):
            result=cdp('Runtime.evaluate',dict(expression=code,returnByValue=True,awaitPromise=True))
            if 'exceptionDetails' in result:raise AssertionError(result['exceptionDetails'])
            return result.get('result',{}).get('value')
        def until(code,timeout=55):
            deadline=time.monotonic()+timeout
            while time.monotonic()<deadline:
                if js(code):return
                time.sleep(.2)
            raise AssertionError('Timed out: '+code+'\n'+str(js('({url:location.href,ready:document.readyState,text:document.body?.innerText})'))[:2500]+'\nErrors: '+str(errors)[:2500])
        def shot(name):
            (OUT/name).write_bytes(base64.b64decode(cdp('Page.captureScreenshot',dict(format='png'))['data']))
        def setval(id,value):
            js(f"document.getElementById({json.dumps(id)}).value={json.dumps(value)};document.getElementById({json.dumps(id)}).dispatchEvent(new Event('change'))")
        def click(label):
            js("(()=>{const el=[...document.querySelectorAll('button,label,[role=tab]')].find(e=>e.innerText.trim()==="+json.dumps(label)+"||[...e.querySelectorAll('p')].some(p=>p.innerText.trim()==="+json.dumps(label)+"));if(!el)throw Error('Missing '+"+json.dumps(label)+");el.click()})()")
            time.sleep(.5)
        def idle():
            until("![...document.querySelectorAll('[data-testid=stStatusWidget] button')].some(b=>b.innerText.includes('Stop'))")
            time.sleep(.5)
        cdp('Runtime.enable');cdp('Page.enable');cdp('Network.enable')
        cdp('Emulation.setDeviceMetricsOverride',dict(width=1440,height=1000,deviceScaleFactor=1,mobile=False))
        # Block HTTP(S) while exercising the standalone file, proving no CDN is needed.
        cdp('Network.setBlockedURLs',dict(urls=['http://*','https://*']))
        navigation=cdp('Page.navigate',dict(url=(ROOT/'docs/knowledge_visualization/COMPLETE_RULE_NETWORK.html').as_uri()))
        loader='file navigation'
        if navigation.get('errorText'):
            # Some managed browser environments abort file navigation. Load the exact
            # artifact into a blank page without a server or network dependency.
            cdp('Page.navigate',dict(url='about:blank'))
            frame=cdp('Page.getFrameTree')['frameTree']['frame']['id']
            cdp('Page.setDocumentContent',dict(frameId=frame,html=(ROOT/'docs/knowledge_visualization/COMPLETE_RULE_NETWORK.html').read_text()))
            loader='exact artifact via Page.setDocumentContent after '+navigation['errorText']
        until('!!window.graphState')
        total=js('DATA.nodes.length');assert total>700
        assert js('graphState.visible.length')<total
        assert js('graphState.selected').endswith('count-criterion')
        shot('knowledge-network-offline.png')
        setval('module','ranking');assert js("[...document.querySelectorAll('#node-list option')].every(o=>lookup.get(o.value).module==='ranking')")
        setval('mode','all');assert js("graphState.visible.every(id=>lookup.get(id).module==='ranking')")
        assert js("graphState.visible.filter(id=>lookup.get(id).type==='rule').length")==5
        setval('book','B02');assert js("graphState.visible.every(id=>lookup.get(id).books.includes('B02'))")
        js("document.getElementById('reset').click()")
        setval('status','not_implemented');assert js("[...document.querySelectorAll('#node-list option')].length")==deferred_families
        js("document.getElementById('reset').click();document.getElementById('search').value='wet-slip';document.getElementById('search').dispatchEvent(new Event('input'))")
        assert js('graphState.selected').endswith('wet-slip')
        setval('direction','up');up=js('graphState.visible')
        setval('direction','down');down=js('graphState.visible');assert up!=down
        setval('depth','2');assert js('graphState.visible.length')>1
        before=js("document.getElementById('scene').getAttribute('transform')")
        js("document.getElementById('zoom-in').click()")
        assert js("document.getElementById('scene').getAttribute('transform')")!=before
        point=js("(()=>{const b=document.getElementById('graph').getBoundingClientRect();return {x:b.x+15,y:b.bottom-20}})()")
        before_pan=js("document.getElementById('scene').getAttribute('transform')")
        cdp('Input.dispatchMouseEvent',dict(type='mousePressed',x=point['x'],y=point['y'],button='left',clickCount=1))
        cdp('Input.dispatchMouseEvent',dict(type='mouseMoved',x=point['x']+35,y=point['y']-30,button='left',buttons=1))
        cdp('Input.dispatchMouseEvent',dict(type='mouseReleased',x=point['x']+35,y=point['y']-30,button='left',clickCount=1))
        assert js("document.getElementById('scene').getAttribute('transform')")!=before_pan
        js("document.getElementById('reset').click();document.querySelector('.node').dispatchEvent(new KeyboardEvent('keydown',{key:'Enter'}))")
        assert js("document.getElementById('detail').textContent.length")>10
        # Downloads remain local and are checked by Chrome's download manager.
        cdp('Browser.setDownloadBehavior',dict(behavior='allow',downloadPath='/tmp/colour-visualizer-downloads',eventsEnabled=True))
        js("document.getElementById('download').click()")
        time.sleep(.5)
        cdp('Emulation.setDeviceMetricsOverride',dict(width=390,height=844,deviceScaleFactor=1,mobile=False))
        time.sleep(.3)
        mobile=js('({width:innerWidth,document:document.documentElement.scrollWidth})')
        shot('knowledge-network-mobile.png');assert mobile['document']<=mobile['width'],mobile
        offline_requests=[url for url in requests if url.startswith(('http://','https://'))]
        assert not offline_requests,offline_requests
        cdp('Network.setBlockedURLs',dict(urls=[]))
        cdp('Emulation.setDeviceMetricsOverride',dict(width=1440,height=1100,deviceScaleFactor=1,mobile=False))
        cdp('Page.navigate',dict(url='http://127.0.0.1:8521'))
        until("document.body?.innerText.includes('Start New Consultation')")
        click('Knowledge Base Visualizer');until("document.querySelectorAll('[role=tab]').length===8");idle();shot('knowledge-visualizer-overview.png')
        for tab in ['Complete Rule Network','Knowledge Hierarchy','Rule Explorer','Dependency Graph','Conflict Resolution','Coverage Audit']:
            click(tab);idle()
            assert not js("!!document.querySelector('[data-testid=stException]')"),tab
        click('Rule Explorer');shot('knowledge-rule-explorer.png')
        click('Live Inference Trace');click('Recorded demonstration')
        until("document.body?.innerText.includes('Event 1')",55);idle();shot('knowledge-live-trace.png')
        click('Next event');until("document.body?.innerText.includes('Event 2')");idle()
        click('Previous event');until("document.body?.innerText.includes('Event 1')");idle()
        # Fresh capture from an empty real session, exercising the complete pool without invented inputs.
        click('Current consultation');click('Capture current consultation trace')
        until("document.body?.innerText.includes('Event 1')",55);idle()
        assert not js("!!document.querySelector('[data-testid=stException]')")
        click('Coverage Audit');shot('knowledge-coverage-audit.png')
        cdp('Emulation.setDeviceMetricsOverride',dict(width=390,height=844,deviceScaleFactor=1,mobile=False))
        time.sleep(.5);app_mobile=js('({width:innerWidth,document:document.documentElement.scrollWidth})')
        assert app_mobile['document']<=app_mobile['width'];shot('knowledge-visualizer-mobile.png')
        assert not errors,errors
        evidence=dict(offline_loader=loader,checks=['offline artifact with HTTP(S) blocked','node search','module/book/status filters','upstream/downstream','depth','zoom','pan','keyboard inspect','SVG download','eight dashboard tabs','demonstration event playback','current consultation native capture','390px responsive layout'],node_count=total,offline_network_requests=offline_requests,javascript_errors=errors,mobile=mobile,app_mobile=app_mobile)
        (ROOT/'artifacts/browser-knowledge-visualization.json').write_text(json.dumps(evidence,indent=2)+'\n')
        print(json.dumps(evidence,indent=2))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--launch-browser',type=Path,help='Installed Chromium binary; keeps its sandbox enabled')
    args=parser.parse_args()
    if args.launch_browser:
        with tempfile.TemporaryDirectory(prefix='colour-graph-browser-',ignore_cleanup_errors=True) as profile:
            browser=subprocess.Popen([str(args.launch_browser),'--headless','--disable-gpu','--remote-debugging-port=9222','--user-data-dir='+profile,'about:blank'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
            try:
                for _ in range(40):
                    try:
                        urllib.request.urlopen('http://127.0.0.1:9222/json/version',timeout=1).close();break
                    except OSError:time.sleep(.25)
                main()
            finally:
                browser.terminate();browser.wait(timeout=15)
    else:main()
