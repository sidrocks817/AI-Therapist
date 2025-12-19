from fastapi import FastAPI
from api.chat import router as chat_router
from api.audio import router as audio_router
from api.user import router as login_router
from api.session import router as session_router

app = FastAPI(
    title="Voice chat Therapist LLM API",
    description="A backend service for handling audio chat with LLMs.",
    version="0.1.0",
)
@app.get("/")
def read_root():
    return {"message": "FastAPI is running!"}

# Include routers
app.include_router(chat_router, prefix="/chat", tags=["chat"])
app.include_router(audio_router, prefix="/audio", tags=["audio"])
app.include_router(login_router, prefix = "/user", tags = ["login and user creation"])
app.include_router(session_router, prefix = "/session", tags = ["Sessions"])

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)

