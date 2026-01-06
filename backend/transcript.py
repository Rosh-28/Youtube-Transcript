import os
import re
import yt_dlp
import whisper
from youtube_transcript_api import YouTubeTranscriptApi

os.environ["PYTHONUTF8"] = "1"

model = whisper.load_model("base")

def extract_video_id(url: str) -> str:
    match = re.search(r"(?:v=|\/)([0-9A-Za-z_-]{11})", url)
    if not match:
        raise ValueError("Invalid YouTube URL")
    return match.group(1)

def download_audio(url: str, output="audio.mp3"):
    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": "audio.%(ext)s",
        "quiet": True,
        "no_warnings": True,
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
        }],
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

def get_transcript_or_audio(input_source: str) -> str:
    if "youtube.com" in input_source or "youtu.be" in input_source:
        video_id = extract_video_id(input_source)

        try:
            transcript = YouTubeTranscriptApi.get_transcript(video_id)
            return " ".join(entry["text"] for entry in transcript)
        except Exception:
            pass 

        # Download audio and transcribe
        download_audio(input_source)
        result = model.transcribe(
            "audio.mp3",
            verbose=False,
            fp16=False
        )
        os.remove("audio.mp3")
        return result["text"]

    if os.path.exists(input_source):
        result = model.transcribe(
            input_source,
            verbose=False,
            fp16=False
        )
        return result["text"]

    raise ValueError("Invalid input source provided")

def chunk_text(text: str, chunk_size: int = 1000):
    words = text.split()
    return [
        " ".join(words[i:i + chunk_size])
        for i in range(0, len(words), chunk_size)
    ]
