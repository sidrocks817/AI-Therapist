from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
from services.session_services import create_session as create_session_service
from services.session_services import get_session_details, generate_session_summary, get_all_sessions
from services.user_services import get_user_details

router = APIRouter()

#request schemas
class CreateSessionRequest(BaseModel):
    user_id: str

class FinalizeSessionRequest(BaseModel):
    session_id: str

#end point to creare new session
@router.post("/create")
def create_session(req: CreateSessionRequest):
    created_session = create_session_service(req.user_id)
    created_session["_id"] = str(created_session["_id"])
    return {
        "status": "success",
        "message": "Session created successfully",
        "session": created_session
    }

#end point to summarize the entire session
@router.post("/finalize")
async def finalize_session(req: FinalizeSessionRequest):
    session = get_session_details(req.session_id)

    if not session:
        raise HTTPException(status_code=404, detail="Session not found")

    summary = await generate_session_summary(req.session_id)

    return {
        "status": "success",
        "message": "Session finalized successfully",
        "summary": summary
    }

@router.post("/user_sessions")
def get_user_sessions(req : CreateSessionRequest):
    if get_user_details(req.user_id) is None:
        raise HTTPException(status_code=404, detail="User not found")
    
    user_sessions = get_all_sessions(req.user_id)

    for ses in user_sessions:
        #every document in mongo db will have this _id attribute
        ses["_id"] = str(ses["_id"])


    return {"sessions" :user_sessions}  
