import subprocess

def summarize_text(text):
    prompt = f"Summarize the following text:\n\n{text}\n\nSummary:"
    result = subprocess.run(
        ["ollama", "run", "llama3"],
        input=prompt,
        text=True,
        capture_output=True
    )
    return result.stdout.strip()