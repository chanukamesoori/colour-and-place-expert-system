"""Local CPU transcription for presentation timing only; not application runtime."""
import json
from pathlib import Path
from faster_whisper import WhisperModel
P=Path(__file__).resolve().parent
model=WhisperModel('base.en',device='cpu',compute_type='int8',cpu_threads=4,download_root=str(P/'work/models'))
segments,info=model.transcribe(str(P/'narration/colour_place_voiceover.wav'),beam_size=5,word_timestamps=True,vad_filter=True,initial_prompt='Colour and Place. CLIPS. Streamlit. Sri Lankan interior colour selection expert system. Knowledge base. Forward chaining.')
rows=[]
for s in segments:
 row={'start':s.start,'end':s.end,'text':s.text.strip(),'words':[{'start':w.start,'end':w.end,'word':w.word,'probability':w.probability} for w in s.words]};rows.append(row);print(f'{s.start:.2f}-{s.end:.2f} {s.text}',flush=True)
(P/'evidence/transcription.json').write_text(json.dumps(rows,indent=2))
(P/'narration/transcript.txt').write_text('\n'.join(r['text'] for r in rows)+'\n')
