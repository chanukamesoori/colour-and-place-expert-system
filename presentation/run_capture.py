"""Own browser lifetime for reproducible local screen capture; security sandbox retained."""
import subprocess,time,urllib.request,sys,tempfile
from pathlib import Path
P=Path(__file__).resolve().parent
server=None
try:urllib.request.urlopen('http://127.0.0.1:8531/_stcore/health',timeout=1).close()
except OSError:
 server=subprocess.Popen([sys.executable,'-m','streamlit','run',str(P.parent/'app.py'),'--server.address','127.0.0.1','--server.port','8531','--server.headless','true','--browser.gatherUsageStats','false'],stdout=(P/'evidence/capture_server.log').open('w'),stderr=subprocess.STDOUT)
 for _ in range(100):
  try:urllib.request.urlopen('http://127.0.0.1:8531/_stcore/health',timeout=1).close();break
  except OSError:time.sleep(.2)
with tempfile.TemporaryDirectory(prefix='colour-video-browser-',ignore_cleanup_errors=True) as profile:
 with (P/'evidence/chromium.log').open('w') as log:
  browser=subprocess.Popen(['/home/chanuka/.cache/ms-playwright/chromium-1248/chrome-linux64/chrome','--headless','--disable-gpu','--disable-dev-shm-usage','--disable-background-networking','--remote-debugging-port=9231','--user-data-dir='+profile,'about:blank'],stdout=log,stderr=log)
  try:
   for _ in range(60):
    try:urllib.request.urlopen('http://127.0.0.1:9231/json/version',timeout=1).close();break
    except OSError:time.sleep(.2)
   subprocess.run([sys.executable,str(P/(sys.argv[1] if len(sys.argv)>1 else 'capture_supplement.py'))],check=True)
  finally:
   browser.terminate();browser.wait(timeout=20)
   if server:server.terminate();server.wait(timeout=20)
