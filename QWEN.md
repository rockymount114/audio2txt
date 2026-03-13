# audio2txt

## Project Overview

**audio2txt** is a Python CLI tool that transcribes audio from YouTube videos or local MP3 files and generates summaries using AI. It combines:

- **faster-whisper**: For local speech-to-text transcription
- **yt-dlp**: For downloading YouTube audio
- **Ollama**: For generating summaries and translations via a local LLM (qwen2.5:7b)

### Architecture

1. **Input**: YouTube URL or local MP3 file
2. **Transcription**: Audio is transcribed using faster-whisper (base model)
3. **Processing**: Transcript is sent to a local Ollama instance for summarization/translation
4. **Output**: `transcript.txt` and `summary.txt` files

## Building and Running

### Prerequisites

- Python 3.13+
- [uv](https://docs.astral.sh/uv/) package manager
- Ollama server running at `http://172.20.21.20:11434` with `qwen2.5:7b` model

### Installation

```bash
uv sync
```

### Usage

```bash
# Run the main script
uv run python main.py

# Or directly with uv
uv run main.py
```

**Interactive flow:**
1. Enter a YouTube URL when prompted
2. Optionally provide a translation language as a command-line argument

**Output files:**
- `transcript.txt` - Full transcription of the audio
- `summary.txt` - AI-generated summary (and translation if specified)

## Development Conventions

- **Package Management**: Uses `uv` for dependency management (modern alternative to pip/poetry)
- **Dependencies**: Defined in `pyproject.toml`
- **Entry Point**: `main.py` serves as the CLI entry point
- **Hardcoded Config**:
  - Ollama URL: `http://172.20.21.20:11434`
  - Ollama Model: `qwen2.5:7b`
  - Whisper Model: `base`

## Key Files

| File | Description |
|------|-------------|
| `main.py` | Main CLI application with transcription and summarization logic |
| `pyproject.toml` | Project configuration and dependencies |
| `uv.lock` | Locked dependency versions |
| `.python-version` | Specifies Python 3.13 |
