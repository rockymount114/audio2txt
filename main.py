#!/usr/bin/env python3

import sys
import subprocess
import requests
from faster_whisper import WhisperModel

OLLAMA_URL = "http://172.20.21.20:11434/api/generate"
OLLAMA_MODEL = "qwen2.5:7b"

WHISPER_MODEL = "base"


def download_youtube(url):
    output = "audio.mp3"

    cmd = [
        "yt-dlp",
        "-x",
        "--audio-format",
        "mp3",
        "-o",
        output,
        url,
    ]

    subprocess.run(cmd, check=True)
    return output


def transcribe(audio_file):

    model = WhisperModel(WHISPER_MODEL, compute_type="int8")

    segments, info = model.transcribe(audio_file)

    text = ""
    for seg in segments:
        text += seg.text + " "

    return text.strip()


def ollama_process(text, translate=None):

    if translate:
        prompt = f"""
Translate the following transcript into {translate}
and provide a short summary.

Transcript:
{text}
"""
    else:
        prompt = f"""
Summarize the following transcript:

{text}
"""

    payload = {
        "model": OLLAMA_MODEL,
        "prompt": prompt,
        "stream": False
    }

    r = requests.post(OLLAMA_URL, json=payload)

    return r.json()["response"]


def main():
    download_youtube(input("Enter YouTube URL: "))

    if len(sys.argv) < 2:
        print("Usage:")
        print("audio2txt <mp3 file | youtube url> [translate_language]")
        return

    source = sys.argv[1]
    translate = sys.argv[2] if len(sys.argv) > 2 else None

    if source.startswith("http"):
        print("Downloading YouTube audio...")
        audio_file = download_youtube(source)
    else:
        audio_file = source

    print("Transcribing...")
    transcript = transcribe(audio_file)

    with open("transcript.txt", "w") as f:
        f.write(transcript)

    print("Processing with Ollama...")

    result = ollama_process(transcript, translate)

    with open("summary.txt", "w") as f:
        f.write(result)

    print("Done.")
    print("Transcript -> transcript.txt")
    print("Summary -> summary.txt")


if __name__ == "__main__":
    main()