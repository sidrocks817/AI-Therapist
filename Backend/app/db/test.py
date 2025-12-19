from users import *
from sessions import *



user_id = "689a3014eb4c0a92e22c95b5"

# save_session(
#     {
#         "user_id":user_id
#     }
# )

# print(get_latest_session_by_user(user_id))
# print("Update status : ", bool)

# print("Updated user:", get_user_by_id(uid))

session_id = "689a3205186354028028ec81"

bool  = update_session(
    session_id= session_id, 
    therapy_mode="CBT",
    session_history=[
        {"role" : "user", "content" : "i AM feeling depressed"},
        {"role" : "assistant", "content" : "I understand, let's talk about it."}
    ],
    session_summary="The user is feeling depressed and needs support."
)

print("update status:", bool)

latest = get_latest_session_by_user(user_id)

print("Latest session : ", latest)

sessions = get_sessions_by_user(user_id)

print("All sessions for user : ", sessions)