import streamlit as st
import time
from brain import generate_hypothesis, sovereign_translate

st.set_page_config(page_title="Veda-Synth", layout="wide")

st.title("🧬 Veda-Synth: Sovereign Discovery Agent")
st.markdown("### *Accelerating Indian Science through Autonomous Hypothesis Generation*")
st.divider()

col1, col2, col3 = st.columns(3)
with col1:
    d1 = st.selectbox("Source Domain", ["physics", "chemistry"])
with col2:
    d2 = st.selectbox("Target Domain", ["biology", "chemistry"])
with col3:
    st.write("")
    st.write("")
    run_btn = st.button("🚀 Synthesize Hypothesis")

if run_btn:
    with st.spinner("🧠 Connecting dots..."):
        time.sleep(1)
        hypothesis, doc_a, doc_b = generate_hypothesis(d1, d2)

        st.session_state['hyp'] = hypothesis
        st.session_state['doc_a'] = doc_a
        st.session_state['doc_b'] = doc_b

if 'hyp' in st.session_state:
    c1, mid, c2 = st.columns([1, 0.2, 1])
    with c1:
        # Check if doc_a is a dictionary (real data) or string (error message)
        if isinstance(st.session_state['doc_a'], dict):
            st.info(f"**Source:** {st.session_state['doc_a'].get('title', 'Unknown')}")
    with c2:
        if isinstance(st.session_state['doc_b'], dict):
            st.warning(f"**Target:** {st.session_state['doc_b'].get('title', 'Unknown')}")

    st.success(f"**Generated Hypothesis:**\n\n{st.session_state['hyp']}")

    st.divider()
    if st.button("Translate to Hindi"):
        h_text, audio_path = sovereign_translate(st.session_state['hyp'])
        st.text_area("Hindi Output", h_text)
        if audio_path:
            st.audio(audio_path)