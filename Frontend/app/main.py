import streamlit as st
import requests
from chat_ui import display_chat
from audio import play_tts, transcribe_audio
from helper import hash_audio
from login import signup, login
from sessions import create_new_session, get_user_sessions, finalize_session
st.set_page_config(page_title="AI Voice Therapist")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "previous_audio_hash" not in st.session_state:
    st.session_state.previous_audio_hash = None
if "active_session_id" not in st.session_state:
    st.session_state.active_session_id = None


st.title("🧠 AI Voice Therapist")
st.markdown("Chat Or 🎙️ record your voice")

if "auth_user" not in st.session_state:
    st.session_state.auth_user = None

# Authentication Gate
if st.session_state.auth_user is None:
    st.title("🔐 Welcome to AI Voice Therapist")

    # Tabs for login and signup
    tab1, tab2 = st.tabs(["Login", "Sign Up"])

    with tab1:
        login_data = login()
        if login_data:
            st.session_state.auth_user = login_data.get("user_id")

    with tab2:
        signup_data = signup()
        if signup_data:
            st.session_state.auth_user = signup_data.get("user_id")

    st.stop()

#----------------------------------------------------------------------------------------------------------------

#SESSION MANAGEMENT

user_id = st.session_state.auth_user
st.sidebar.header("🗂️ Session Management")

# Fetch sessions and get the selected session object
# print(st.session_state.auth_user)
selected_session = get_user_sessions(user_id)

# If user picked a session from sidebar, use its id & load history
if selected_session:
    sid = selected_session.get("_id") or selected_session.get("id")
    if sid != st.session_state.get("active_session_id"):
        st.session_state.active_session_id = sid
        # Load session_history into chat_history (default to [])
        session_history = selected_session.get("session_history", []) or []
        st.session_state.chat_history = session_history

# Create new session
if st.sidebar.button("➕ Create New Session"):
    new_sess = create_new_session(user_id)
    if new_sess:
        # select new session and load its history
        new_id = new_sess.get("_id") or new_sess.get("id")
        st.session_state.active_session_id = new_id
        st.session_state.chat_history = new_sess.get("session_history", []) or []
        # rerun to refresh sidebar selectbox default
        st.rerun()

# Finalize session
if st.sidebar.button("✅ Finalize Session"):
    if st.session_state.get("active_session_id"):
        print("Active session : ", st.session_state.active_session_id)
        result = finalize_session(st.session_state.active_session_id)
        if result:
            # show summary in main area
            st.success(result.get("message", "Session finalized"))
            st.write("### 📝 Session Summary")
            st.json(result.get("summary", {}))
    else:
        st.sidebar.warning("Select a session first.")



#------------------------------------------------------------------------------------------------------------------


##AUDIO_INPUT

audio_data = st.audio_input("Record your message and wait for it to process")
if audio_data and hash_audio(audio_data) != st.session_state.previous_audio_hash:
    st.session_state.previous_audio_hash = hash_audio(audio_data)
    transcript = transcribe_audio(audio_data)
    if transcript is not None:
        st.session_state.chat_history.append({"role": "user", "content": transcript})
        response = requests.post("http://localhost:8000/chat?user_id={st.session_state.auth_user}", json={"prompt": transcript})
        if response.status_code == 200:
            result = response.json()
            reply = result["message"]
            therapy_mode = result["therapy_mode"] if result.get("therapy_mode") else "default" 

            # Save assistant's message and therapy mode
            st.session_state.chat_history.append({
                "role": "assistant",
                "content": reply,
                "therapy_mode": therapy_mode
            })


##TEXT INPUT
# Input text box
user_input = st.chat_input("Share your thoughts...")

if user_input:
    st.session_state.chat_history.append({"role": "user", "content": user_input})

    # Call /chat API
    response = requests.post(f"http://localhost:8000/chat?user_id={st.session_state.auth_user}", json=
                             {"prompt": user_input})
    if response.status_code == 200:
        result = response.json()
        reply = result["message"]
        therapy_mode = result["therapy_mode"] if result.get("therapy_mode") else "default" 

        # Save assistant's message and therapy mode
        st.session_state.chat_history.append({
            "role": "assistant",
            "content": reply,
            "therapy_mode": therapy_mode
        })

# Render conversation history
display_chat(st.session_state.chat_history)

# Play latest assistant response (if any)
if st.session_state.chat_history and st.session_state.chat_history[-1]["role"] == "assistant":
    if st.button("🔊 Play Therapist's Voice"):
        latest = st.session_state.chat_history[-1]
        # print(latest["content"], latest["therapy_mode"])
        play_tts(latest["content"], latest["therapy_mode"])

