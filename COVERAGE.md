# Coverage

What exists today and where the gaps are. Update this table whenever you add a recipe.

Legend: ✅ available · ⬜ planned / wanted

Every recipe calls the REST API directly: `fetch` (TypeScript), `requests` (Python), `curl` (Bash).

Each cell points at `recipes/audio/<language>/native/<recipe>/`.

## Audio — synthesis

|                                        | TypeScript | Python | Bash |
| -------------------------------------- | :--------: | :----: | :--: |
| quickstart (synthesize to file)        |     ✅     |   ✅   |  ✅  |
| streaming                              |     ✅     |   ✅   |  ✅  |
| SSML (pauses / pacing / pronunciation) |     ✅     |   ✅   |  ✅  |
| word-level timestamps (caption sync)   |     ✅     |   ✅   |  ✅  |
| multilingual (language param)          |     ✅     |   ✅   |  ✅  |
| output formats (telephony / bitrate)   |     ✅     |   ✅   |  ✅  |
| voice cloning (verified consent)       |     ✅     |   ✅   |  ✅  |

## Audio — voices & models

|                              | TypeScript | Python | Bash |
| ---------------------------- | :--------: | :----: | :--: |
| list models                  |     ✅     |   ✅   |  ✅  |
| list voices (pagination)     |     ✅     |   ✅   |  ✅  |
| voice language/model support |     ✅     |   ✅   |  ✅  |

## API essentials

|                                      | TypeScript | Python | Bash |
| ------------------------------------ | :--------: | :----: | :--: |
| version pinning + idempotency        |     ✅     |   ✅   |  ✅  |
| error handling (codes / Retry-After) |     ✅     |   ✅   |  ✅  |
| watermark detect / verify            |     ✅     |   ✅   |  ✅  |

Notes:

- Multi-speaker **dialogue** (`POST /v1/audio/dialogue`, model `simba-dialogue-1.0`) is a known gap.
