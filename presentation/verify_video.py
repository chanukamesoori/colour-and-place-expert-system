"""Full decode, stream, frame/audio and provenance checks for the rendered deliverables."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import subprocess,json,hashlib,re,wave
P=Path(__file__).resolve().parent;OUT=P/'output';E=P/'evidence';FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def probe(f):return json.loads(subprocess.check_output(['ffprobe','-v','quiet','-show_format','-show_streams','-of','json',str(f)]))
results={}
for name in ['COLOUR_AND_PLACE_PRESENTATION','COLOUR_AND_PLACE_PRESENTATION_SUBTITLED']:
 f=OUT/(name+'.mp4');info=probe(f);v=next(s for s in info['streams'] if s['codec_type']=='video');a=next(s for s in info['streams'] if s['codec_type']=='audio');num,den=map(int,v['avg_frame_rate'].split('/'));duration=float(info['format']['duration'])
 assert 180<=duration<=300 and (v['width'],v['height'])==(1920,1080) and abs(num/den-30)<.01 and v['codec_name']=='h264' and a['codec_name']=='aac'
 log=E/(name+'_decode.log')
 with log.open('w') as handle:r=subprocess.run(['ffmpeg','-hide_banner','-v','error','-xerror','-i',str(f),'-f','null','-'],stdout=handle,stderr=handle)
 assert r.returncode==0 and not log.read_text().strip(),log.read_text()
 qa=E/(name+'_signal.log')
 with qa.open('w') as handle:subprocess.run(['ffmpeg','-hide_banner','-i',str(f),'-vf','blackdetect=d=0.12:pix_th=0.10','-af','volumedetect,silencedetect=noise=-45dB:d=1','-f','null','-'],stdout=handle,stderr=handle,check=True)
 signal=qa.read_text();black=re.findall(r'black_start:[^\n]+',signal);peak=re.findall(r'max_volume: ([-\d.]+) dB',signal);mean=re.findall(r'mean_volume: ([-\d.]+) dB',signal)
 assert not black,black
 assert peak and float(peak[-1])<0
 results[name]={'duration':duration,'width':v['width'],'height':v['height'],'fps':num/den,'video_codec':v['codec_name'],'audio_codec':a['codec_name'],'audio_sample_rate':a['sample_rate'],'full_decode':'PASS','black_intervals':black,'audio_peak_dbfs':float(peak[-1]),'audio_mean_dbfs':float(mean[-1]),'bytes':f.stat().st_size,'sha256':hashlib.sha256(f.read_bytes()).hexdigest()}
 (E/(name+'_ffprobe.json')).write_text(json.dumps(info,indent=2));print('VERIFIED',name,results[name],flush=True)
(OUT/'verification.json').write_text(json.dumps(results,indent=2))
edits=json.loads((P/'edit_decisions.json').read_text());sheet=Image.new('RGB',(1920,6*255),'#F4F0E8');d=ImageDraw.Draw(sheet)
for i,edit in enumerate(edits):
 t=(edit['start']+edit['end'])/2;target=E/f'final_scene_{i:02}.jpg'
 subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',str(OUT/'COLOUR_AND_PLACE_PRESENTATION_SUBTITLED.mp4'),'-frames:v','1','-vf','scale=384:216',str(target)],check=True)
 x=i%5*384;y=i//5*255;sheet.paste(Image.open(target),(x,y));d.text((x+8,y+222),f'{int(t)//60:02}:{int(t)%60:02}  {Path(edit["asset"]).stem[:24]}',font=ImageFont.truetype(FONT,14),fill='#203E34')
sheet.save(OUT/'VIDEO_CONTACT_SHEET.jpg',quality=94)
for label,t in [('opening',7),('middle',153),('reasoning',204.5),('ending',266.5)]:
 subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',str(OUT/'COLOUR_AND_PLACE_PRESENTATION_SUBTITLED.mp4'),'-frames:v','1',str(OUT/f'frame_{label}.png')],check=True)
print('CONTACT SHEET READY',flush=True)
