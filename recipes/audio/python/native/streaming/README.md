# Text-to-Speech: Python streaming

Stream synthesized audio to disk as it is generated, instead of waiting for the whole clip.
Useful for long inputs and low-latency playback.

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

You'll get an `output.mp3` written chunk by chunk.

## What it does

- `POST https://api.speechify.ai/v1/audio/stream` with `Authorization: Bearer <key>`
  and `Accept: audio/mpeg` (or `audio/ogg`, `audio/aac`, `audio/pcm`).
- JSON body (snake_case on the wire): `input`, `voice_id`, `model`.
- Unlike `/v1/audio/speech`, the response is **raw audio bytes** (HTTP chunked) — not
  base64 JSON. `requests.post(..., stream=True)` plus `iter_content(...)` lets you
  write each chunk straight to disk.
