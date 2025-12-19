from fastapi import APIRouter, Query
from fastapi import File, UploadFile
from fastapi.responses import StreamingResponse
from services.inference import run_openai_inference
from services.speech_to_text import transcribe
from services.text_to_speech import get_elevenlabs_audio_bytes
from enum import Enum
from fastapi import HTTPException
from io import BytesIO
from pydantic import BaseModel
from services.errors import QuotaLimitError


class TranscriptionResponse(BaseModel):
    transcription : str

class TherapyMode(str, Enum):
    CBT = "cbt"
    MINDFULNESS = "mindfulness"
    PSYCHODYNAMIC = "psychodynamic therapy"
    SFBT = "sfbt"
    DEFAULT = "default"

router = APIRouter()

@router.get("/tts_stream")
async def tts_stream(text: str = Query(..., min_length=1), therapy_mode : str = Query("CBT")):
    

    if therapy_mode not in TherapyMode._member_map_.values():
        raise HTTPException(status_code=400, detail=f"Invalid therapy mode, Must be one of {list(TherapyMode._member_map_.keys())}")    
    try: 
        audio_bytes = await get_elevenlabs_audio_bytes(text, therapy_mode = therapy_mode)
    except QuotaLimitError as e:
        print("Catching correctly!!")
        raise HTTPException(status_code = 401, detail  = str(e))
    audio_stream = BytesIO(audio_bytes)
    return StreamingResponse(audio_stream, media_type="audio/mpeg")

@router.post("/stt_stream")
async def stt_stream(audio: UploadFile = File(...), response_model = TranscriptionResponse):
    try:
        transcription = await transcribe(audio)
        return {"transcription": transcription}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))



