from pathlib import Path
import subprocess,json
from PIL import Image,ImageDraw,ImageFont
P=Path(__file__).resolve().parent
names=['consultation','unknown_information','recommendations','expert_explanation','inference_trace','knowledge_network','rule_details','live_trace']
for name in names:
 file=P/'recordings'/f'{name}.mp4';data=json.loads(subprocess.check_output(['ffprobe','-v','quiet','-show_format','-of','json',str(file)]));dur=float(data['format']['duration']);out=Image.new('RGB',(1440,850),'#F4F0E8');d=ImageDraw.Draw(out)
 for i in range(6):
  t=(dur-1)*i/5;f=P/'work'/f'{name}_{i}.jpg';subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',str(file),'-frames:v','1','-vf','scale=480:270',str(f)],check=True);out.paste(Image.open(f),((i%3)*480,(i//3)*420));d.text(((i%3)*480+10,(i//3)*420+278),f'{name} {t:.1f}s',fill='#203E34',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',22))
 out.save(P/'evidence'/f'contact_{name}.jpg')
