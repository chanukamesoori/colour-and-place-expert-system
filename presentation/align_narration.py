"""Align user-supplied wording with locally recognized word timestamps.
Sequence alignment is approximate, not a claim of human-verified forced alignment.
"""
from pathlib import Path
import json,re,difflib,textwrap
P=Path(__file__).resolve().parent
script=(P/'narration/supplied_script.txt').read_text();sentences=script.splitlines();words=script.split()
a=[w for seg in json.loads((P/'evidence/transcription.json').read_text()) for w in seg['words']]
def norm(w):
 s=re.sub('[^a-z0-9]','',w.lower())
 return {'clps':'clips','12':'twelve','34':'thirtyfour','colour':'color','analyse':'analyze','pallets':'palettes','pallet':'palette','visualisations':'visualizations'}.get(s,s)
x=[norm(w) for w in words];y=[norm(w['word']) for w in a];mapping={}
for block in difflib.SequenceMatcher(None,x,y,autojunk=False).get_matching_blocks():
 for k in range(block.size):mapping[block.a+k]=block.b+k
times=[]
for i,w in enumerate(words):
 if i in mapping:aw=a[mapping[i]];start,end=aw['start'],aw['end']
 else:
  lo=max((k for k in mapping if k<i),default=None);hi=min((k for k in mapping if k>i),default=None)
  t0=a[mapping[lo]]['end'] if lo is not None else 0;t1=a[mapping[hi]]['start'] if hi is not None else 269.107687
  count=(hi if hi is not None else len(words))-(lo if lo is not None else -1)-1
  j=i-(lo if lo is not None else -1)-1
  start=t0+(t1-t0)*j/max(count,1);end=t0+(t1-t0)*(j+1)/max(count,1)
 times.append(dict(word=w,start=start,end=end,matched=i in mapping))
index=0;ss=[]
for line in sentences:
 n=len(line.split());ss.append(dict(text=line,start=times[index]['start'],end=times[index+n-1]['end']));index+=n
(P/'evidence/sentence_timing.json').write_text(json.dumps(ss,indent=2));(P/'evidence/aligned_words.json').write_text(json.dumps(times,indent=2))
def stamp(t):
 ms=round(t*1000);return f'{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}'
chunks=[];i=0
while i<len(times):
 j=i
 while j+1<len(times) and j-i<10 and len(' '.join(t['word'] for t in times[i:j+2]))<=83 and times[j+1]['end']-times[i]['start']<5.5:
  if times[j]['word'].endswith(('.', '?','!')):break
  j+=1
 content=' '.join(t['word'] for t in times[i:j+1]);start=times[i]['start'];end=max(start+.4,times[j]['end'])
 if j+1<len(times):end=min(end+.1,times[j+1]['start'])
 chunks.append((start,end,content));i=j+1
out='\n\n'.join(f'{n}\n{stamp(s)} --> {stamp(e)}\n'+textwrap.fill(t,47,break_on_hyphens=False,break_long_words=False) for n,(s,e,t) in enumerate(chunks,1))+'\n'
(P/'output/colour_place_subtitles.srt').write_text(out)
print('Matched',len(mapping),'of',len(words),'words; captions',len(chunks))
for i,s in enumerate(ss):print(i,round(s['start'],2),round(s['end'],2),s['text'][:85])
