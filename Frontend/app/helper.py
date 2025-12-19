import hashlib

def hash_audio(audio_bytes_io):
    audio_bytes_io.seek(0)
    return hashlib.sha256(audio_bytes_io.read()).hexdigest()
