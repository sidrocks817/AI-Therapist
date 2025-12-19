from .connection import db
from datetime import datetime


sessions_collection = db["sessions"]
def save_session(session_data: dict):
    session_data["created_at"] = datetime.now()
    session_data["updated_at"] = datetime.now()
    # session_data["session_id"] = session_data.get("session_id", str(datetime.now().timestamp()))
    return sessions_collection.insert_one(session_data)

def get_session(session_id: str):
    return sessions_collection.find_one({"_id": session_id})

def update_session(session_id, therapy_mode=None, session_history=None, session_summary=None):
    update_fields = {}
    
    if therapy_mode is not None:
        update_fields["therapy_mode"] = therapy_mode
    if session_history is not None:
        update_fields["session_history"] = session_history
    if session_summary is not None:
        update_fields["session_summary"] = session_summary
    
    update_fields["updated_at"] = datetime.now()


    result = sessions_collection.update_one(
        {"_id": session_id},
        {"$set": update_fields}
    )

    return result.modified_count > 0  # Returns True if updated


def get_sessions_by_user(user_id):
    sessions = list(sessions_collection.find({"user_id": user_id}))
    return sessions

def get_latest_session_by_user(user_id):
    session = sessions_collection.find_one({"user_id": user_id},
        sort=[("created_at", -1)]
    )
    return session




    
