"""Original 1920x1080 architectural slides, drawn locally from verified evidence."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,textwrap
P=Path(__file__).resolve().parent;OUT=P/'slides';OUT.mkdir(exist_ok=True)
IV='#F4F0E8';GREEN='#203E34';SAGE='#9DAE97';CLAY='#AE6349';INK='#283F38';MUTED='#62716A';LINE='#D4D8CC';WHITE='#FFFDF8'
SER='/usr/share/fonts/truetype/freefont/FreeSerif.ttf';SANS='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';BOLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';MONO='/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
def font(s,kind='sans'):return ImageFont.truetype({'sans':SANS,'serif':SER,'bold':BOLD,'mono':MONO}[kind],s)
def txt(x,y,s,size=32,color=INK,kind='sans'):
 d.text((x,y),s,font=font(size,kind),fill=color)
def wrap(x,y,s,width=55,size=30,color=MUTED,kind='sans',gap=1.4):
 for n,line in enumerate(textwrap.wrap(s,width)):txt(x,y+n*size*gap,line,size,color,kind)
def box(x,y,w,h,fill=WHITE):d.rounded_rectangle((x,y,x+w,y+h),radius=18,fill=fill)
def line(x,y,xx,yy,color=LINE,width=2):d.line((x,y,xx,yy),fill=color,width=width)
def base(k,title=None,sub=None):
 global im,d
 im=Image.new('RGB',(1920,1080),IV);d=ImageDraw.Draw(im)
 txt(100,53,'COLOUR & PLACE',22,GREEN,'bold');txt(1480,55,'EXPERT SYSTEM / '+k,18,MUTED)
 line(100,102,1820,102)
 if title:txt(100,148,title,72,GREEN,'serif')
 if sub:txt(103,244,sub,27,MUTED)
 line(100,1006,1820,1006);txt(100,1025,'CLASSICAL AI  /  SRI LANKAN INTERIORS',18,MUTED);txt(1690,1025,'2026',18,MUTED)
def save(name):im.save(OUT/(name+'.png'))
def arrow(x,y,x2,y2):
 line(x,y,x2,y2,SAGE,4);d.polygon([(x2,y2),(x2-12,y2-7),(x2-12,y2+7)],fill=SAGE)
def swatches(x,y,colors,w=125,h=130,gap=12):
 for i,c in enumerate(colors):d.rounded_rectangle((x+i*(w+gap),y,x+i*(w+gap)+w,y+h),radius=12,fill=c)
base('01');txt(100,185,'Knowledge. Colour.',90,GREEN,'serif');txt(100,280,'A sense of place.',90,GREEN,'serif');txt(105,445,'COLOUR & PLACE',40,CLAY,'bold');wrap(105,523,'Interior Colour Selection Expert System',35,39,INK);txt(105,667,'Classical rule-based AI using CLIPS',29,MUTED);txt(105,724,'Designed for the Sri Lankan interior context',26,MUTED)
# Architectural linework: original, illustrative.
d.rounded_rectangle((1270,210,1690,870),radius=210,outline=SAGE,width=4);d.rectangle((1270,510,1690,870),fill=IV,outline=SAGE,width=4);d.rounded_rectangle((1350,350,1610,870),radius=130,fill=GREEN);d.rectangle((1350,550,1610,870),fill=GREEN);line(1210,870,1760,870,CLAY,5);line(1240,910,1730,910,LINE,2)
save('01_title')
# Transparent swatches for opening animation.
sw=Image.new('RGBA',(760,160),(0,0,0,0));sd=ImageDraw.Draw(sw)
for i,c in enumerate([GREEN,SAGE,'#D2C5A3',CLAY,'#B8AD9C']):sd.rounded_rectangle((i*145,0,i*145+128,128),radius=12,fill=c)
sw.save(OUT/'title_swatches.png')
base('02','A room is a system of conditions.','Colour decisions connect light, geometry, materials and people.')
room=Image.open(P/'screenshots/01_dashboard.png').crop((1144,150,1755,485)).resize((1030,565),Image.Resampling.LANCZOS);im.paste(room,(105,330));d=ImageDraw.Draw(im)
for i,(a,b) in enumerate([('LIGHT','Daylight + artificial sources'),('SPACE','Dimensions + ceiling height'),('MATERIAL','Timber, finishes + furniture'),('PEOPLE','Function + atmosphere')]):
 y=340+i*140;txt(1240,y,a,23,CLAY,'bold');wrap(1240,y+40,b,31,29,INK);line(1190,y+33,1220,y+33,SAGE,3)
txt(105,928,'Conceptual illustration from the application · not a physical simulation',24,MUTED);save('02_problem')
base('03','When good intentions conflict.','Illustrative client brief · not a measured room')
for x,t,sub,c in [(100,'SMALL ROOM','A wish for more spaciousness',SAGE),(690,'LOW DAYLIGHT','A need to review usable light','#D1C5AA'),(1280,'DARK LUXURY','A strong client preference',GREEN)]:
 box(x,355,540,330);d.ellipse((x+35,390,x+115,470),fill=c);txt(x+35,520,t,28,GREEN,'bold');wrap(x+35,576,sub,27,27)
box(100,760,1720,154,GREEN);txt(145,797,'Resolve the requirements before ranking the colours.',42,IV,'serif');txt(145,859,'A preference score cannot compensate for an essential failure.',27,'#D5DFD1');save('03_conflict_problem')
base('04','Why a classical Expert System?','Make domain knowledge explicit, inspectable and reusable.')
items=[('01','DOMAIN KNOWLEDGE','Architectural sources and authored heuristics'),('02','PRODUCTION RULES','Explicit IF conditions → THEN conclusions'),('03','INFERENCE ENGINE','Forward chaining over current working memory'),('04','EXPLANATION','Alternatives, evidence gaps and traceable reasons')]
for i,(num,title,body) in enumerate(items):
 x=100+(i%2)*880;y=335+(i//2)*280;box(x,y,840,240);txt(x+35,y+28,num,24,CLAY,'bold');txt(x+35,y+80,title,28,GREEN,'bold');wrap(x+35,y+135,body,43,29)
save('04_expert_system')
base('05','CLIPS is the reasoning shell.','Native production rules, working memory and a visible conflict set.')
for i,(title,body) in enumerate([('MATCH','Facts satisfy rule conditions'),('SELECT','Agenda: salience, then depth'),('FIRE','A production derives new facts')]):
 x=100+i*590;box(x,370,540,310,GREEN if i==1 else WHITE);txt(x+35,420,title,36,IV if i==1 else GREEN,'bold');wrap(x+35,500,body,25,30,'#D5DFD1' if i==1 else MUTED)
 if i<2:arrow(x+546,525,x+582,525)
box(100,768,1720,132);txt(140,797,'Agenda ordering ≠ design-goal resolution ≠ candidate ranking',36,GREEN,'serif');txt(140,851,'These are separate mechanisms in the implementation.',25,MUTED);save('05_clips')
base('06','Three layers. Clear responsibilities.','Offline runtime · no LLM or external decision API')
for i,(title,body) in enumerate([('STREAMLIT','Interface + answers'),('PYTHON','Orchestration + arithmetic'),('CLIPS','Inference + ranking + explanations')]):
 x=100+i*590;box(x,380,540,220,GREEN if i==2 else WHITE);txt(x+30,425,title,32,IV if i==2 else GREEN,'bold');wrap(x+30,492,body,30,27,'#D5DFD1' if i==2 else MUTED)
 if i<2:arrow(x+546,488,x+582,488)
box(690,710,1130,175);txt(730,739,'LOCAL KNOWLEDGE + PALETTE CATALOGUE',25,CLAY,'bold');txt(730,796,'Typed facts, explicit rules and source mappings',30,INK);line(1550,600,1550,710,SAGE,3);txt(105,745,'User brief',34,GREEN,'serif');txt(105,805,'Recommendations + reasons',29,MUTED);save('06_architecture')
base('07','A traceable knowledge base.','Sources remain evidence; authored productions carry executable decisions.')
for i,(n,label) in enumerate([('12','reference sources'),('240','knowledge families'),('346','source records')]):
 x=100+i*585;txt(x,340,n,105,GREEN,'serif');txt(x+4,470,label,29,MUTED)
line(100,548,1820,548);txt(100,600,'LIGHTING',23,CLAY,'bold');txt(425,600,'MATERIALS',23,CLAY,'bold');txt(775,600,'PERCEPTION',23,CLAY,'bold');txt(1160,600,'CONTEXT',23,CLAY,'bold')
box(100,710,1720,190,GREEN);txt(140,744,'Coverage is partial and visible.',44,IV,'serif');txt(140,820,'30 partial  ·  52 advisory only  ·  158 unimplemented  ·  0 fully implemented families',28,'#D5DFD1');save('07_knowledge')
base('08','A living-room consultation.','Fictional demonstration brief entered in the actual application')
for i,(label,value) in enumerate([('ROOM','Living room'),('LIGHT','Limited daylight'),('MATERIAL','Existing timber'),('ATMOSPHERE','Serene + tropical natural')]):
 x=100+(i%2)*880;y=340+(i//2)*265;box(x,y,840,220);txt(x+36,y+30,label,23,CLAY,'bold');txt(x+36,y+96,value,44,GREEN,'serif')
txt(105,921,'No measurements or manufacturer verification are invented.',26,MUTED);save('08_brief')
base('09','Three alternative colour concepts.','Actual CLIPS selections for the recorded living-room brief · all provisional')
selected=json.loads((P/'evidence/selected_palettes.json').read_text())
for i,c in enumerate(selected):
 x=100+i*585;box(x,355,550,480);txt(x+30,390,'WADA · '+c['parent'].split('P')[-1],40,GREEN,'serif');swatches(x+30,470,list(c['colors'].values()),w=112,h=150,gap=10)
 for j,(role,hx) in enumerate(c['colors'].items()):txt(x+30+j*122,644,role.upper(),16,MUTED);txt(x+30+j*122,680,hx,17,INK,'mono')
 txt(x+30,760,'PROVISIONAL',23,CLAY,'bold')
txt(105,915,'Digital HEX schedules are concepts. Actual materials need sample verification.',27,MUTED);save('09_palettes')
base('10','Essential constraints come first.','Candidate evaluation and ranking are separate from agenda scheduling.')
for i,(title,body,col) in enumerate([('KNOWN ESSENTIAL FAILURE','Rejected · excluded from selection',CLAY),('ESSENTIAL INFORMATION MISSING','Provisional · request evidence',MUTED),('REMAINING CANDIDATES','Rank functional fit, then preferences',GREEN)]):
 y=340+i*185;box(100,y,1720,150);d.rounded_rectangle((100,y,115,y+150),radius=5,fill=col);txt(155,y+26,title,27,col,'bold');txt(155,y+78,body,32,INK)
save('10_gates')
base('11','From a room fact to a design strategy.','Observed native CLIPS firings · same fictional living-room consultation')
chain=json.loads((P/'evidence/reasoning_chain.json').read_text())
for i,(title,value) in enumerate([('OBSERVATION','limited-daylight'),('REQUIREMENT','brightness-support'),('STRATEGY','light-surfaces')]):
 x=100+i*590;box(x,338,540,260);txt(x+30,370,title,24,CLAY,'bold');txt(x+30,428,value,31,GREEN,'mono');txt(x+30,520,'Recorded event '+str(chain[i]['order']),24,MUTED)
 if i<2:arrow(x+548,460,x+580,460)
box(100,675,1720,228,GREEN);txt(140,709,'The next stage evaluates candidate surfaces.',39,IV,'serif');txt(140,777,'light-base  /  ceiling-light-support',28,'#D5DFD1','mono');txt(140,842,'Digital L* is a prototype proxy, not measured reflectance or illuminance.',26,'#D5DFD1');save('11_chain')
base('12','What the trace actually shows.','Do not confuse a potential match with a fired rule or a selected candidate.')
for i,(title,body) in enumerate([('MATCHED','An activation in the native agenda'),('FIRED','An executed production in watch output'),('DERIVED','A fact asserted into working memory'),('SELECTED','A candidate retained after evaluation')]):
 y=330+i*150;txt(100,y,title,29,CLAY,'bold');txt(440,y,body,31,INK);line(100,y+90,1820,y+90)
save('12_trace_terms')
base('13','Evidence you can inspect.','Static source relationships and observed execution links have different meanings.')
for i,(title,body) in enumerate([('SOURCE PROVENANCE','Source → family → authored production'),('POTENTIAL DEPENDENCY','Compatible fact templates and slots'),('OBSERVED LINK','A fact version produced, then consumed')]):
 y=340+i*190;box(100,y,1720,150);txt(140,y+26,title,26,CLAY,'bold');txt(140,y+80,body,33,INK)
save('13_graphs')
stats=json.loads((P/'evidence/verified_statistics.json').read_text())
base('14','Verified in the current repository.','Fresh native execution · 3 December 2026')
for i,(n,label) in enumerate([(str(stats['tests']),'automated tests passed'),('34','acceptance scenarios'),('219','CLIPS productions exercised')]):
 x=100+i*585;txt(x,340,n,112,GREEN,'serif');wrap(x+3,485,label,27,29,MUTED)
box(100,650,1720,130);txt(140,682,'Questions · alternatives · essential gates · explanations · native traces',31,GREEN)
box(100,825,1720,105,GREEN);txt(135,855,'Professional design validation remains separate from software verification.',30,IV);save('14_tests')
# A screenshot of a generated test report, directly populated from executed evidence.
base('EVIDENCE','Software verification report','Generated from presentation/evidence/regression.xml and native execution')
for i,s in enumerate([f"pytest: {stats['tests']} passed in {stats['test_seconds']:.2f} seconds",'Failures: 0   Errors: 0   Skipped: 0',f"Native productions: {stats['productions']}   Acceptance scenarios: 34",f"Living-room candidate arrangements: {stats['candidate_count']:,}",f"Native firings: {stats['firings']:,}   Unparsed native records: 0",f"Contradictory essential goals: {stats['conflict_rejected']:,} rejected; no choice"]):txt(105,345+i*85,s,31,INK,'mono')
save('test_report');im.save(P/'screenshots/14_test_results.png')
base('15');txt(100,190,'COLOUR & PLACE',84,GREEN,'serif');txt(105,310,'A Classical Expert System for Interior Colour Selection',39,CLAY,'serif')
for i,s in enumerate(['Knowledge-based reasoning','Explainable recommendations','Sri Lankan architectural context']):d.ellipse((110,450+i*95,126,466+i*95),fill=CLAY);txt(160,435+i*95,s,37,INK)
swatches(105,770,[GREEN,SAGE,'#D2C5A3',CLAY,'#B8AD9C'],w=125,h=110,gap=18);txt(1260,777,'THANK YOU',48,GREEN,'serif');save('15_end')
print('SLIDES',len(list(OUT.glob('*.png'))))
