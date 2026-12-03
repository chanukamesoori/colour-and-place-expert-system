"""Page compositions using reusable components and actual engine outputs."""
import json
from html import escape
import streamlit as st
from .data import read,ROOT
from .facts import CATALOG,EVIDENCE_KEYS
from .views import room_svg,swatches,STUDIO_COLORS,ROOM_TYPES
from .ui_components import (html,badge,page_header,brief,stage_for,stage_strip,wording,human,choice_cards,VISUAL_KEYS,show_provenance,criterion_rows,selected_candidates,candidate_title,guidance,production_text,STAGES)
from .explanations import reasoning_summary,firing_events,why_not
from .report import report_json,report_html
from .exploration import evaluate_exploration


def viewed_room(session):
    answer=session.answers.get('room_type')
    value=answer.value if answer and answer.status=='known' else 'living_room'
    return {'home_office':'office','dining_room':'living_room'}.get(value,value) if value in (*ROOM_TYPES,'home_office','dining_room') else 'living_room'


def dashboard(session,start,navigate,restore_widget):
    html('<div class="topline"><span>A thoughtful approach to Sri Lankan interiors</span><span class="tag">Local &amp; offline</span></div>')
    left,right=st.columns([1.05,1],gap='large')
    with left:
        html('<p class="eyebrow">Light. Material. A sense of place.</p><h1 class="hero-title">A considered colour story,<br><em>made for your space.</em></h1><p class="hero-copy">Bring your room, your materials and your ideas. Explore colour alternatives with an expert system that makes its reasoning visible.</p>')
        st.button('Start New Consultation',type='primary',icon=':material/arrow_forward:',on_click=start,width='stretch')
        if st.button('Continue Saved Consultation',icon=':material/folder_open:',width='stretch'):
            st.session_state.show_restore=True
        if session.answers:st.button('Continue current room',on_click=navigate,args=('Room Analysis',),icon=':material/play_arrow:',width='stretch')
        if st.session_state.get('show_restore'):
            with st.container(border=True):
                st.caption('Open your locally saved JSON file. Nothing is uploaded to a cloud service.')
                restore_widget('dashboard')
    with right:
        html('<div class="hero-art">'+room_svg(STUDIO_COLORS,'Studio illustration',instance='hero')+'<div class="art-note">ILLUSTRATIVE COLOURS · YOUR RECOMMENDATIONS FOLLOW YOUR BRIEF</div></div>')
    html('<div class="section-label">From the room you have to a palette you can explain</div><div class="process-grid"><div class="process-card"><span>01</span><h4>Tell us about your space</h4><p>A contextual interview about light, materials and the way you live. Skip what you do not know.</p></div><div class="process-card"><span>02</span><h4>Explore considered alternatives</h4><p>Compare surface colours and see the requirements each concept satisfies or leaves unresolved.</p></div><div class="process-card"><span>03</span><h4>Understand every decision</h4><p>Follow the actual CLIPS rules, source references and checks needed before specification.</p></div></div>')
    header,action=st.columns([3,1])
    with header:st.markdown('### A little colour inspiration')
    with action:
        if st.button('Explore the library',icon=':material/arrow_outward:'):
            st.session_state.library_section='Palettes';navigate('Knowledge Explorer');st.rerun()
    palettes=read('palette_library.json')['palettes']
    for col,p in zip(st.columns(3),[palettes[2],palettes[7],palettes[14]]):
        with col,st.container(border=True):
            html(f'<div class="palette-index">From the original catalogue</div><div class="palette-name">Wada · {p["source_palette"]:03d}</div>'+swatches({f'Swatch {i+1}':c for i,c in enumerate(p['colors'])}))
            st.caption(f"{p['id']} · PDF p. {p['pdf_page']} · uncalibrated scan colours, not room recommendations")
    st.markdown('### Design knowledge, made inspectable')
    counts=[('Catalogue palettes',len(palettes)),('CLIPS productions',len(read('executable_rule_map.json'))),('Adopted policies',len(read('conflict_policies.json'))),('Source records',len(read('source_rule_registry.json')))]
    for col,(title,value) in zip(st.columns(4),counts):col.metric(title,value)
    st.caption('A classical, forward-chaining expert system. Knowledge coverage is partial and visible in the library. Screen previews are conceptual; actual materials and professional requirements need evidence.')


def evidence_form(key,prior,widget_key):
    numeric=CATALOG[key]['type']=='number'
    if numeric:
        value=st.text_input('Your answer',value=str(prior.value) if prior and prior.status=='known' else '',key=widget_key)
        mode='documented'
    else:
        choices=['documented','pending','unknown','not_applicable','reported_failure']
        labels={'documented':'Verified by documentation','pending':'Professional assessment pending','unknown':'Unknown / no evidence yet','not_applicable':'Not applicable (requires review)','reported_failure':'Known or reported unsuitable'}
        mode=st.selectbox('Evidence status',choices,index=choices.index(prior.evidence_state) if prior and prior.evidence_state in choices else None,format_func=labels.get,key='evidence-mode-'+widget_key)
        value=st.selectbox('Documented finding',['verified_suitable','unsuitable'],index=None,format_func=human,key='finding-'+widget_key)
    provenance=st.selectbox('Evidence provenance',['manufacturer','measured'],index=None,format_func=lambda v:'Manufacturer documentation' if v=='manufacturer' else 'Recorded measurement / assessment',key='evidence-source-'+widget_key)
    reference=st.text_input('Evidence reference',value=prior.reference if prior else '',placeholder='Exact product + document/page/date, or assessment record',key='evidence-ref-'+widget_key)
    st.caption('Examples of reference formats: product identifier + technical datasheet section/date; or signed assessment record + surface, scene and date. These are formats, not supplied evidence. This app cannot authenticate a document.')
    st.caption('Pending and unknown stay unresolved. Selecting not applicable does not waive a mandatory CLIPS check.')
    return value,mode,provenance,reference


def analysis(session,r,save_answer,fresh_form,navigate):
    page_header('Let’s get to know your room.','A design interview that follows your answers. The expert system chooses the next relevant question.','Room analysis')
    with st.expander('Work stage and retained review history'):
        current=session.answers.get('consultation_stage')
        stages=['concept','specification','verification']
        chosen=st.selectbox('Work stage',stages,index=stages.index(current.value) if current and current.status=='known' else None,format_func=human)
        if st.button('Apply work stage') and chosen:
            save_answer('consultation_stage',chosen);st.rerun()
        st.caption('Concept work keeps essential checks unresolved and defers technical lamp collection. Specification/verification use actual product and sample records.')
        if session.review_history:st.json(session.review_states(),expanded=False)
        if session.material_evidence_history:st.json(session.material_evidence_history,expanded=False)
    key=st.session_state.get('edit_question') or r['next_question']
    stage=stage_for(key) if key else 'Final review';stage_strip(stage)
    answered=len(session.answers);pending=len(r['questions']);gaps=r['missing_inputs']
    a,b,c=st.columns(3)
    a.metric('Answers recorded',answered);b.metric('Relevant questions remaining',pending);c.metric('Essential input gaps',len(gaps))
    st.progress(answered/max(answered+pending,1),text=f'Current stage: {stage} · question totals adapt to your answers')
    left,right=st.columns([1.75,1],gap='medium')
    with left,st.container(key='question_card'):
        if key:
            q=CATALOG[key];title,description=wording(key);prior=session.answers.get(key)
            html('<p class="eyebrow">'+escape(stage)+' · one useful question at a time</p>')
            st.subheader(title);st.write(description)
            request=next((x for x in r['questions'] if x['key']==key),None)
            with st.expander('Why is the system asking?',icon=':material/help_outline:'):
                st.write(request['reason'] if request else 'You opened this field to revise the brief or add optional information.')
                if request:show_provenance(request['rule'])
            widget_key=f'value-{key}-{st.session_state.answer_epoch}'
            if key in VISUAL_KEYS:choice_cards(key,widget_key)
            with st.form('answer-form-'+key):
                evidence='user';reference='';mode=''
                if key in EVIDENCE_KEYS:
                    value,mode,evidence,reference=evidence_form(key,prior,widget_key)
                elif q['type']=='enum':
                    value=st.selectbox('Your answer',q['options'],index=q['options'].index(prior.value) if prior and prior.status=='known' else None,format_func=lambda v:human(v,key),placeholder='Choose a card or select an answer…',key=widget_key)
                else:
                    value=st.text_input('Your answer',value=str(prior.value) if prior and prior.status=='known' else '',placeholder='#604A34' if q['type']=='hex' else 'Enter a value',key=widget_key)
                    st.caption(q['help'])
                if st.form_submit_button('Save and continue',type='primary',icon=':material/arrow_forward:',width='stretch'):
                    try:
                        if key in EVIDENCE_KEYS:
                            if mode in {'pending','unknown'}:save_answer(key,status='unknown',reference=reference,evidence_state=mode)
                            elif mode=='not_applicable':save_answer(key,status='not_applicable',reference=reference,evidence_state=mode)
                            elif mode=='reported_failure':save_answer(key,'unsuitable',reference=reference,evidence_state=mode)
                            elif mode=='documented':save_answer(key,value,provenance=evidence,reference=reference,evidence_state=mode)
                            else:raise ValueError('Choose an evidence status; nothing is verified by default.')
                        else:save_answer(key,value)
                        st.rerun()
                    except (ValueError,TypeError) as exc:st.error(str(exc))
            a,b,c=st.columns(3)
            if a.button('Back',disabled=not session.history,icon=':material/arrow_back:',width='stretch'):
                session.back();fresh_form();st.session_state.pop('edit_question',None);st.rerun()
            if b.button('Keep unknown',width='stretch'):save_answer(key,status='unknown');st.rerun()
            if c.button('Skip this question',width='stretch'):save_answer(key,status='skipped');st.rerun()
        else:
            st.subheader('Your current interview is complete.')
            st.write('Every requested question has an answer or an explicit unresolved state. You can review the brief and compare concepts.')
        if gaps:
            with st.expander(f'{len(gaps)} essential input checks still need attention',icon=':material/fact_check:'):
                for gap in gaps:st.write(gap['reason'])
                st.caption('These are CLIPS information-gap facts, including skipped or pending evidence. Candidate-specific checks follow during evaluation.')
        st.button('Explore recommendations',on_click=navigate,args=('Colour Recommendations',),icon=':material/palette:',width='stretch')
    with right:
        brief(session)
        with st.expander('Revise or add a detail',expanded=True,icon=':material/edit_note:'):
            category=st.selectbox('Design category',['All',*STAGES[:-1]],key='edit-category')
            fields=[k for k in CATALOG if category=='All' or stage_for(k)==category]
            field=st.selectbox('Revise or add an optional field',fields,format_func=lambda k:wording(k)[0])
            if st.button('Edit selected field',width='stretch'):
                st.session_state.edit_question=field;fresh_form();st.rerun()
        with st.expander('Final review'):
            st.write('Recorded answers stay separate from proposed colours and from product verification.')
            st.dataframe([{'Input':wording(k)[0],'Value':str(a.value) if a.status=='known' else a.status,'Evidence state':a.evidence_state or a.provenance} for k,a in session.answers.items()],hide_index=True)


def recommendations(session,r,navigate):
    page_header('Three ways to see your space.','Alternative colour stories selected by CLIPS from your current brief. Fewer are shown when fewer qualify.','Colour recommendations')
    selected=selected_candidates(r);rejected=sum(c['status']=='rejected' for c in r['candidates'])
    if not selected:
        html('<div class="empty-state"><h3>No concept selected yet</h3><p>Complete the room brief or inspect an essential conflict. No failed requirement is traded for a better styling score.</p></div>')
        conflicts=[a for a in r['advice'] if a['kind']=='conflict']
        for a in conflicts:st.warning(a['text'])
        blocked={x['reason'] for c in r['candidates'] for x in c['criteria'] if x['status']=='unsatisfied' and x['priority'] in {'hard_safety','hard_client'}}
        for reason in sorted(blocked):st.write(reason)
        st.button('Inspect rejected alternatives',on_click=navigate,args=('Expert Explanation',))
        st.button('Return to the room brief',on_click=navigate,args=('Room Analysis',));return
    if all(c['status']=='provisional' for c in selected):st.info('Provisional colour concepts · required evidence is still missing. These are not confirmed material specifications.',icon=':material/info:')
    strip=[]
    for key in ('room_type','theme','daylight_level','retained_material'):
        a=session.answers.get(key)
        if a:strip.append(badge(f'{key.replace("_"," ").title()}: {human(a.value,key) if a.status=="known" else a.status}'))
    html('<div class="pill-row">'+''.join(strip)+'</div>')
    for col,c in zip(st.columns(len(selected),gap='medium'),selected):
        with col,st.container(key='palette_card_'+c['id']):
            html(f'<div class="palette-banner"><span class="palette-index">Alternative {c["rank"]:02d}</span>{badge(c["status"],"clay" if c["status"]=="provisional" else "")}</div><div class="palette-name">{escape(candidate_title(c))}</div><div class="palette-sub">{escape(c["id"])} · {escape(c["origin"])}</div><div class="palette-preview">'+room_svg(c['colors'],c['name'],viewed_room(session),instance='recommend-'+c['id'])+'</div>'+swatches(c['colors']))
            st.caption('Select a swatch to inspect its digital value.')
            for note in r.get('ranking_notes',[]):
                if note['candidate']==c['id']:st.caption(note['reason'])
            good=[x for x in c['criteria'] if x['status']=='satisfied'];issues=[x for x in c['criteria'] if x['status']!='satisfied']
            st.markdown('**What this palette satisfies**');criterion_rows(good,max_items=4)
            if not good:st.caption('No applicable criterion is confirmed satisfied yet.')
            with st.expander(f'What still needs verification? ({len(issues)})'):
                for x in issues:
                    st.markdown(f"**{x['key'].replace('-',' ').title()}** · {x['surface']} / {x['scene']}")
                    st.write(x['reason']);st.caption(f"{x['status']} · {x['rule']}")
            with st.expander('Why this palette?'):
                st.write(r['ranking']);st.caption(f"Functional task criteria satisfied: {c.get('functional',0)}. Valuable criteria satisfied: {c['valuable']} · optional: {c['optional']}. Equal scores are ties, resolved by stable ID.")
                for x in c['criteria']:
                    st.write(x['reason']);show_provenance(x['rule'])
                if c['edits']:st.write('Tracked adaptations:',c['edits'])
            with st.expander('Finish, materials and lighting'):
                st.caption('Context shared by the current brief; product-specific compatibility is not inferred from a HEX colour.')
                for topic,modules in [('Finish and material considerations',{'materials'}),('Lighting considerations',{'lighting','daylight'})]:
                    st.markdown('**'+topic+'**');notes=guidance(r,modules)
                    if not notes:st.caption('No specific guidance fired. Add the relevant room details or obtain product evidence.')
                    for a in notes:
                        st.write(a['text']);show_provenance(a['rule'])
            with st.expander('Evidence and assurance'):
                st.write(c['assurance']['reason']);st.write(f"Assurance: {c['assurance']['level']}. Evidence coverage: {c['coverage']}%.")
                st.caption('Coverage counts evaluated criteria, including failures. It is not suitability or confidence.')
            if st.button('View this room',key='view-'+c['id'],icon=':material/open_in_full:',width='stretch'):
                st.session_state.compare_left=c['id'];navigate('Room Visualization');st.rerun()
    st.markdown('### The finishing details')
    topics=[('Finish & materials',{'materials'}),('Light & atmosphere',{'lighting','daylight'}),('Room & context',{'geometry','context','composition','mood_theme','accessibility'})]
    for col,(title,modules) in zip(st.columns(3),topics):
        with col,st.container(border=True):
            st.markdown('#### '+title);notes=guidance(r,modules)
            if not notes:st.caption('No specific guidance has fired for the current inputs. Add the relevant detail to your room brief.')
            for a in notes[:3]:st.write(a['text']);st.caption(f"{a['surface']} · {a['rule']}")
            if len(notes)>3:
                with st.expander('More considerations'):
                    for a in notes[3:]:st.write(a['text']);show_provenance(a['rule'])
    left,right=st.columns(2)
    left.button('Compare alternatives side by side',on_click=navigate,args=('Room Visualization',),icon=':material/compare:',width='stretch')
    right.button('Why not the others?',on_click=navigate,args=('Expert Explanation',),icon=':material/account_tree:',width='stretch')
    st.caption(f"{len(r['candidates']):,} evaluated arrangements · {rejected:,} rejected by essential constraints. Retained surface colours remain fixed.")


def visualization(session,r):
    page_header('See the palette in place.','A visual comparison studio. Changing the illustration does not change your room brief or the expert recommendation.','Room visualization')
    selected=selected_candidates(r)
    if not selected:st.info('Complete a room brief to see selected alternatives.');return
    room=st.selectbox('Viewed room template',ROOM_TYPES,index=ROOM_TYPES.index(viewed_room(session)),format_func=human,key='view-room')
    st.caption('Conceptual illustrations only · no accurate lighting, material performance or physical dimensions are simulated.')
    accent_wall=st.checkbox('Preview the accent on the end wall',value=False)
    st.caption('Width goals use main/side walls; depth goals use the accent as an end-wall proposal. Confirm actual placement; the preview is not a dimensional prediction.')
    choices={c['id']:c for c in selected};ids=list(choices)
    for key in ['compare_left','compare_right']:
        if st.session_state.get(key) not in ids:st.session_state.pop(key,None)
    for i,col in enumerate(st.columns(2,gap='medium')):
        with col,st.container(border=True):
            cid=st.selectbox('Compare alternative',ids,index=min(i,len(ids)-1),format_func=lambda v:candidate_title(choices[v]),key='compare_left' if i==0 else 'compare_right')
            c=choices[cid]
            surface=st.selectbox('Inspect surface',['wall','ceiling','floor','accent'],format_func=human,key=f'surface-{i}')
            html(room_svg(c['colors'],c['name'],room,surface,instance=f'compare-{i}',accent_wall=accent_wall))
            html(swatches(c['colors']))
            st.code(c['colors'][surface],language=None)
            st.caption(f"{human(surface)} · {c['id']} · {c['status']} · copy the HEX above")
            st.download_button('Download room SVG',room_svg(c['colors'],c['name'],room,instance=f'download-{i}'),f'{cid}-{room}.svg','image/svg+xml',key=f'svg-{i}',icon=':material/download:')
    materials=[f'{k.replace("_"," ").title()}: {a.value}' for k,a in session.answers.items() if k in {'retained_material','floor_material','substrate','gloss'} and a.status=='known']
    st.caption('Recorded materials · '+(' / '.join(materials) if materials else 'No material identification recorded yet.'))
    with st.expander('Explore a colour change',icon=':material/tune:'):
        st.write('Experiment separately from the recommended palettes. Retained surfaces are locked. A changed palette needs a new CLIPS evaluation and new physical sample records.')
        parent_id=st.selectbox('Starting palette',ids,format_func=lambda v:candidate_title(choices[v]),key='explore-parent')
        parent=choices[parent_id];colors={}
        for col,surface in zip(st.columns(4),['wall','ceiling','floor','accent']):
            retained=session.answers.get('retained_'+surface);locked=bool(retained and retained.status=='known')
            with col:colors[surface]=st.color_picker(human(surface)+(' · retained' if locked else ''),parent['colors'][surface],disabled=locked,key=f'custom-{parent_id}-{surface}')
        preview_signature=json.dumps([session.snapshot(),parent_id,colors],sort_keys=True)
        html(room_svg(colors,'Visual experiment — not a recommendation',room,instance='exploration'))
        if st.button('Evaluate this exploration with CLIPS',type='primary'):
            try:
                st.session_state.exploration_result=evaluate_exploration(session,parent_id,colors)
                st.session_state.exploration_signature=preview_signature
            except ValueError as exc:st.error(str(exc))
        if st.session_state.get('exploration_signature')==preview_signature:
            er=st.session_state.exploration_result;candidate=er['candidates'][0]
            st.write(f"CLIPS outcome: **{candidate['status']}** · assurance: **{candidate['assurance']['level']}**")
            st.caption('Evaluated on its own against this brief; not promoted into the saved shortlist. Original recommendations remain unchanged.')
            criterion_rows(candidate['criteria'])
            st.download_button('Save evaluated exploration report',report_json(er),'explored-palette.json','application/json')
    with st.expander('Compare digital swatches (similarity only)'):
        from .colour_math import lab,delta_e_2000
        all_colors=sorted({value for c in selected for value in c['colors'].values()})
        first=st.selectbox('First digital swatch',all_colors,key='match-first');second=st.selectbox('Second digital swatch',all_colors,index=min(1,len(all_colors)-1),key='match-second')
        st.metric('CIEDE2000 digital difference',f'{delta_e_2000(lab(first),lab(second)):.2f}')
        st.caption('Assumed sRGB D65 / 2° observer. Similarity only; not harmony, paint matching, physical LRV or accessibility.')


def explanation(session,r):
    with st.expander('Derived requirements, strategies and unresolved checks'):
        st.json({key:r.get(key,[]) for key in ['observations','requirements','strategies','ranking_notes']},expanded=False)
        if r.get('review_history'):st.json(r['review_history'],expanded=False)
    page_header('Follow the thinking.','Inspect the facts, competing requirements and actual rule firings behind your alternatives.','Expert explanation')
    summary=reasoning_summary(r)
    html('<div class="reasoning-flow">'+''.join(f'<div class="reason-step"><b>{summary[k]:,}</b><span>{label}</span></div>' for k,label in [('recorded_facts','Recorded answers'),('matched_rules_in_snapshots','Rules matched*'),('fired_rules','Distinct rules fired'),('evaluated','Candidate conclusions'),('rejected','Rejected'),('selected','Selected')])+'</div>')
    st.caption('Rejected candidates are excluded; selection is from eligible or provisional candidates only.')
    st.caption('*Matched rules come from phase-start agenda snapshots (up to 100 activations each); later matches may fire too. Firings are recorded from native CLIPS watch output, not simulated.')
    overview,alternatives,technical=st.tabs(['The design reasoning','Why not the others?','CLIPS agenda & trace'])
    with overview:
        left,right=st.columns([1,1.3])
        with left:
            brief(session,7)
            st.markdown('### What is still unknown?')
            if r['missing_inputs']:
                for gap in r['missing_inputs']:
                    st.warning(gap['reason'])
                    st.caption(f"{human(gap['key'])} · {gap['rule']}")
            else:st.caption('No essential input gap facts were asserted. Candidate sample checks and other unresolved criteria are listed separately below.')
            with st.expander('Recorded input facts and evidence'):
                st.dataframe(list(r['inputs'].values()),hide_index=True)
        with right:
            st.markdown('### How competing requirements are resolved')
            st.write('Essential failures reject a candidate. Unknown essential checks leave it provisional. Only then do valuable and optional satisfied criteria order the remaining alternatives. Aesthetic scores cannot compensate for an essential failure.')
            st.caption(r['ranking'])
            st.write('Rule execution uses the CLIPS agenda: higher salience first, then the depth strategy for ties. This determines which rule fires next; it is separate from resolving design requirements or ranking palettes.')
            with st.expander(f'Actual inferred guidance ({len(r["advice"])})'):
                for a in r['advice']:
                    st.write(a.get('text',a.get('message',str(a))))
                    show_provenance(a['rule'])
            st.markdown('### Selected alternatives')
            for candidate in selected_candidates(r):
                with st.container(border=True):
                    st.markdown(f"**{candidate['rank']:02d} · {candidate_title(candidate)}** · {candidate['status']}")
                    html(swatches(candidate['colors']))
                    st.caption(f"Assurance: {candidate['assurance']['level']} · {candidate['coverage']}% of applicable criteria have known outcomes. This is evidence coverage, not suitability or probability.")
                    with st.expander('Requirements and traceable conclusions'):
                        criterion_rows(candidate['criteria'])
                        rules=sorted({c['rule'] for c in candidate['criteria']})
                        for rule in rules:show_provenance(rule)
            if not r['selected_ids']:st.info('No selected alternative. Inspect rejected candidates and revise relevant client constraints or obtain missing evidence.')
    with alternatives:
        st.subheader('Every evaluated candidate has an outcome')
        status=st.selectbox('Candidate outcome',['All','eligible','provisional','rejected'],key='outcome-filter')
        query=st.text_input('Find a candidate',placeholder='Candidate ID or palette name',key='candidate-search').lower()
        candidates=[c for c in r['candidates'] if (status=='All' or c['status']==status) and query in (c['id']+' '+c['name']).lower()]
        st.caption(f'{len(candidates):,} matching candidates · conclusions are produced by CLIPS')
        if candidates:
            by_id={c['id']:c for c in candidates}
            cid=st.selectbox('Inspect candidate',list(by_id),format_func=lambda v:f"{v} · {candidate_title(by_id[v])}")
            candidate=by_id[cid];outcome=why_not(r,cid)
            html(swatches(candidate['colors']))
            st.write(f"**{candidate['status'].title()}** · selected rank: {candidate['rank'] or 'not selected'} · valuable satisfied: {candidate['valuable']} · optional satisfied: {candidate['optional']}")
            st.caption(outcome['selection_note'])
            criterion_rows(outcome['criteria'])
            for rule in sorted({x['rule'] for x in outcome['criteria']}):show_provenance(rule)
        else:st.info('No candidates match this filter.')
    with technical:
        st.subheader('The actual match–select–fire cycle')
        st.caption(f"{r['compiled_rules']} compiled productions · {r['firings']:,} total firings. Forward chaining only; contextual inquiry is not backward chaining.")
        phase=st.selectbox('Inference phase',[p['phase'] for p in r['phases']])
        phase_record=next(p for p in r['phases'] if p['phase']==phase)
        st.write(f"{phase_record['activation_count']:,} activations at phase entry · {phase_record['firings']:,} actual firings in this phase")
        st.dataframe(phase_record['agenda'],hide_index=True)
        st.caption('This is a bounded phase-entry snapshot, not every intermediate conflict set. Salience and activation descriptions are native CLIPS data.')
        events=firing_events(r);filtered=[e for e in events if e['phase']==phase]
        st.dataframe([{k:v for k,v in e.items() if k!='matched_fact_ids'} for e in filtered[:200]],hide_index=True)
        st.caption('First 200 firings in the selected phase; download the complete native trace below.')
        if filtered:
            event_index=st.selectbox('Inspect firing',range(len(filtered)),format_func=lambda i:f"{filtered[i]['order']} · {filtered[i]['rule']}")
            event=filtered[event_index];st.code(production_text(event['rule']),language='clips');show_provenance(event['rule'])
            facts=[r['initial_facts'][fid] for fid in event['matched_fact_ids'] if fid in r['initial_facts']]
            if facts:
                with st.expander('Referenced initial facts'):st.json(facts)
            st.caption('IDs absent from the initial snapshot refer to runtime facts or later versions; their historical contents are not reconstructed.')
        with st.expander('Raw CLIPS trace preview'):st.code(r['native_trace'][:20000],language='text')
        st.download_button('Download complete native trace',r['native_trace'],'clips-trace.txt','text/plain')
    with st.expander('Record physical sample evidence',icon=':material/fact_check:'):
        st.write('Record an actual sample assessment for one candidate and one lighting scene. This is user-supplied evidence, not an authenticated professional sign-off. Changing the brief invalidates these records.')
        with st.form('sample-review'):
            cid=st.selectbox('Candidate assessed',[c['id'] for c in r['candidates']],index=None,key='review-candidate')
            scene=st.selectbox('Lighting scene',['day','evening'],index=None,key='review-scene')
            outcome=st.selectbox('Observed outcome',['satisfied','unsatisfied'],index=None,key='review-outcome')
            ref=st.text_area('Sample / assessment reference',key='review-reference',placeholder='Actual sample identifier, assessed surfaces, lighting scene, date and record reference')
            if st.form_submit_button('Record sample assessment'):
                try:session.record_review(cid,scene,outcome,ref);st.rerun()
                except ValueError as exc:st.error(str(exc))
        if session.reviews:st.dataframe(session.reviews,hide_index=True)
        if st.button('Clear sample records'):session.clear_reviews();st.rerun()
    left,right=st.columns(2)
    left.download_button('Export complete reasoning · JSON',report_json(r),'colour-reasoning.json','application/json',width='stretch')
    right.download_button('Export complete reasoning · HTML',report_html(r),'colour-reasoning.html','text/html',width='stretch')


def knowledge():
    page_header('The knowledge behind the colour.','Explore the original sources, authored CLIPS productions and the boundaries of this prototype.','Knowledge explorer')
    coverage=read('coverage_register.json');mapping=read('executable_rule_map.json')
    values=[('Fully implemented families',sum(c['status']=='fully_implemented' for c in coverage)),('Partially implemented',sum(c['status']=='partially_implemented' for c in coverage)),('Advisory only',sum(c['status']=='advisory_only' for c in coverage)),('Not implemented',sum(c['status']=='not_implemented' for c in coverage))]
    for col,(label,count) in zip(st.columns(4),values):col.metric(label,count)
    st.caption(f'{len(mapping)} executable application productions are not 346 implemented source records. Source text remains read-only evidence; linked branches may be partial or advisory. No professional validation claimed.')
    options=['Source books','Rule families & coverage','CLIPS production rules','Conflict-resolution policies','Palettes','Mood profiles','Regional profiles']
    section=st.selectbox('Explore',options,key='library_section')
    search=st.text_input('Search this collection',placeholder='Title, identifier, category or source text',key='library-query').strip().lower()
    matches=lambda record:search in json.dumps(record,ensure_ascii=False).lower()
    if section=='Source books':
        books={key:value for key,value in read('source_index.json').items() if matches({'id':key,**value})}
        st.caption(f'{len(books)} matching sources')
        if books:
            key=st.selectbox('Source',list(books));st.markdown(books[key]['intro']);st.caption(books[key]['status'])
            st.caption('Original acquisition records are preserved under knowledge/source_records/. References and independent source-page review retain their original qualifications.')
    elif section=='Rule families & coverage':
        families=read('master_rules.json');by_id={c['id']:c for c in coverage}
        left,right=st.columns(2)
        category=left.selectbox('Knowledge category',['All']+sorted({f['module'] for f in families}))
        state=right.selectbox('Implementation status',['All','partially_implemented','advisory_only','not_implemented'],format_func=human)
        rows=[f for f in families if matches(f) and (category=='All' or f['module']==category) and (state=='All' or by_id[f['id']]['status']==state)]
        st.caption(f'{len(rows)} matching families. “Not implemented” families are deferred; partial families can also contain deferred branches.')
        if rows:
            selected=st.selectbox('Rule family',range(len(rows)),format_func=lambda i:rows[i]['id']+' · '+rows[i]['title'])
            family=rows[selected];c=by_id[family['id']]
            st.subheader(family['title']);html(badge(human(c['status'])));st.write(c['reason'])
            st.caption('Productions: '+(', '.join(c['rules']) or 'None'))
            st.caption('Executable test / workflow mappings: '+(', '.join(c['tests']) or 'None'))
            branch_map={b['id']:b for b in read('branch_coverage_register.json')}
            for branch in family['branches']:
                with st.container(border=True):
                    st.markdown(f"**{branch['id']}** · {human(branch_map[branch['id']]['status'])}")
                    st.write('Condition: '+branch['condition']);st.write('Source action: '+branch['action'])
                    st.caption(f"{branch['source']} · source reference {branch['reference']} · validation pending")
    elif section=='CLIPS production rules':
        module=st.selectbox('Production module',['All']+sorted({m['module'] for m in mapping.values()}))
        names=[n for n,m in mapping.items() if matches({'name':n,**m}) and (module=='All' or m['module']==module)]
        st.caption(f'{len(names)} matching executable productions. Executability does not establish complete source-family coverage.')
        if names:
            name=st.selectbox('Production',names);st.code(production_text(name),language='clips');show_provenance(name)
            st.caption('Tests: '+', '.join(mapping[name]['tests']))
    elif section=='Conflict-resolution policies':
        policies=[p for p in read('conflict_policies.json') if matches(p)]
        for policy in policies:
            with st.expander(policy['id']+' · '+policy['title']):
                st.write(policy['resolution']);st.caption(policy['origin']);st.caption(policy['status'])
                st.caption('Mapped productions: '+', '.join(n for n,m in mapping.items() if policy['id'] in m['policies']))
    elif section=='Palettes':
        palettes=[p for p in read('palette_library.json')['palettes'] if matches(p)]
        st.caption(f'{len(palettes)} matching original catalogue palettes · scan-derived colours, not calibrated paint specifications or recommendations')
        pages=max(1,(len(palettes)+11)//12)
        page=st.selectbox('Catalogue page',range(1,pages+1))
        for offset in range((page-1)*12,min(page*12,len(palettes)),3):
            for col,p in zip(st.columns(3),palettes[offset:min(offset+3,page*12)]):
                with col,st.container(border=True):
                    st.markdown(f"**Wada · {p['source_palette']:03d}**")
                    html(swatches({f'Swatch {i+1}':value for i,value in enumerate(p['colors'])}))
                    st.caption(f"{p['id']} · PDF p. {p['pdf_page']}")
    elif section=='Mood profiles':
        for mood in [m for m in read('mood_profiles.json') if matches(m)]:
            with st.expander(mood['mood']+' · '+mood['id']):
                st.write(mood['candidate_hues']);st.write(mood['composition']);st.write(mood['proposed_application']);st.caption('Source B05 · PDF pp. '+mood['pdf_pages']+' · associations, not guaranteed responses')
    else:
        for profile in [p for p in read('regional_theme_profiles.json') if matches(p)]:
            with st.container(border=True):st.json(profile)
