"""Colour & Place: Streamlit presentation over the existing offline CLIPS services."""
import json
import streamlit as st
from app.consultation import Consultation
from app.views import CSS
from app import ui_pages
from app.evidence import bundle_hashes

st.set_page_config(page_title='Colour & Place · Interior design studio',page_icon='◈',layout='wide',initial_sidebar_state='auto')
st.markdown(CSS,unsafe_allow_html=True)
if 'consultation' not in st.session_state:st.session_state.consultation=Consultation()
session=st.session_state.consultation
if not hasattr(session,'review_history'):
    session=Consultation.restore(dict(schema_version='1.1',consultation_id=session.identifier,answers=session.export(),reviews=session.__dict__.get('reviews',[])))
    st.session_state.consultation=session
if not hasattr(session,'material_evidence_history'):session.material_evidence_history=[]
if 'page' not in st.session_state:st.session_state.page='Dashboard'
if 'answer_epoch' not in st.session_state:st.session_state.answer_epoch=0
if 'result_cache' not in st.session_state:st.session_state.result_cache={}


def fresh_form():st.session_state.answer_epoch+=1

def navigate(page):st.session_state.next_page=page

def reset():
    session.reset();fresh_form();st.session_state.result_cache={}
    for key in ('edit_question','exploration_result','exploration_signature'):st.session_state.pop(key,None)

def start():reset();navigate('Room Analysis')

def result(full=True):
    signature=json.dumps([session.snapshot(),bundle_hashes()],sort_keys=True)
    mode='full' if full else 'questions'
    cached=st.session_state.result_cache.get(mode)
    if not cached or cached[0]!=signature:
        with st.spinner('Considering your room…' if full else 'Finding the next useful question…'):
            data=session.evaluate(**({} if full else {'candidates':[],'reviews':()}))
        st.session_state.result_cache[mode]=(signature,data)
    st.session_state.result=st.session_state.result_cache[mode][1]
    return st.session_state.result

def save_answer(key,value='unknown',status='known',provenance='user',reference='',evidence_state=''):
    session.answer(key,value,status,provenance,reference,evidence_state)
    fresh_form();st.session_state.pop('edit_question',None)

def restore_widget(location):
    upload=st.file_uploader('Open a saved consultation',type=['json'],key='restore-'+location)
    if upload and st.button('Restore consultation',key='restore-button-'+location):
        try:
            restored=Consultation.restore(json.loads(upload.getvalue()))
            st.session_state.consultation=restored;fresh_form();st.session_state.result_cache={}
            st.session_state.pop('edit_question',None);navigate('Room Analysis');st.rerun()
        except (ValueError,TypeError,KeyError) as exc:st.error(f'Could not restore: {exc}')

if 'next_page' in st.session_state:st.session_state.page=st.session_state.pop('next_page')

with st.sidebar:
    st.markdown('<div class="brand"><svg viewBox="0 0 34 40" aria-hidden="true"><path d="M3 36V17A14 14 0 0 1 31 17V36Z" fill="none" stroke="#365846" stroke-width="2"/><path d="M10 36V21A7 7 0 0 1 24 21V36" fill="#a76a4d"/><path d="M3 29H31" stroke="#365846"/></svg><div><strong>Colour &amp; Place</strong><small>THE INTERIOR COLOUR STUDIO</small></div></div>',unsafe_allow_html=True)
    st.caption('YOUR WORKSPACE')
    page=st.radio('Workspace',['Dashboard','Room Analysis','Colour Recommendations','Room Visualization','Expert Explanation','Knowledge Explorer','Knowledge Base Visualizer'],key='page',label_visibility='collapsed')
    st.divider()
    st.caption('CURRENT CONSULTATION')
    room=session.answers.get('room_type')
    st.write(room.value.replace('_',' ').title() if room and room.status=='known' else 'A space waiting to take shape')
    st.caption(f'{len(session.answers)} answers recorded · {len(session.reviews)} sample records')
    st.download_button('Save consultation',json.dumps(session.snapshot(),indent=2),'consultation.json','application/json',icon=':material/download:',width='stretch')
    with st.expander('Open or reset a consultation',icon=':material/folder_open:'):
        restore_widget('sidebar')
        if st.button('Reset consultation',icon=':material/restart_alt:',width='stretch'):reset();st.rerun()
    st.caption('Designed for Sri Lankan interiors. Runs locally with CLIPS; original knowledge sources stay traceable.')

if page=='Dashboard':ui_pages.dashboard(session,start,navigate,restore_widget)
elif page=='Room Analysis':ui_pages.analysis(session,result(False),save_answer,fresh_form,navigate)
elif page=='Colour Recommendations':ui_pages.recommendations(session,result(),navigate)
elif page=='Room Visualization':ui_pages.visualization(session,result())
elif page=='Expert Explanation':ui_pages.explanation(session,result())
elif page=='Knowledge Explorer':ui_pages.knowledge()
elif page=='Knowledge Base Visualizer':
    from app.knowledge_visualizer import page as visualizer_page
    visualizer_page(session)
