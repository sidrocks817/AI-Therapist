# app/api/chat.py

from fastapi import APIRouter, Body
from services.inference import run_openai_inference
from services.user_services import *
from services.session_services import *
from prompts.function_definitions import switch_to_therapy
from prompts.functions import switch_to_therapy_function
from prompts.function_definitions import switch_to_therapy
import json
from typing import Optional

from pydantic import BaseModel

class ChatResponse(BaseModel):
    message : str
    therapy_mode : Optional[str]

router = APIRouter()

# In-memory session (in prod, use Redis or DB)
# msg_history = []
# mode = "router"
# THERAPY_MODE = None

# Load router system prompt on app start
with open("C:\\Users\\Siddharth\\OneDrive\\Desktop\\Documents\\Therapist\\Backend\\app\\prompts\\router_system_prompt", encoding="utf-8") as f:
    router_prompt = f.read()



@router.post("/", response_model = ChatResponse)
async def chat(user_id : str, prompt: str = Body(..., embed=True)):
    # global msg_history, mode, THERAPY_MODE
    user = get_user_by_id(user_id=user_id)
    session = get_latest_session(user_id=user_id)
    user_sessions = get_sessions_by_user(user_id)
    if not session:
        session_id = create_session(user_id)
        mode = "router"
        therapy_mode = None
        msg_history = [{"role": "system", "content": router_prompt}]
    else:
        therapy_mode = session.get("therapy_mode",None)
        mode = "router" if therapy_mode is None else "therapy"
        session_id = session["_id"]
        if mode  == "router":
            msg_history = list(session.get("session_history", [{"role": "system", "content": router_prompt}]))
        else:
            client_history = "\n\n".join([ses.get("session_summary",'') for ses in user_sessions])
            system_prompt = switch_to_therapy(
                therapy=therapy_mode,
                client_name=user["personal_details"]["Name"],
                session_notes=user["screening_notes"],
                client_history = client_history,
                reasoning=None,
                personal_details = user["personal_details"]
            )
            msg_history.append({"role":"system", "content":system_prompt})

    msg_history.append({"role": "user", "content": prompt})

    if mode == "router":
        #running in router mode
        response = await run_openai_inference(
            model = "gpt-4o-mini",
            msg_history= msg_history, 
            tools = [{
                "type":"function", 
                "function" : switch_to_therapy_function
            }]
        )
    else:
        #running in therapy mode
        print(msg_history)
        response = await run_openai_inference(
            model = "gpt-4o-mini",
            msg_history= msg_history
        )
    
    msg = response.choices[0].message

    # print("\n====== DEBUG ======")
    # print(f"msg.content: {msg.content}")
    # print(f"msg.tool_calls: {msg.tool_calls}")
    # print(f"msg.role: {msg.role}")
    # print("===================\n")


    # Handle function call
    if msg.tool_calls and msg.tool_calls[0].function.name == "switch_to_therapy":
        mode = "therapy"
        args = json.loads(msg.tool_calls[0].function.arguments)
        print("Switching to therapy:", args["therapy"])

        new_system_prompt = switch_to_therapy(
            therapy=args.get("therapy"),
            client_name=args.get("client_name"),
            session_notes=args.get("session_notes"),
            reasoning=args.get("reasoning"),
            personal_details=args.get("personal_details")
        )
        system_prompt_idx = None
        for idx, msg in enumerate(msg_history):
            if msg["role"] == "system":
                system_prompt_idx = idx
                break
        if system_prompt_idx is not None:
            msg_history.pop(system_prompt_idx)
        msg_history.insert(0, { 
            "role" : "system",
            "content" : new_system_prompt
        })
        therapy_mode = args['therapy']
        print(session_id)
        update_session(
            session_id=session_id, 
            therapy_mode=therapy_mode,
            session_history=msg_history
        )
        update_user(
            user_id=user_id,
            personal_details=args.get("personal_details"),
            screening_notes = args.get("session_notes"),
        )
        return {"message": f"Switched to {args['therapy']} therapy mode.", "therapy_mode" : therapy_mode}

    # Regular LLM message
    content = msg.content
    msg_history.append({"role": "assistant", "content": content})

    update_session(session_id = session_id, session_history=msg_history)
    

    return {"message": content, "therapy_mode" : therapy_mode}

