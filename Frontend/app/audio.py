import requests
import streamlit as st
import tempfile
import json

def play_tts(text, therapy_mode):
    try:
        # Send request to TTS API
        response = requests.get("http://localhost:8000/audio/tts_stream", params={
            "text": text,
            "therapy_mode": therapy_mode
        })
        print("Response status code:", response.status_code)
        if response.status_code == 200:
            audio_bytes = response.content

            # Play the audio directly in Streamlit
            st.audio(audio_bytes, format="audio/mp3", start_time=0)
        elif response.status_code == 401:
            st.error("Quota limit reached for ElevenLabs API. Please try again later.")

        else:
            st.error(f"TTS request failed: {response.status_code} - {response.text}")
    except Exception as e:
        st.error(f"Audio playback failed: {e}")


def transcribe_audio(audio_bytes_io) -> str:
    print(type(audio_bytes_io))
    # Reset stream position
    audio_bytes_io.seek(0)

    # Save audio to a temp binary file
    with tempfile.NamedTemporaryFile(delete=False, suffix=".webm", mode="w+b") as tmp:
        tmp.write(audio_bytes_io.read())
        tmp_path = tmp.name

    print("Temporary file created at:", tmp_path)

    # Send to FastAPI server
    with open(tmp_path, "rb") as f:
        files = {'audio': ('audio.webm', f, 'audio/webm')}  # specify filename and content type
        response = requests.post("http://localhost:8000/audio/stt_stream", files=files)

    if response.status_code == 200:
        response = json.loads(response.text)
        return response.get("transcription",None)

    else:
        return f"Error while transcribing audio: {response.status_code}, {response.text}"



    