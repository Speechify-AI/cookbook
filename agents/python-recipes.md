# Python recipes

Python recipes use **uv** and are managed independently of the pnpm workspace.

## Layout of a Python recipe

```
recipes/audio/python/native/<recipe>/
├── README.md
├── .env.example
├── pyproject.toml
├── .python-version      # optional, pins the interpreter for uv
└── main.py
```

## pyproject.toml conventions

```toml
[project]
name = "audio-python-quickstart"
version = "0.1.0"
requires-python = ">=3.10"
dependencies = [
    "requests>=2.28.0",
    "python-dotenv>=1.0.0",
]
```

- Install + run with uv (no manual venv needed):

```bash
uv run main.py
```

`uv run` creates/refreshes the environment from `pyproject.toml` automatically.

## Loading the API key

```python
import os

import requests
from dotenv import load_dotenv

load_dotenv()

token = os.environ.get("SPEECHIFY_API_KEY")
if not token:
    raise SystemExit("Set SPEECHIFY_API_KEY (see .env.example).")

headers = {"Authorization": f"Bearer {token}"}
```

Pass `timeout=60` on every `requests` call: without it a stalled connection hangs forever.

## Style

- Target Python 3.10+ and keep `main.py` a readable script with a `main()` entry guarded by
  `if __name__ == "__main__":`.
- Prefer the standard library plus `requests`; add dependencies only when they earn their
  place.
- See [`speechify-tts.md`](./speechify-tts.md) for the exact API surface.
