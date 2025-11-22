
import streamlit as st

# ====== PERSONAL ANSWERS (embedded) ======
PERSONAL_ANSWERS = {
    "life_story": """My life story is shaped by small moments that taught me big lessons. I grew up learning to handle responsibilities early, which made me more mature and understanding than my age. I’ve faced setbacks, but each one pushed me to grow stronger and believe in myself. My journey is still in progress, but every chapter reflects resilience, kindness, and a quiet determination to build a better version of myself.""",
    "superpower": "My #1 superpower is my ability to adapt quickly and learn anything I set my mind to.",
    "grow_areas": "1) Enhancing my technical skills and hands-on experience.\n2) Becoming better at communication and teamwork.\n3) Developing stronger problem-solving and leadership abilities.",
    "misconception": "Coworkers sometimes assume I’m introverted because I observe more than I speak, but the truth is I like to understand things fully before sharing my ideas.",
    "push_limits": "I push my limits by taking small but intentional steps toward things I once avoided. Each small win reminds me that I’m capable of more than I think."
}

def generate_reply(text: str) -> str:
    t = text.lower()
    if any(k in t for k in ['life', 'story', 'background']):
        return PERSONAL_ANSWERS['life_story']
    if any(k in t for k in ['superpower', 'super power', 'strength']):
        return PERSONAL_ANSWERS['superpower']
    if any(k in t for k in ['grow', 'areas', 'improve', 'top 3']):
        return PERSONAL_ANSWERS['grow_areas']
    if any(k in t for k in ['misconception', 'cowork', 'coworker', 'assume', 'introvert']):
        return PERSONAL_ANSWERS['misconception']
    if any(k in t for k in ['push', 'boundary', 'limit', 'limits', 'challenge yourself']):
        return PERSONAL_ANSWERS['push_limits']
    return "I don't have an exact pre-written answer for that phrasing. Try asking one of the example questions from the sidebar."

# ====== Streamlit UI ======
st.set_page_config(page_title='100x — Textbot (Stage 1 demo)', layout='centered')

st.title('100x — Textbot (Stage 1 demo)')
st.write('This app simulates the Stage 1 voicebot but uses text input (so it works reliably in Streamlit Cloud). Type a question below and the bot will reply using your personal answers. No API keys required.')

with st.sidebar:
    st.header('Sample questions')
    st.markdown('''
- What should we know about your life story in a few sentences?
- What's your #1 superpower?
- What are the top 3 areas you'd like to grow in?
- What misconception do coworkers have about you?
- How do you push your boundaries and limits?
''')
    st.markdown('---')
    st.header('Notes')
    st.write('This is a static demo for Stage 1 — responses are embedded and the app uses simple keyword matching to return the appropriate pre-written answer.')

q = st.text_input('Ask a question (try one of the sample prompts above):')
if st.button('Send'):
    if not q.strip():
        st.warning('Please type a question first.')
    else:
        reply = generate_reply(q)
        st.subheader('Bot reply:')
        st.write(reply)
        # show history in session state
        history = st.session_state.get('history', [])
        history.insert(0, ('You: ' + q, 'Bot: ' + reply))
        st.session_state['history'] = history

if 'history' in st.session_state and st.session_state['history']:
    st.markdown('---')
    st.subheader('Conversation history (latest first)')
    for u, b in st.session_state['history']:
        st.markdown(f'**{u}**  
{b}')
