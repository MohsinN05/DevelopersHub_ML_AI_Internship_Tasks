"""
gui.py
------
Streamlit GUI for HealthPal chatbot.
Run with:  streamlit run gui.py
"""

import streamlit as st
from chatbot import HealthChatbot
from config import MODEL_ID, APP_VERSION

# ── Page Config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="HealthPal",
    page_icon="🩺",
    layout="centered"
)

# ── Simple CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    .disclaimer {
        background: #fff8e1;
        border-left: 4px solid #f9a825;
        padding: 10px 14px;
        border-radius: 4px;
        font-size: 13px;
        color: #5d4037;
        margin-bottom: 16px;
    }
</style>
""", unsafe_allow_html=True)

# ── Init Session State ────────────────────────────────────────────────────────
# InferenceClient is lightweight — no model download, initialises instantly
if "bot" not in st.session_state:
    st.session_state.bot = HealthChatbot()

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "👋 Hello! I'm **HealthPal**, your general health information assistant.\n\n"
                "Ask me about symptoms, conditions, medications, or healthy habits. "
                "I'm here for *general education* — always see a doctor for personal advice!"
            )
        }
    ]

# ── Header ────────────────────────────────────────────────────────────────────
st.title("🩺 HealthPal")
st.caption(f"General Health Information Assistant · Powered by {MODEL_ID} via 🤗 InferenceClient")

# Disclaimer
st.markdown("""
<div class="disclaimer">
⚠️ <strong>Educational use only.</strong>
This chatbot does not provide diagnoses or prescriptions.
Always consult a qualified healthcare professional for personal medical advice.
</div>
""", unsafe_allow_html=True)

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.header("⚙️ Settings")

    st.markdown("**Model**")
    st.code(MODEL_ID, language=None)
    st.caption("Hosted on 🤗 HuggingFace · via InferenceClient")

    st.divider()

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = [st.session_state.messages[0]]
        st.session_state.bot.reset()
        st.rerun()

    st.divider()

    st.markdown("**💡 Example Questions**")
    examples = [
        "What causes a sore throat?",
        "Is paracetamol safe for children?",
        "How do I manage a fever at home?",
        "What are signs of dehydration?",
        "How does high blood pressure affect the body?",
        "What foods boost immunity?",
    ]
    for q in examples:
        if st.button(q, use_container_width=True, key=q):
            st.session_state["prefill"] = q
            st.rerun()

    st.divider()
    st.markdown(
        "<div style='font-size:12px;color:#aaa;text-align:center'>"
        f"🛡️ Two-layer safety filter active<br>v{APP_VERSION}</div>",
        unsafe_allow_html=True
    )

# ── Chat History ──────────────────────────────────────────────────────────────
for msg in st.session_state.messages:
    with st.chat_message(msg["role"], avatar="🩺" if msg["role"] == "assistant" else "🧑"):
        st.markdown(msg["content"])

# ── Input ─────────────────────────────────────────────────────────────────────
prefill = st.session_state.pop("prefill", "")
user_input = st.chat_input("Ask a health question…") or prefill

if user_input:
    # Show user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user", avatar="🧑"):
        st.markdown(user_input)

    # Get and show response
    with st.chat_message("assistant", avatar="🩺"):
        with st.spinner("Thinking…"):
            response = st.session_state.bot.chat(user_input)
        st.markdown(response)

    st.session_state.messages.append({"role": "assistant", "content": response})