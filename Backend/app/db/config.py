import os
from dotenv import load_dotenv

load_dotenv('C:\\Users\\Siddharth\\OneDrive\\Desktop\\Documents\\Therapist\\Backend\\key.env')  # Loads variables from .env into environment
MONGODB_USERNAME = 'siddharth817'
MONGODB_PASSWORD = os.getenv("MONGODB_PASSWORD")

MONGODB_URL = f"mongodb+srv://{MONGODB_USERNAME}:{MONGODB_PASSWORD}@cluster0.xenpaeg.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
