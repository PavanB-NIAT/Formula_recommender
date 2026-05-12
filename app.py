
# app.py
# ═══════════════════════════════════════════════════
#   COGNITIVE GUARDIAN — Main Application Entry Point
#   Powered by Groq (Ultra-Fast LPU Inference)
# ═══════════════════════════════════════════════════

import streamlit as st
import time
from logic.guardian_brain import GuardianBrain

# ── PAGE CONFIGURATION ───────────────────────────────────────────────
st.set_page_config(
    page_title="Cognitive Guardian",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── LOAD CUSTOM CSS (ChatGPT Dark Theme) ────────────────────────────
def load_css(filepath: str):
    try:
        with open(filepath, encoding="utf-8") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        pass  # Graceful fallback — app still works without CSS

load_css("assets/chatgpt.css")

# ── SESSION STATE INITIALIZATION ────────────────────────────────────
if "messages"     not in st.session_state:
    st.session_state.messages     = []
if "user_profile" not in st.session_state:
    st.session_state.user_profile = None   # None → triggers the onboarding popup
if "guardian"     not in st.session_state:
    st.session_state.guardian     = GuardianBrain()

# ════════════════════════════════════════════════════════════════════
#   SIDEBAR  (ChatGPT-style left panel)
# ════════════════════════════════════════════════════════════════════
with st.sidebar:

    # New Chat button
    if st.button("➕  New chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)

    # Demo history placeholders
    st.caption("Today")
    st.markdown("🔢 Math Homework Help")
    st.markdown("🐍 Python Decorators")
    st.caption("Yesterday")
    st.markdown("🌌 Solar System Facts")
    st.markdown("⚗️ Photosynthesis Explained")

    st.markdown("---")

    # Profile card (shown after onboarding)
    if st.session_state.user_profile:
        p = st.session_state.user_profile
        initial = p["name"][0].upper()

        st.markdown(f"""
            <div style="
                background:#2a2b32;
                border:1px solid #565869;
                padding:12px 14px;
                border-radius:8px;
                display:flex;
                align-items:center;
                gap:12px;
                margin-bottom:12px;
            ">
                <div style="
                    background:#10a37f;
                    color:white;
                    width:34px; height:34px;
                    border-radius:6px;
                    display:flex;
                    justify-content:center;
                    align-items:center;
                    font-weight:700;
                    font-size:1rem;
                    flex-shrink:0;
                ">{initial}</div>
                <div style="line-height:1.3;">
                    <div style="color:#ececf1;font-weight:600;font-size:0.9rem;">{p["name"]}</div>
                    <div style="color:#8e8ea0;font-size:0.75rem;">{p["role"]} · {p["style"]}</div>
                </div>
            </div>
        """, unsafe_allow_html=True)

        if st.button("🔄  Switch Profile", use_container_width=True):
            st.session_state.user_profile = None
            st.session_state.messages     = []
            st.rerun()

    # Footer info
    st.markdown("<br>", unsafe_allow_html=True)
    st.caption("Cognitive Guardian v2.0")
    st.caption("Powered by Groq · LLaMA 3")

# ════════════════════════════════════════════════════════════════════
#   ONBOARDING POPUP  (shown on first load / after profile reset)
# ════════════════════════════════════════════════════════════════════
if st.session_state.user_profile is None:

    # Centre the form using 3 columns
    _, col, _ = st.columns([1, 2, 1])

    with col:
        st.markdown("<br><br>", unsafe_allow_html=True)

        st.markdown("""
            <div style="text-align:center; margin-bottom:24px;">
                <div style="
                    background:#444654;
                    display:inline-block;
                    padding:14px 20px;
                    border-radius:14px;
                    font-size:2.2rem;
                    margin-bottom:12px;
                ">🧠</div>
                <h2 style="margin:0;color:#ececf1;">Cognitive Guardian</h2>
                <p style="color:#8e8ea0;margin-top:4px;">
                    Tell us a bit about yourself so I can adapt to you.
                </p>
            </div>
        """, unsafe_allow_html=True)

        with st.form("onboarding_form"):
            name  = st.text_input("Your Name", placeholder="e.g. Alex")

            role  = st.selectbox("I am a…", [
                "Student",
                "Child (Explorer)",
                "Developer",
                "Professional",
                "Curious Learner",
            ])

            style = st.selectbox("How do I learn best?", [
                "Visual  (Metaphors & Imagination)",
                "Logical (Step-by-Step)",
                "Direct  (Concise & Fast)",
            ])

            submitted = st.form_submit_button("🚀  Enter Guardian OS", use_container_width=True)

            if submitted:
                if not name.strip():
                    st.warning("Please enter your name to continue.")
                else:
                    # Derive a sensible default age from role
                    age = 10 if "Child" in role else 25

                    st.session_state.user_profile = {
                        "name" : name.strip(),
                        "role" : role,
                        "style": style.split("(")[0].strip(),   # e.g. "Visual"
                        "age"  : age,
                    }
                    st.rerun()

    st.stop()   # ← Nothing below renders until profile is set

# ════════════════════════════════════════════════════════════════════
#   MAIN CHAT INTERFACE
# ════════════════════════════════════════════════════════════════════

# Empty-state greeting (shown before first message)
if not st.session_state.messages:
    p = st.session_state.user_profile
    st.markdown(f"""
        <div style="
            display:flex;
            flex-direction:column;
            align-items:center;
            justify-content:center;
            height:40vh;
            text-align:center;
            gap:16px;
        ">
            <div style="
                background:#444654;
                padding:16px 22px;
                border-radius:16px;
                font-size:2.8rem;
            ">🧠</div>
            <h1 style="margin:0;font-size:1.8rem;color:#ececf1;">
                Hello, {p["name"]}!
            </h1>
            <p style="color:#8e8ea0;font-size:1rem;max-width:420px;">
                I'm your Cognitive Guardian. I'll guide you to discover answers —
                not just give them. Ask me anything you're curious about!
            </p>
        </div>
    """, unsafe_allow_html=True)

# ── RENDER CHAT HISTORY ──────────────────────────────────────────────
for msg in st.session_state.messages:
    avatar = "🦖" if msg["role"] == "user" else "🧠"
    with st.chat_message(msg["role"], avatar=avatar):
        st.markdown(msg["content"])

# ── CHAT INPUT & RESPONSE LOGIC ──────────────────────────────────────
if prompt := st.chat_input("Message Cognitive Guardian…"):

    # 1. Show user message immediately
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user", avatar="🦖"):
        st.markdown(prompt)

    # 2. Generate and stream the Guardian response
    with st.chat_message("assistant", avatar="🧠"):
        placeholder   = st.empty()
        full_response = ""

        p = st.session_state.user_profile

        # Call the Guardian Brain
        with st.spinner("🧠 Thinking…"):
            response_text = st.session_state.guardian.generate_response(
                user_input = prompt,
                history    = st.session_state.messages,
                age        = p["age"],
                role       = p["role"],
                style      = p["style"],
            )

        # Typing animation (word by word)
        for word in response_text.split(" "):
            full_response += word + " "
            placeholder.markdown(full_response + "▌")
            time.sleep(0.03)

        # Final render (removes the cursor)
        placeholder.markdown(full_response.strip())

    # 3. Save assistant message to history
    st.session_state.messages.append({
        "role"   : "assistant",
        "content": full_response.strip(),
    })
