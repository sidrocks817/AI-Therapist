import bcrypt
from db.users import create_user, get_user_by_name, get_user_by_id, update_user

def create_new_user(
        user_name : str, 
        password : str,
):
    existing_user = get_user_by_name(user_name)
    if existing_user:
        raise ValueError(f"User with username '{user_name}' already exists.")
    
    hashed_pw = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

    print("hashed password is - ",hashed_pw)

    return create_user( 
        user_name= user_name, 
        password = hashed_pw
    )

def authenticate_user(user_name : str, password : str) -> tuple[bool, str]:
    user  = get_user_by_name(user_name)

    if not user:
        return (False, "User not found")
    
    print("Stored password:", user["password"])
    print("Type:", type(user["password"]))


    if bcrypt.checkpw(password.encode('utf-8'), user["password"]) == False:
        return (False, "Incorrect Password")
    
    return (True, f"Authentication successful for user with id : {str(user['_id'])}")

def get_user_details(user_id = None, user_name = None):
    if user_id:
        user = get_user_by_id(user_id)
    elif user_name:
        user = get_user_by_name(user_name)
    else:
        raise ValueError("Either user_id or user_name must be provided")
    return user

def update_user_details(user_id, personal_details=None, screening_notes=None):

    user = get_user_by_id(user_id)
    if not user:
        raise ValueError(f"No user found with id: {user_id}")

   
    if personal_details is None and screening_notes is None:
        raise ValueError("Provide at least one field to be updated")

    # Call data access function to actually update the user
    updated = update_user(user_id, personal_details, screening_notes)
    return updated
    
