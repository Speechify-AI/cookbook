# Speechify Text-to-Speech API

Reference for the TTS surface used across recipes. Authoritative docs:
<https://docs.speechify.ai/tts>.

The SDKs (`speechify-api`, `@speechify/api`, `@speechify/api-sdk`) are retired. Call the API over HTTP.

## Synthesize speech

`POST https://api.speechify.ai/v1/audio/speech` with `Authorization: Bearer <key>`. Bodies and
responses are snake_case JSON, and `audio_data` is base64: decode it before writing bytes.

**TypeScript**

```ts
import fs from "node:fs";

const res = await fetch("https://api.speechify.ai/v1/audio/speech", {
  method: "POST",
  headers: { Authorization: `Bearer ${token}`, "Content-Type": "application/json" },
  body: JSON.stringify({
    input: "Hello! This is the Speechify text-to-speech API.",
    voice_id: "geffen_32",
    audio_format: "mp3",
    model: "simba-3.2",
  }),
});
if (!res.ok) throw new Error(await res.text());

const { audio_data } = await res.json();
fs.writeFileSync("output.mp3", Buffer.from(audio_data, "base64"));
```

**Python**

```python
import base64

import requests

resp = requests.post(
    "https://api.speechify.ai/v1/audio/speech",
    headers={"Authorization": f"Bearer {token}"},
    json={
        "input": "Hello! This is the Speechify text-to-speech API.",
        "voice_id": "geffen_32",
        "audio_format": "mp3",
        "model": "simba-3.2",
    },
    timeout=60,
)
resp.raise_for_status()

with open("output.mp3", "wb") as f:
    f.write(base64.b64decode(resp.json()["audio_data"]))
```

## Parameters

| Param          | Notes                                                                                                                                                                                                               |
| -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `input`        | Text (or SSML) to synthesize. Limits are per endpoint: 2,000 characters for `/v1/audio/speech`, 20,000 for `/v1/audio/stream` and `/v1/audio/stream/with-timestamps` (<https://docs.speechify.ai/docs/api-limits>). |
| `voice_id`     | A voice identifier, e.g. `geffen_32`.                                                                                                                                                                               |
| `model`        | `simba-3.2` (English, lowest latency) or `simba-3.0` (multilingual: English plus German, Spanish, French, Italian, and Portuguese).                                                                                 |
| `audio_format` | `mp3`, `wav`, `ogg`, `aac`, …                                                                                                                                                                                       |

## Capabilities to build recipes around

- **SSML controls** - pauses (`<break>`), speaking rate (`<prosody rate>`), and pronunciation
  (`<sub alias>`). Emotion, pitch, volume, and emphasis tags are accepted and not applied on
  current models, so recipes do not use them.
- **Word-level timestamps / speech marks** — for caption/highlight sync.
- **Voice cloning** — clone a voice from a 10–30s sample
  (<https://docs.speechify.ai/tts/guides/voice-cloning>).
- **Streaming** — `POST /v1/audio/stream` returns raw audio bytes; the `Accept` header picks the format.
