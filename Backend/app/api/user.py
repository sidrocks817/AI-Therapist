from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from services.user_services import authenticate_user, create_new_user, get_user_details
from services.session_services import create_session

router = APIRouter()

class LoginRequest(BaseModel):
    username: str
    password: str



@router.post("/login")
async def login(request: LoginRequest):
    """
    Calls the service layer method to validate user name or password
    """
    is_valid, message = authenticate_user(request.username, request.password)
    if not is_valid:
        raise HTTPException(status_code=401, detail=message)
    
    user = get_user_details(user_name=request.username)
    user_id = str(user["_id"])  

    return {"message": message, "username": request.username, "user_id" : user_id}


@router.post("/create")
async def create(user : LoginRequest):
    try:
        created_user_id = create_new_user(
            user_name=user.username,
            password=user.password
        )

        session_id = create_session(created_user_id)

        return {"user_id" : created_user_id, "session_id" : session_id,  "message"  : f"User with user name {user.username} successfully created and session has been initialized"}
    except ValueError as e:
        raise HTTPException(status_code = 400, detail = str(e)) #bad request
    

    


