from dotenv import load_dotenv
import os

load_dotenv('C:\\Users\\Siddharth\\OneDrive\\Desktop\\Documents\\Therapist\\Backend\\key.env')  # Loads variables from .env into environment

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
ELEVEN_LABS_API_KEY = os.getenv("ELEVEN_LABS_API_KEY")
