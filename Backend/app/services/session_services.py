from db.sessions import *
from prompts.function_definitions import generate_summary_prompt
from db.users import *
from .inference import run_openai_inference
from pydantic import BaseModel
from typing import List
from models.session_summary import SessionSummary
import json

def create_session(user_id):
    """
    Creates a new session for the user and returns session id of the created session
    """
    session_dict = {
        "user_id":user_id,
    }
    save_session(session_data= session_dict)
    return get_latest_session(user_id)

def get_recent_therapy_mode(user_id):
    session = get_latest_session_by_user(user_id)
    if session and "therapy_mode" in session:
        return session["therapy_mode"]
    return None

def get_session_details(session_id):
    # Convert string to ObjectId if needed
    if isinstance(session_id, str):
        try:
            session_id = ObjectId(session_id)
        except Exception:
            raise ValueError(f"Invalid session_id format: {session_id}")
    return get_session(session_id)


def get_latest_session(user_id):
    return get_latest_session_by_user(user_id)

def get_all_sessions(user_id):
    return get_sessions_by_user(user_id)

def update_session_details(session_id, therapy_mode=None, session_history=None, session_summary=None):
    """
    Updates the specified fields of a session
    """

    session = get_session(session_id)
    if not session:
        raise ValueError(f"No session found with id: {session_id}")
    
    if therapy_mode is None and session_history is None and session_summary is None:
        raise ValueError(f"Provide at least one field to be updated")
    
    if session_history:
        if not isinstance(session_history, list):
            raise ValueError("session_history must be a list.")
        
        for idx, message in enumerate(session_history):
            if not isinstance(message, dict):
                raise ValueError(f"session_history[{idx}] must be a dictionary.")
            if "role" not in message or "content" not in message:
                raise ValueError(f"session_history[{idx}] must contain 'role' and 'content' keys.")

    return update_session(
        session_id = session_id,
        therapy_mode = therapy_mode, 
        session_history=session_history, 
        session_summary=session_summary
        )

#method to summarize and store the session summary
async def generate_session_summary(session_id):
    # Normalize session_id
    if isinstance(session_id, str):
        try:
            session_id = ObjectId(session_id)
        except Exception:
            raise ValueError(f"Invalid session_id format: {session_id}")

    session = get_session(session_id)
    session_history = session.get("session_history", None)

    if session_history is None:
        raise AttributeError(f"No session history was found for session {session_id}")

    prompts = generate_summary_prompt(
        session_history=session_history
    )

    # prompts for summarizing
    messages = [
        {"role": "system", "content": prompts.get("system_prompt")},
        {"role": "user", "content": prompts.get("user_prompt")}
    ]

    response = await run_openai_inference(
        model="gpt-4o-mini",
        msg_history=messages,
        tools=None,
        response_format=SessionSummary
    )

    summary = response.choices[0].message.parsed

    update_session_details(
        session_id=session_id,
        session_summary=summary.stringify()
    )

    return summary.stringify()



if __name__ == "__main__":
    print(get_latest_session(user_id='689a3014eb4c0a92e22c95b5'))
