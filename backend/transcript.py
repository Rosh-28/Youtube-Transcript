from youtube_transcript_api import YouTubeTranscriptApi
import whisper

# Optional helpers (kept commented for reference)
# def get_transcript(video_id):
#     transcript = YouTubeTranscriptApi.get_transcript(video_id)
#     text = " ".join([entry['text'] for entry in transcript])
#     return text
#
# def transcribe_audio(file_path):
#     model = whisper.load_model("base")
#     result = model.transcribe(file_path)
#     return result['text']

def get_transcript_or_audio(url):
    if "youtube.com" in url or "youtu.be" in url:
        video_id = url.split("v=")[-1] if "v=" in url else url.split("/")[-1]
        transcript = YouTubeTranscriptApi.get_transcript(video_id)
        text = " ".join([entry['text'] for entry in transcript])
        return text
    else:
        model = whisper.load_model("base")
        result = model.transcribe(url)
        return result['text']

    return None


def chunk_text(text, chunk_size=1000):
    words = text.split()
    chunks = []
    for i in range(0, len(words), chunk_size):
        chunks.append(" ".join(words[i:i+chunk_size]))
    return chunks
