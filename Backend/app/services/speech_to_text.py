from openai import OpenAI
import os
from config import OPENAI_API_KEY
import tempfile
import shutil

async def transcribe(audio_file) -> str:
    client = OpenAI(api_key = OPENAI_API_KEY)
    # Save uploaded file to a temp file
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as temp_file:
        with audio_file.file as uploaded_file:
            shutil.copyfileobj(uploaded_file, temp_file)
            temp_path = temp_file.name

    print("Backend temp file created at:", temp_path)
    # OpenAI Whisper API call
    with open(temp_path, "rb") as audio:
        transcript = client.audio.transcriptions.create(
        model="whisper-1", 
        file=audio
)


    return transcript.text
