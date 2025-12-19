# sessions.py
import requests
import streamlit as st
from datetime import datetime

BASE_URL = "http://localhost:8000"

def _fmt_ts(ts_value):
    """Format ISO or epoch timestamps for display in sidebar."""
    if ts_value is None:
        return ""
    try:
        # ISO like "2024-01-01T12:00:00Z"
        return datetime.fromisoformat(str(ts_value).replace("Z", "+00:00")).strftime("%Y-%m-%d %H:%M")
    except Exception:
        pass
    try:
        # epoch seconds
        return datetime.fromtimestamp(float(ts_value)).strftime("%Y-%m-%d %H:%M")
    except Exception:
        return str(ts_value)

def get_user_sessions(user_id: str):
    """
    Fetch all sessions for a user and render them in the sidebar.
    Returns the selected session object (dict) or None.
    NOTE: hits POST /sessions/user_Sessions with {"user_id": user_id}
    """
    url = f"{BASE_URL}/session/user_sessions"   # using your specified endpoint name
    payload = {"user_id": user_id}

    try:
        resp = requests.post(url, json=payload, timeout=15)
        if resp.status_code == 404:
            st.sidebar.error(resp.json().get("detail", "User not found"))
            return None
        resp.raise_for_status()
        data = resp.json()
        sessions = data.get("sessions", [])

        # print(sessions)

        if not sessions:
            st.sidebar.info("No sessions found. Create a new one!")
            return None

        # Build list of (label, session) tuples
        options = []
        for s in sessions:
            sid = s.get("_id") or s.get("id") or "<unknown_id>"
            created_at = s.get("created_at")
            label = f"{_fmt_ts(created_at)} — {sid}" if created_at else str(sid)
            options.append((label, s))

        # Determine default selection if one exists in state
        active_id = st.session_state.get("active_session_id")
        default_index = 0
        if active_id:
            for idx, (_, sess) in enumerate(options):
                sid = sess.get("_id") or sess.get("id")
                if sid == active_id:
                    default_index = idx
                    break

        choice = st.sidebar.selectbox(
            "Select session",
            options=options,
            index=default_index if options else 0,
            format_func=lambda tup: tup[0]
        )
        # selectbox returns the tuple; return the session object
        selected_session = choice[1] if choice else None
        return selected_session

    except requests.exceptions.RequestException as e:
        st.sidebar.error(f"Failed to fetch sessions: {e}")
        return None


def create_new_session(user_id: str):
    """
    Create a new session.
    Calls POST /sessions/create with {"user_id": user_id}
    Returns the created session object or None.
    """
    url = f"{BASE_URL}/session/create"
    payload = {"user_id": user_id}

    try:
        resp = requests.post(url, json=payload, timeout=15)
        if resp.status_code == 404:
            st.sidebar.error(resp.json().get("detail", "User not found"))
            return None
        resp.raise_for_status()
        data = resp.json()
        st.sidebar.success(data.get("message", "Session created successfully"))
        session_obj = data.get("session")
        if not session_obj:
            st.sidebar.warning("Server created session but did not return a session object.")
            return None
        return session_obj
    except requests.exceptions.RequestException as e:
        st.sidebar.error(f"Failed to create session: {e}")
        return None


def finalize_session(session_id: str):
    """
    Finalize session and return backend response (includes summary).
    Calls POST /sessions/finalize with {"session_id": session_id}
    """
    url = f"{BASE_URL}/session/finalize"
    payload = {"session_id": session_id}

    try:
        resp = requests.post(url, json=payload, timeout=30)
        if resp.status_code == 404:
            st.sidebar.error(resp.json().get("detail", "Session not found"))
            return None
        resp.raise_for_status()
        data = resp.json()
        st.sidebar.success(data.get("message", "Session finalized successfully"))
        return data
    except requests.exceptions.RequestException as e:
        st.sidebar.error(f"Failed to finalize session: {e}")
        return None
