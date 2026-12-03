"""Presentation vocabulary and reusable Streamlit components; no expert rules."""
import re
from html import escape
import streamlit as st
from .facts import CATALOG
from .data import read,ROOT
from .views import room_svg,swatches,STUDIO_COLORS
from .explanations import provenance

STAGES=['Room information','Spatial characteristics','Lighting conditions','Existing materials','Desired atmosphere','Design theme','Functional requirements','Final review']
KEY_STAGE={'room_type':STAGES[0],'activity':STAGES[0],'theme':STAGES[5],'mood':STAGES[4],'mood_priority':STAGES[4],'room_length_m':STAGES[1],'room_width_m':STAGES[1],'ceiling_height_m':STAGES[1],'room_depth_m':STAGES[1],'preferred_family':STAGES[4],'excluded_family':STAGES[4],'exclusion_scope':STAGES[4]}
GROUP_STAGE={'Room geometry':STAGES[1],'Lighting conditions':STAGES[2],'Measurements':STAGES[2],'Existing materials':STAGES[3],'Functional requirements':STAGES[6],'Client preferences':STAGES[4]}
WORDING={
 'room_type':('Which space are we designing?','Start with the room you use. This helps the expert system ask the right questions.'),
 'activity':('What happens here most often?','Choose the main activity. Lighting and visual comfort depend on how the space is used.'),
 'spatial_goal':('How would you like the space to feel?','These are perceptual goals. Colours cannot change the physical dimensions of a room.'),
 'daylight_level':('How much natural light does the room feel it receives?','Use your own observation. No light-meter reading is assumed.'),
 'theme':('What design direction feels like you?','Choose a starting point; your materials, preferences and essential needs remain part of the brief.'),
 'mood':('What atmosphere would you like to create?','An invitation to explore. Colour associations do not guarantee an emotional response.'),
 'retained_material':('Which existing material should we work around?','Keep the character you already have. You can record retained surface colours later.'),
 'excluded_family':('Are there colours you want to avoid?','This is an essential exclusion. The system will also ask where it applies.'),
 'preferred_family':('Is there a colour family you would love to include?','An optional preference for a wall or accent, evaluated by CLIPS alongside other criteria.'),
 'local_safety_status':('Have the selected materials been checked for safety and suitability?','Record actual evidence for the applicable requirements. A colour palette cannot certify a material.'),
 'slip_suitability':('Has the flooring been checked for use when wet?','A glossy, matte or textured appearance cannot prove slip suitability. Use evidence for the exact product and intended use.'),
 'moisture_suitability':('Is the floor assembly suitable for this moisture exposure?','Check the finish, substrate and installation system together. Product appearance alone is not evidence.'),
 'boundary_visibility':('Can the important boundary be seen clearly in use?','Record an actual assessment under the intended lighting; a screen colour difference is not a safety test.'),
 'finish_washability':('Will this wall finish tolerate the cleaning it needs?','Use the product cleaning and abrasion documentation, rather than sheen alone.'),
 'critical_boundary':('Are there steps, controls or edges that must stand out?','This helps identify whether an actual visibility review is needed.'),
 'window_orientation':('Which direction do the main windows face?','Orientation helps guide the next questions. In Sri Lanka, actual exposure and shading still need checking.'),
 'shape':('What shape is the room?','A useful part of your brief. This prototype does not reconstruct the floor plan from this answer.')}
LABELS={'monochromatic':'One colour family with tonal variation','analogous':'Related colour families','complementary':'Opposing colour families','free':'No fixed colour relationship','none':'No preference','none_reported':'No glare reported','higher':'A higher ceiling','lower':'A lower ceiling','higher_and_lower':'Both higher and lower','wider':'More open / wider','narrower':'More enclosed','deeper':'More depth','shorter':'Less depth','grounded':'More grounded','low':'Limited daylight','moderate':'Balanced daylight','high':'Abundant daylight','serene':'Serene & restful','earthy':'Earthy & grounded','mellow':'Soft & mellow','dramatic':'Dramatic & intimate','energetic':'Fresh & energetic','tropical_natural':'Tropical natural','tropical_courtyard':'Courtyard living','tropical_expressive':'Expressive tropical','luxury':'Rich & luxurious','rustic':'Rustic & traditional','verified_suitable':'Documented as suitable','unsuitable':'Reported unsuitable','yes':'Yes','no':'No','not_applicable':'Not applicable'}
VISUAL_KEYS={'room_type','shape','daylight_level','window_orientation','theme','mood','retained_material','preferred_family','excluded_family','spatial_goal'}
COLOUR_FAMILY={'red':'#B64435','orange':'#C67B37','yellow':'#CDBB54','green':'#708467','blue':'#5E8194','purple':'#8B7193','neutral':'#CBC8B9','none':'#F1F0E8'}
THEMES={'minimalist':['#ECEAE0','#CCCDBF','#46534C'],'contemporary':['#E3DAD0','#8B9C91','#514D46'],'tropical_natural':['#E8E3D6','#637B4C','#604A34'],'tropical_courtyard':['#E8DFCB','#637B43','#256E79'],'tropical_expressive':['#F0ECE1','#A83E32','#CCA632'],'rustic':['#D9C8A8','#A45F43','#604A34'],'luxury':['#373F3C','#AB8D60','#DDD3BC'],'other':['#DBDED6','#ADBCB0','#8C9C91']}
MOODS={'serene':['#D9E2D7','#AFC2C2','#8C9F9F'],'earthy':['#D2C3A3','#9A704E','#697D51'],'mellow':['#E4D6BD','#CDBB9C','#B0BCAC'],'dramatic':['#343E3B','#8E6753','#C7AE87'],'energetic':['#DBC76B','#CA6E46','#528678'],'none':['#E6E4D9','#C9CEC2','#A7B5A2']}


def human(value,key=None):
    if key=='daylight_level':return LABELS.get(str(value),str(value))
    if value in {'low','moderate','high'}:return str(value).title()
    return LABELS.get(str(value),str(value).replace('_',' ').title())

def stage_for(key):return KEY_STAGE.get(key,GROUP_STAGE.get(CATALOG[key]['group'],STAGES[6]))
def wording(key):return WORDING.get(key,(CATALOG[key]['label'],CATALOG[key]['help'] or 'Record what you know. You can leave this unresolved and return to it later.'))

def html(content):st.markdown(content,unsafe_allow_html=True)

def page_header(title,subtitle,section='Design workspace'):
    html(f'<div class="topline"><span>Colour &amp; Place / {escape(section)}</span><span class="tag">Offline · CLIPS</span></div>')
    st.title(title);st.caption(subtitle)

def badge(text,tone=''):
    return f'<span class="tag {escape(tone)}">{escape(str(text))}</span>'

def stage_strip(active):
    html('<div class="stage-list">'+''.join(f'<span class="stage {"active" if x==active else ""}">{escape(x)}</span>' for x in STAGES)+'</div>')

def brief(session,limit=9):
    with st.container(key='brief_card'):
        st.markdown('### Your room brief')
        st.caption('Recorded by you · updated as you go')
        if not session.answers:st.write('Your room, materials and design direction will take shape here.')
        priority=['room_type','activity','spatial_goal','shape','daylight_level','theme','mood','retained_material','preferred_family','excluded_family']
        ordered=[k for k in priority if k in session.answers]+[k for k in session.answers if k not in priority]
        for key in ordered[:limit]:
            a=session.answers[key];value=human(a.value,key) if a.status=='known' else ('Assessment pending' if a.evidence_state=='pending' else human(a.status))
            html(f'<div class="brief-row"><span>{escape(key.replace("_"," ").title())}</span><strong>{escape(value)}</strong></div>')
        if len(ordered)>limit:
            with st.expander(f'All {len(ordered)} recorded answers'):
                st.dataframe([{'Question':wording(k)[0],'Answer':human(a.value,k) if a.status=='known' else a.status,'Evidence':a.evidence_state or a.provenance} for k,a in session.answers.items()],hide_index=True)
        if session.reviews:st.caption(f'{len(session.reviews)} candidate/scene sample record(s) saved.')


def mini_art(key,value):
    if key=='room_type':
        room={'home_office':'office','dining_room':'living_room'}.get(value,value)
        if room in ('living_room','bedroom','kitchen','office','bathroom'):
            return room_svg(STUDIO_COLORS,human(value),room,instance='choice-'+value)
    if key in {'theme','mood'}:
        cols=(THEMES if key=='theme' else MOODS).get(value,['#D9DDCF','#AEB9A7','#778F7D'])
        return '<div class="choice-swatches">'+''.join(f'<span style="background:{c}"></span>' for c in cols)+'</div>'
    if key in {'preferred_family','excluded_family'}:
        return f'<svg viewBox="0 0 180 90" aria-hidden="true"><circle cx="90" cy="45" r="30" fill="{COLOUR_FAMILY[value]}" stroke="#9ba68f"/></svg>'
    if key=='shape':
        path={'square':'M52 15H128V75H52Z','rectangular':'M25 22H155V68H25Z','irregular':'M35 15H110V40H150V75H35Z','other':'M45 15H125L150 60L82 78L25 46Z'}[value]
        return f'<svg viewBox="0 0 180 90" aria-hidden="true"><path d="{path}" fill="#dfe5d7" stroke="#4c6b59" stroke-width="3"/></svg>'
    if key=='window_orientation':
        arrow={'N':'↑','NE':'↗','E':'→','SE':'↘','S':'↓','SW':'↙','W':'←','NW':'↖','multiple':'↔'}[value]
        return f'<svg viewBox="0 0 180 90" aria-hidden="true"><circle cx="90" cy="45" r="32" fill="#edf1e6" stroke="#83997d"/><text x="90" y="63" text-anchor="middle" fill="#355343" font-size="49">{arrow}</text></svg>'
    if key=='daylight_level':
        light={'low':'#a3b39f','moderate':'#d7dcb9','high':'#e9d691'}[value]
        return f'<svg viewBox="0 0 180 90" aria-hidden="true"><rect x="50" y="15" width="80" height="60" fill="{light}" stroke="#52715c" stroke-width="2"/><path d="M90 15V75M50 45H130" stroke="#52715c"/><circle cx="111" cy="31" r="9" fill="#f9f2cd"/></svg>'
    if key=='retained_material':
        color={'timber':'#99795B','terracotta':'#AF6D4F','tile':'#A8B9AC','stone':'#AAA89A','none':'#E8EADF','other':'#C5C8B8'}[value]
        return f'<svg viewBox="0 0 180 90" aria-hidden="true"><rect x="32" y="12" width="116" height="66" rx="3" fill="{color}"/><path d="M32 34H148M32 56H148M72 12V78M109 12V78" stroke="#fff" stroke-opacity=".28"/></svg>'
    return '<svg viewBox="0 0 180 90" aria-hidden="true"><path d="M30 70L62 26H124L150 70ZM62 26V60H124V26M30 70L62 60M150 70L124 60" fill="#e5e7d9" stroke="#61765f" stroke-width="2"/></svg>'


def choice_cards(key,widget_key):
    options=CATALOG[key]['options']
    visible=options[:6] if key not in {'window_orientation','preferred_family','excluded_family'} else options
    if key=='room_type':visible=['living_room','bedroom','kitchen','office','bathroom','dining_room']
    per_row=3 if len(visible)<=6 else 4
    for start in range(0,len(visible),per_row):
        for col,value in zip(st.columns(per_row,gap='small'),visible[start:start+per_row]):
            with col,st.container(key=f'choice_card_{key}_{value}'):
                html('<div class="choice-art">'+mini_art(key,value)+'</div>')
                def choose(k=widget_key,v=value):st.session_state[k]=v
                st.button(human(value,key),key=f'choice-{key}-{value}',on_click=choose,type='primary' if st.session_state.get(widget_key)==value else 'secondary',width='stretch')
    st.caption('Illustrations are selection aids. Choose a card, then continue; no answer is assumed.')


def show_provenance(rule):
    p=provenance(rule)
    st.caption(f"Production: {rule} · {', '.join(p.get('policies',[])) or 'Engineering control'}")
    for source in p['sources']:
        st.markdown(f"**{source['id']}** · {source['source']} · reference {source['reference']}")
        st.write(source['action'])
        with st.expander('Book and page convention'):st.write(source['book'])
    if not p['sources']:st.caption(f"{p.get('engineering_id','')} · explicit policy/engineering implementation; no source branch claimed.")


def criterion_rows(criteria,max_items=None):
    for row in criteria[:max_items] if max_items else criteria:
        html(f'<div class="evidence-line {escape(row["status"])}"><span class="signal"></span><div>{escape(row["key"].replace("-"," ").title())}<small>{escape(row["surface"])} · {escape(row["scene"])} · {escape(row["status"])}</small></div></div>')


def selected_candidates(result):
    by_id={c['id']:c for c in result['candidates']}
    return [by_id[cid] for cid in result['selected_ids']]


def candidate_title(candidate):
    if candidate['parent'].startswith('B03-P'):return f"Wada · {int(candidate['parent'].split('P')[-1]):03d}"
    return candidate['name']


def guidance(result,modules):
    mapping=read('executable_rule_map.json')
    return [a for a in result['advice'] if mapping[a['rule']]['module'] in modules]


def production_text(name):
    m=read('executable_rule_map.json')[name]
    text=(ROOT/'clips'/f"{m['module']}.clp").read_text()
    start=text.index('(defrule '+name+'\n')
    end=text.find('\n(defrule ',start+1)
    return text[start:end if end!=-1 else len(text)].strip()
