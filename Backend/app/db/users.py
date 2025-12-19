# users_dao.py
from pymongo import MongoClient
from bson.objectid import ObjectId
from .connection import db
import os


users_collection = db["users"]

def create_user(user_name, password):
    """
    Creates a new user with hashed password.
    """
    # Check if username already exists
    if users_collection.find_one({"user_name": user_name}):
        raise ValueError("Username already exists.")

    
    user_doc = {
        "user_name": user_name,
        "password": password, #Assume that password will be given in hashed form
        "session_notes": [],
        "personal_details": {}
    }

    result = users_collection.insert_one(user_doc)
    return str(result.inserted_id)

def get_user_by_name(user_name):
    """
    Fetch user document by username.
    """
    return users_collection.find_one({"user_name": user_name})

def get_user_by_id(user_id):
    """
    Fetch user document by Mongo ObjectId.
    """
    return users_collection.find_one({"_id": ObjectId(user_id)})

def update_user(user_id, personal_details=None, screening_notes=None):
    """
    Updates personal details and/or screening notes after initial screening.
    """
    update_fields = {}

    if personal_details:
        update_fields["personal_details"] = personal_details

    if screening_notes:
        update_fields["session_notes"] = screening_notes

    if not update_fields:
        raise ValueError("No update fields provided.")

    result = users_collection.update_one(
        {"_id": ObjectId(user_id)},
        {"$set": update_fields}
    )
    return result.modified_count > 0





