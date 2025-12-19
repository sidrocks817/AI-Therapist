from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs
from elevenlabs.core.api_error import ApiError
from services.errors import QuotaLimitError
import os
from config import ELEVEN_LABS_API_KEY
from enum import Enum
from io import BytesIO

class Voice(str, Enum):
    '''
    Voices available for the therapist in ElevenLabs
    '''
    DREW = "MpZY6e8MW2zHVi4Vtxrn"
    MAYA = "tJ2B69tloiOhZn8Gk9Lp"
    JUNEAU = "SMfKQBd8dMBJVxRyV2OV"
    ARIA = "9BWtsMINqrJLrRacOk9x"
    DEFAULT = "UgBBYS2sOqTuMpoF3BR0"

voice_mapping = {
    "CBT" : Voice.DREW,
    "mindfulness": Voice.MAYA,
    "psychodynamic therapy" : Voice.JUNEAU,
    "sfbt" : Voice.ARIA,
}

async def get_elevenlabs_audio_bytes(text: str, therapy_mode : str) -> bytes:
    client = ElevenLabs(
        api_key = ELEVEN_LABS_API_KEY
    )
    voice_id = voice_mapping.get(therapy_mode, Voice.DEFAULT)

    try:    
        response = client.text_to_speech.convert(
        text=text,
        voice_id=voice_id,
        model_id="eleven_multilingual_v2",
        output_format= "mp3_44100_128", 
        )
    except ApiError as e:
        with open("error_log.txt", "w") as f:
            f.write(f"Error in ElevenLabs TTS: {str(e)}\n")
        if e.status_code == 401:
            raise QuotaLimitError(api_name = "ElevenLabs", message="Quota Limit Reached for your ElevenLabs api key")

    audio = BytesIO()
    for chunk in response:  
        audio.write(chunk)
    audio.seek(0)
    return audio.read()






