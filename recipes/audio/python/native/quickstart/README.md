# Text-to-Speech: Python quickstart

Synthesize a sentence to an `output.mp3` file with one HTTP request.

## Prerequisites

- A Speechify API key — https://platform.speechify.ai/api-keys
- Python 3.10+ and [uv](https://docs.astral.sh/uv/)

## Setup

```bash
cp .env.example .env   # then paste your SPEECHIFY_API_KEY
uv sync
```

## Run

```bash
uv run main.py
```

You'll get an `output.mp3` in this folder.

## What it does

- `POST https://api.speechify.ai/v1/audio/speech` with `Authorization: Bearer <key>`.
- JSON body (snake_case on the wire): `input`, `voice_id`, `audio_format`, `model`.
- Response JSON: `audio_data` (base64), `audio_format`, `billable_characters_count`,
  `speech_marks`. Decode `audio_data` and write it to disk.
