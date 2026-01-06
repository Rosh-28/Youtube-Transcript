from fastapi import FastAPI
from backend.summarizer import summarize_text
from backend.transcript import get_transcript_or_audio, chunk_text
from pydantic import BaseModel
import os
os.environ["PYTHONUTF8"] = "1"

app = FastAPI()

class VideoURL(BaseModel):
    url: str

@app.post("/summarize")
def summarize_video(request: VideoURL):
    text = get_transcript_or_audio(request.url)
    chunks = chunk_text(text)
    summary = summarize_text(chunks)
    return {"summary": summary}
    