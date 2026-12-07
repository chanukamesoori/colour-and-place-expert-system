"""Preserve CDP event timing at millisecond precision, export 1080p/CFR30."""
from pathlib import Path
import subprocess,json
P=Path(__file__).resolve().parent
for folder in sorted((P/'recordings/raw').iterdir()):
 if not (folder/'events.json').exists():continue
 data=json.loads((folder/'events.json').read_text());frames=data['frames'];duration=data['duration'];lines=[]
 for i,(t,f,_) in enumerate(frames):
  end=frames[i+1][0] if i+1<len(frames) else duration
  lines.extend([f"file '{f}'",'option framerate 1000',f'duration {max(.001,end-(0 if i==0 else t)):.6f}'])
 lines.extend([f"file '{frames[-1][1]}'",'option framerate 1000']);(folder/'frames.ffconcat').write_text('\n'.join(lines)+'\n')
 subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(folder/'frames.ffconcat'),'-vf','scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=0xF4F0E8,fps=30','-t',str(duration),'-c:v','libx264','-threads','3','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-an',str(P/'recordings'/f'{folder.name}.mp4')],check=True)
 print(folder.name,duration,flush=True)
