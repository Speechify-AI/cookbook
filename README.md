# SpeechifyAI Cookbook

> [!IMPORTANT]
> **This repository is archived and no longer maintained.** The Speechify API keeps moving, and these recipes don't.
> The [API docs](https://docs.speechify.ai/build/guides/welcome) have maintained examples for the same tasks, in cURL,
> Python and JavaScript.

| You want to                      | Go to                                                                                                                                                 |
| -------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| Make your first audio file       | [Quickstart](https://docs.speechify.ai/build/text-to-speech-quickstart)                                                                               |
| Stream audio                     | [Streaming](https://docs.speechify.ai/build/guides/text-to-speech/streaming)                                                                          |
| Time captions to speech          | [Speech marks](https://docs.speechify.ai/build/guides/text-to-speech/speech-marks)                                                                    |
| Control pauses and pronunciation | [SSML](https://docs.speechify.ai/build/guides/text-to-speech/ssml)                                                                                    |
| Clone a voice                    | [Voice cloning](https://docs.speechify.ai/build/voice-cloning-quickstart)                                                                             |
| Pick a model or language         | [Models](https://docs.speechify.ai/build/guides/concepts/models), [languages](https://docs.speechify.ai/build/guides/text-to-speech/language-support) |
| Pick an audio format             | [Audio formats](https://docs.speechify.ai/build/guides/concepts/audio-formats)                                                                        |
| Handle errors                    | [Error handling](https://docs.speechify.ai/build/guides/concepts/error-handling)                                                                      |
| Pin an API version               | [API versioning](https://docs.speechify.ai/build/guides/concepts/api-versioning)                                                                      |
| Check audio for our watermark    | [Detect watermark](https://docs.speechify.ai/build/api-reference/v1/audio/watermark/detect)                                                           |
| Call any endpoint                | [API reference](https://docs.speechify.ai/build/api-reference/overview)                                                                               |

Focused, runnable recipes for the Speechify
[Text-to-Speech](https://docs.speechify.ai/tts) API.

Each recipe is small, self-contained, and does one thing — copy a folder, add your API
key, and run it.

## Quick start

```bash
# 1. Get an API key: https://platform.speechify.ai/api-keys
# 2. Pick a recipe below and follow its README.
```

The fastest path:

```bash
cd recipes/audio/typescript/native/quickstart
cp .env.example .env        # paste your SPEECHIFY_API_KEY
pnpm install && pnpm start  # writes output.mp3
```

## Recipes

Every recipe is plain HTTP, so what you read is what is on the wire: `fetch` in TypeScript,
`requests` in Python, `curl` in Bash. They live in `recipes/audio/<language>/native/<recipe>/`.

> The Speechify SDKs are no longer supported, and the recipes that used them are gone. See
> [Moving off the SDKs](https://docs.speechify.ai/build/guides/get-started/official-sdks).

### Audio — TypeScript

| Recipe                                                                                               | Description                                                       |
| ---------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------- |
| [quickstart](./recipes/audio/typescript/native/quickstart)                                           | Synthesize speech to an MP3 file.                                 |
| [streaming](./recipes/audio/typescript/native/streaming)                                             | Stream audio to disk as it is generated.                          |
| [ssml-emotion](./recipes/audio/typescript/native/ssml-emotion)                                       | Pauses, speaking rate & pronunciation aliases via SSML.           |
| [speech-marks](./recipes/audio/typescript/native/speech-marks)                                       | Word-level timestamps → WebVTT captions.                          |
| [voice-cloning](./recipes/audio/typescript/native/voice-cloning)                                     | Clone a voice from a sample, synthesize, then delete it.          |
| [multilingual](./recipes/audio/typescript/native/multilingual)                                       | Non-English synthesis with `simba-3.0` + the `language` param.    |
| [output-formats](./recipes/audio/typescript/native/output-formats)                                   | Pick codec/sample-rate/bitrate — telephony `ulaw_8000`, mp3, pcm. |
| [list-models](./recipes/audio/typescript/native/list-models)                                         | List TTS models to drive a picker.                                |
| [list-voices](./recipes/audio/typescript/native/list-voices)                                         | List available voices, with pagination.                           |
| [voice-language-model-support](./recipes/audio/typescript/native/voice-language-model-support)       | Which model + language combos a voice supports.                   |
| [version-pinning-and-idempotency](./recipes/audio/typescript/native/version-pinning-and-idempotency) | Pin `Speechify-Version`; safe retries with `Idempotency-Key`.     |
| [error-handling](./recipes/audio/typescript/native/error-handling)                                   | Error envelope, error codes, `Retry-After`, request ids.          |
| [watermark](./recipes/audio/typescript/native/watermark)                                             | Detect/verify the Speechify audio watermark.                      |

### Audio — Python

| Recipe                                                                                           | Description                                                       |
| ------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------- |
| [quickstart](./recipes/audio/python/native/quickstart)                                           | Synthesize speech to an MP3 file.                                 |
| [streaming](./recipes/audio/python/native/streaming)                                             | Stream audio to disk as it is generated.                          |
| [ssml-emotion](./recipes/audio/python/native/ssml-emotion)                                       | Pauses, speaking rate & pronunciation aliases via SSML.           |
| [speech-marks](./recipes/audio/python/native/speech-marks)                                       | Word-level timestamps → WebVTT captions.                          |
| [voice-cloning](./recipes/audio/python/native/voice-cloning)                                     | Clone a voice from a sample, synthesize, then delete it.          |
| [multilingual](./recipes/audio/python/native/multilingual)                                       | Non-English synthesis with `simba-3.0` + the `language` param.    |
| [output-formats](./recipes/audio/python/native/output-formats)                                   | Pick codec/sample-rate/bitrate — telephony `ulaw_8000`, mp3, pcm. |
| [list-models](./recipes/audio/python/native/list-models)                                         | List TTS models to drive a picker.                                |
| [list-voices](./recipes/audio/python/native/list-voices)                                         | List available voices, with pagination.                           |
| [voice-language-model-support](./recipes/audio/python/native/voice-language-model-support)       | Which model + language combos a voice supports.                   |
| [version-pinning-and-idempotency](./recipes/audio/python/native/version-pinning-and-idempotency) | Pin `Speechify-Version`; safe retries with `Idempotency-Key`.     |
| [error-handling](./recipes/audio/python/native/error-handling)                                   | Error envelope, error codes, `Retry-After`, request ids.          |
| [watermark](./recipes/audio/python/native/watermark)                                             | Detect/verify the Speechify audio watermark.                      |

### Audio — Bash (curl)

| Recipe                                                                                         | Description                                                       |
| ---------------------------------------------------------------------------------------------- | ----------------------------------------------------------------- |
| [quickstart](./recipes/audio/bash/native/quickstart)                                           | Synthesize speech to an MP3 file with `curl` + `jq`.              |
| [streaming](./recipes/audio/bash/native/streaming)                                             | Stream raw audio bytes straight to disk with `curl --no-buffer`.  |
| [ssml-emotion](./recipes/audio/bash/native/ssml-emotion)                                       | SSML pauses, rate & aliases via `curl` (`jq` builds the JSON).    |
| [speech-marks](./recipes/audio/bash/native/speech-marks)                                       | Speech marks → WebVTT captions, formatted entirely in `jq`.       |
| [voice-cloning](./recipes/audio/bash/native/voice-cloning)                                     | Multipart clone → speech → delete, with an `EXIT` trap cleanup.   |
| [multilingual](./recipes/audio/bash/native/multilingual)                                       | Non-English synthesis with `simba-3.0` + the `language` param.    |
| [output-formats](./recipes/audio/bash/native/output-formats)                                   | Pick codec/sample-rate/bitrate — telephony `ulaw_8000`, mp3, pcm. |
| [list-models](./recipes/audio/bash/native/list-models)                                         | List TTS models to drive a picker.                                |
| [list-voices](./recipes/audio/bash/native/list-voices)                                         | List available voices, with pagination.                           |
| [voice-language-model-support](./recipes/audio/bash/native/voice-language-model-support)       | Which model + language combos a voice supports.                   |
| [version-pinning-and-idempotency](./recipes/audio/bash/native/version-pinning-and-idempotency) | Pin `Speechify-Version`; safe retries with `Idempotency-Key`.     |
| [error-handling](./recipes/audio/bash/native/error-handling)                                   | Error envelope, error codes, `Retry-After`, request ids.          |
| [watermark](./recipes/audio/bash/native/watermark)                                             | Detect/verify the Speechify audio watermark.                      |

## Repository layout

```
recipes/audio/<language>/native/<recipe>/
```

- `audio/`: Text-to-Speech today; the audio platform will expand.
- `<language>`: `typescript`, `python`, or `bash`.

This is a **pnpm workspace** monorepo. TypeScript/JavaScript recipes are workspace members
(shared dependency versions via the pnpm `catalog:`); Python recipes use **uv** and are
managed per-recipe.

| Path         | What                                                                      |
| ------------ | ------------------------------------------------------------------------- |
| `recipes/`   | The recipes themselves.                                                   |
| `templates/` | Copy-to-start scaffolds for new recipes.                                  |
| `agents/`    | Modular maintenance/usage instructions, loaded on demand via `AGENTS.md`. |
| `AGENTS.md`  | Entry point for AI agents and contributors.                               |

## Tooling

- **Node 20+** and **pnpm** for JavaScript/TypeScript recipes.
- **Python 3.10+** and **[uv](https://docs.astral.sh/uv/)** for Python recipes.
- `pnpm install` at the root sets up all JS recipes.
- `pnpm format` formats the repo with Prettier.

## Contributing

See [`CONTRIBUTING.md`](./CONTRIBUTING.md) and
[`agents/creating-a-recipe.md`](./agents/creating-a-recipe.md). New recipes start from
`templates/`.

## License

[MIT](./LICENSE)
