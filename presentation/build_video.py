"""Reproducible local FFmpeg render: original slides + genuine browser capture + supplied WAV.
Run from repository root: .venv/bin/python presentation/build_video.py
No network. Expert System implementation is untouched.
"""
import json,subprocess,concurrent.futures,math,hashlib,sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
P=Path(__file__).resolve().parent;OUT=P/'output';WORK=P/'work';FPS=30
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
# All cut points follow sentence boundaries, except deliberate intra-sentence supporting shots.
# Entries: end time, asset, source in point, source duration, on-screen callout.
EDITS=[
 (19.4,'slides/01_title.png',0,None,''),
 (36.2,'slides/02_problem.png',0,None,''),
 (50.3,'slides/03_conflict_problem.png',0,None,''),
 (64.8,'slides/04_expert_system.png',0,None,''),
 (76.5,'slides/05_clips.png',0,None,''),
 (86.1,'slides/06_architecture.png',0,None,''),
 (94.2,'slides/07_knowledge.png',0,None,''),
 (104.5,'recordings/source_provenance_final.mp4',0,9,'TRACEABLE KNOWLEDGE  |  Sources remain evidence; coverage is partial'),
 (108.0,'recordings/dashboard.mp4',1,3.5,'ACTUAL APPLICATION  |  Local Streamlit + native CLIPS'),
 (121.0,'recordings/consultation.mp4',3,17,'DYNAMIC QUESTIONING  |  The next question follows the current facts'),
 (131.0,'recordings/consultation.mp4',19,13,'LIVING ROOM  |  Limited daylight · serene atmosphere · tropical natural'),
 (138.0,'slides/11_chain.png',0,None,''),
 (144.3,'recordings/unknown_information.mp4',2,7.5,'INCOMPLETE INFORMATION  |  Skip now; revise the answer later'),
 (151.0,'recordings/recommendations.mp4',18,10,'ALTERNATIVE SOLUTIONS  |  Three actual CLIPS selections · provisional'),
 (159.0,'recordings/palette_comparison_final.mp4',2,12,'COLOUR COMPOSITION + SURFACE ASSIGNMENT  |  Conceptual SVG previews'),
 (162.0,'slides/09_palettes.png',0,None,''),
 (173.0,'slides/10_gates.png',0,None,''),
 (177.0,'recordings/conflict_resolution.mp4',-7,6,'ESSENTIAL CONFLICT DEMO  |  Opposite essential spatial goals → no selection'),
 (188.5,'recordings/dark_lighting_tradeoff.mp4',-14,13,'LIGHTING + DRAMA  |  Fictional brief · compare alternatives; verify samples'),
 (196.0,'recordings/expert_explanation.mp4',5,9,'EXPLANATION FACILITY  |  Reasons, unresolved evidence and source links'),
 (202.3,'slides/12_trace_terms.png',0,None,''),
 (207.0,'recordings/inference_trace.mp4',10,6,'NATIVE CLIPS TRACE  |  Phase agenda and actual fired productions'),
 (212.0,'recordings/live_trace.mp4',-14,12,'OBSERVED INFERENCE  |  Current-consultation fact and firing evidence'),
 (216.0,'recordings/knowledge_network.mp4',3,4,'KNOWLEDGE BASE VISUALIZER  |  Sources, rules and explicit coverage'),
 (221.0,'recordings/knowledge_focus_final.mp4',0,13,'RULE NEIGHBOURHOOD  |  Focused inspection of real knowledge relationships'),
 (225.0,'recordings/rule_details.mp4',5,5,'EXECUTABLE PRODUCTION  |  Actual IF conditions and THEN conclusion'),
 (230.0,'slides/13_graphs.png',0,None,''),
 (242.0,'slides/14_tests.png',0,None,''),
 (250.0,'slides/14_tests.png',0,None,''),
 (269.133333,'slides/15_end.png',0,None,''),
]
def cmd(args,log):
 with open(log,'w') as f:subprocess.run(['ffmpeg','-hide_banner','-y','-loglevel','warning',*args],stdout=f,stderr=f,check=True)
def probe(path):return json.loads(subprocess.check_output(['ffprobe','-v','quiet','-show_format','-show_streams','-of','json',str(path)]))
def overlay(index,label):
 img=Image.new('RGBA',(1920,1080),(0,0,0,0));d=ImageDraw.Draw(img)
 d.rectangle((0,0,1920,86),fill='#203E34');d.rectangle((0,86,1920,90),fill='#AE6349')
 d.text((34,25),label,font=ImageFont.truetype(FONT,25),fill='#F4F0E8')
 # Reserved lower region for subtitles; source viewport scaled to fit, without covering controls.
 d.rectangle((0,946,1920,1080),fill='#F4F0E8');d.text((36,950),'COLOUR & PLACE   /   ACTUAL LOCAL APPLICATION FOOTAGE',font=ImageFont.truetype(FONT,18),fill='#62716A')
 path=WORK/f'overlay-{index:02}.png';img.save(path);return path

def render(index,start,entry):
 end,asset,ss,source_dur,label=entry;endframe=round(end*FPS);startframe=round(start*FPS);frames=endframe-startframe;duration=frames/FPS
 path=P/asset;target=WORK/f'scene-{index:02}.mp4';assert path.exists(),path
 digest=hashlib.sha256((json.dumps([start,entry])+str(path.stat().st_mtime_ns)+('v4' if label else 'v3')).encode()).hexdigest();key=target.with_suffix('.sha256')
 if target.exists() and key.exists() and key.read_text()==digest:return target
 args=[]
 if path.suffix=='.png':
  args=['-loop','1','-framerate','30','-i',str(path)]
  # Gentle zooms in the opening/conclusion; other slides remain steady for legibility.
  if index in (0,len(EDITS)-1):
   filters=f"scale=2304:1296,zoompan=z='1+0.016*on/{frames}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1920x1080:fps=30"
  else:filters='fps=30'
  if index==0:
   args+=['-loop','1','-i',str(P/'slides/title_swatches.png')]
   graph=f"[0:v]{filters}[bg];[bg][1:v]overlay=x=105:y='830+35*exp(-t*1.4)':shortest=1[v]"
  else:graph=f'[0:v]{filters}[v]'
 else:
  actual=float(probe(path)['format']['duration']);ss=max(0,actual+ss) if ss<0 else ss;source_dur=min(source_dur or duration,actual-ss-.05)
  args=['-ss',str(ss),'-t',str(source_dur),'-i',str(path),'-loop','1','-i',str(overlay(index,label))]
  # Preserve aspect ratio. Actual browser image appears between persistent title and caption bands.
  crop='crop=1460:822:350:70,' if any(n in asset for n in ['recommendations.mp4','palette_comparison_final.mp4','expert_explanation.mp4','inference_trace.mp4','rule_details.mp4','live_trace.mp4']) else ''
  if 'palette_comparison_final' in asset:crop='crop=1460:822:350:250,'
  graph=f"[0:v]setpts=(PTS-STARTPTS)*{duration/source_dur},fps=30,{crop}scale=1520:855:force_original_aspect_ratio=decrease,pad=1920:1080:200:90:color=0xF4F0E8,tpad=stop_mode=clone:stop_duration=2[bg];[bg][1:v]overlay=0:0:shortest=1[v]"
 # Short ivory fades at chapter boundaries. Clean cuts within the live demonstration.
 fade=""
 if index==11:
  fade="drawbox=x=98:y=336:w=544:h=264:color=0xAE6349:t=4:enable='between(t,0.3,2.3)',drawbox=x=688:y=336:w=544:h=264:color=0xAE6349:t=4:enable='between(t,2.3,4.3)',drawbox=x=1278:y=336:w=544:h=264:color=0xAE6349:t=4:enable='between(t,4.3,6.8)',"
 if index in (0,1,2,3,4,5,6,8,11,15,16,19,23,27,29):fade+='fade=t=in:st=0:d=0.22:color=0xF4F0E8,'
 if index==len(EDITS)-1:fade+=f'fade=t=out:st={duration-.65}:d=0.65:color=0xF4F0E8,'
 graph+=f';[v]{fade}format=yuv420p,setsar=1[out]'
 args+=['-filter_complex_threads','1','-filter_complex',graph,'-map','[out]','-frames:v',str(frames),'-r','30','-an','-c:v','libx264','-threads','3','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',str(target)]
 cmd(args,WORK/f'scene-{index:02}.log');key.write_text(digest);print('RENDERED',index,asset,f'{duration:.2f}s',flush=True);return target

def main():
 for _,asset,*_ in EDITS:assert (P/asset).exists(),f'Missing required asset: {asset}'
 assert (P/'narration/colour_place_voiceover.wav').exists()
 assert (OUT/'colour_place_subtitles.srt').exists()
 starts=[0]+[e[0] for e in EDITS[:-1]]
 (P/'edit_decisions.json').write_text(json.dumps([{'start':s,'end':e[0],'asset':e[1],'source_start':e[2],'source_duration':e[3],'callout':e[4]} for s,e in zip(starts,EDITS)],indent=2))
 with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:files=list(pool.map(lambda t:render(*t),[(i,s,e) for i,(s,e) in enumerate(zip(starts,EDITS))]))
 concat=WORK/'edit.ffconcat';concat.write_text(''.join("file '"+f.name+"'\n" for f in files));clean=OUT/'COLOUR_AND_PLACE_PRESENTATION.mp4';clean_temporary=WORK/'clean-finalizing.mp4'
 cmd(['-f','concat','-safe','0','-i',str(concat),'-i',str(P/'narration/colour_place_voiceover.wav'),'-map','0:v','-map','1:a','-c:v','copy','-af','volume=-2dB,afade=t=in:st=0:d=0.025,afade=t=out:st=268.85:d=0.25,apad','-c:a','aac','-b:a','192k','-ar','48000','-t','269.133333','-movflags','+faststart',str(clean_temporary)],WORK/'mux.log')
 clean_temporary.replace(clean)
 # Relative SRT path avoids shell escaping and subtitles-filter path punctuation issues.
 import os,re;os.chdir(P)
 srt=(OUT/'colour_place_subtitles.srt').read_text()
 header='[Script Info]\nScriptType: v4.00+\nPlayResX: 1920\nPlayResY: 1080\nWrapStyle: 0\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\nStyle: Default,DejaVu Sans,38,&H00F8F6EF,&H00F8F6EF,&H00203429,&H00203429,0,0,0,0,100,100,0,0,3,1,0,2,100,100,28,1\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n'
 events=[]
 for block in srt.strip().split('\n\n'):
  lines=block.splitlines();start,end=lines[1].split(' --> ')
  def ast(t):return t[1:8]+'.'+t[9:11]
  events.append('Dialogue: 0,'+ast(start)+','+ast(end)+',Default,,0,0,0,, '+r'\N'.join(lines[2:]))
 (OUT/'colour_place_subtitles.ass').write_text(header+'\n'.join(events)+'\n')
 cmd(['-i',str(clean),'-vf',"ass=output/colour_place_subtitles.ass",'-c:v','libx264','-threads','4','-preset','veryfast','-crf','18','-c:a','copy','-movflags','+faststart',str(WORK/'subtitled-finalizing.mp4')],WORK/'subtitled.log')
 (WORK/'subtitled-finalizing.mp4').replace(OUT/'COLOUR_AND_PLACE_PRESENTATION_SUBTITLED.mp4')
 subprocess.run([sys.executable,str(P/'verify_video.py')],check=True)
 print('RENDER COMPLETE',flush=True)
if __name__=='__main__':main()
