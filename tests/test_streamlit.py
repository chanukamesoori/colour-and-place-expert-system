from streamlit.testing.v1 import AppTest
from app.data import ROOT

def app():return AppTest.from_file(str(ROOT/'app.py'),default_timeout=45)
def click_label(at,label):
 return next(b for b in at.button if b.label==label).click().run()

def test_dashboard_start_skip_back_revise():
 at=app().run();assert not at.exception
 assert any('considered colour' in m.value for m in at.markdown)
 click_label(at,'Start New Consultation');assert not at.exception
 assert at.radio(key='page').value=='Room Analysis'
 next(s for s in at.selectbox if s.label=='Your answer').select('bathroom');click_label(at,'Save and continue');assert not at.exception
 assert at.session_state['consultation'].answers['room_type'].value=='bathroom'
 question=at.session_state['result']['next_question'];assert question in {'slip_suitability','moisture_suitability'}
 click_label(at,'Skip this question');assert at.session_state['consultation'].answers[question].status=='skipped'
 click_label(at,'Back');assert question not in at.session_state['consultation'].answers
 click_label(at,'Reset consultation');assert not at.session_state['consultation'].answers

def test_pages_and_validation():
 at=app().run();click_label(at,'Start New Consultation')
 click_label(at,'Save and continue');assert at.error
 next(s for s in at.selectbox if s.label=='Your answer').select('living_room');click_label(at,'Save and continue')
 from app.consultation import Consultation
 session=at.session_state['consultation'];session.answer('theme','tropical_natural');session.answer('daylight_level','low')
 for page in ['Colour Recommendations','Room Visualization','Expert Explanation','Knowledge Explorer']:
  at.radio(key='page').set_value(page).run();assert not at.exception,(page,at.exception)
 at.radio(key='page').set_value('Knowledge Explorer').run()
 next(s for s in at.selectbox if s.label=='Explore').select('Rule families & coverage').run();assert not at.exception
 next(s for s in at.selectbox if s.label=='Explore').select('Palettes').run();assert not at.exception

def test_physical_sample_form_records_explicit_evidence():
 at=app().run()
 session=at.session_state['consultation'];session.answer('room_type','living_room');session.answer('theme','contemporary')
 at.radio(key='page').set_value('Expert Explanation').run();assert not at.exception
 click_label(at,'Record sample assessment');assert at.error
 at.selectbox(key='review-candidate').select('GEN-001')
 at.selectbox(key='review-scene').select('day')
 at.selectbox(key='review-outcome').select('satisfied')
 at.text_area(key='review-reference').set_value('Synthetic AppTest evidence only, not a real sample review')
 click_label(at,'Record sample assessment');assert not at.exception
 records=at.session_state['consultation'].reviews
 assert len(records)==1 and records[0]['candidate']=='GEN-001' and records[0]['scene']=='day'
 result=at.session_state['result'];candidate=next(c for c in result['candidates'] if c['id']=='GEN-001')
 assert next(x for x in candidate['criteria'] if x['key']=='sample-review' and x['scene']=='day')['status']=='satisfied'
 assert next(x for x in candidate['criteria'] if x['key']=='sample-review' and x['scene']=='evening')['status']=='unknown'
 click_label(at,'Clear sample records');assert not at.session_state['consultation'].reviews


def test_reset_clears_unsubmitted_widget_answer():
 at=app().run();click_label(at,'Start New Consultation')
 next(s for s in at.selectbox if s.label=='Your answer').select('bathroom').run()
 click_label(at,'Reset consultation')
 assert next(s for s in at.selectbox if s.label=='Your answer').value is None
 assert not at.session_state['consultation'].answers


def test_visual_card_is_draft_until_committed():
 at=app().run();click_label(at,'Start New Consultation')
 click_label(at,'Bedroom')
 assert not at.session_state['consultation'].answers
 assert next(s for s in at.selectbox if s.label=='Your answer').value=='bedroom'
 click_label(at,'Save and continue')
 assert at.session_state['consultation'].answers['room_type'].value=='bedroom'
 assert not at.exception


def test_pending_evidence_ui_and_return_from_review():
 at=app().run();click_label(at,'Start New Consultation')
 click_label(at,'Bathroom');click_label(at,'Save and continue')
 question=at.session_state['result']['next_question']
 next(s for s in at.selectbox if s.label=='Evidence status').select('pending')
 click_label(at,'Save and continue');assert not at.exception
 answer=at.session_state['consultation'].answers[question]
 assert answer.status=='unknown' and answer.evidence_state=='pending'
 assert any(g['key']==question for g in at.session_state['result']['missing_inputs'])
 s=at.session_state['consultation'];s.answer('theme','contemporary');s.record_review('GEN-001','day','satisfied','Synthetic AppTest record')
 at.radio(key='page').set_value('Expert Explanation').run();assert not at.exception
 at.radio(key='page').set_value('Room Analysis').run();assert not at.exception
 assert len(s.reviews)==1


def test_dashboard_library_navigation_and_all_collections():
 at=app().run();click_label(at,'Explore the library');assert not at.exception
 assert at.radio(key='page').value=='Knowledge Explorer'
 for section in ['Source books','Rule families & coverage','CLIPS production rules','Conflict-resolution policies','Mood profiles','Regional profiles','Palettes']:
  next(s for s in at.selectbox if s.label=='Explore').select(section).run()
  assert not at.exception,(section,at.exception)
 at.text_input(key='library-query').set_value('no-such-source-zzzzz').run();assert not at.exception
