import os

import requests
from dotenv import load_dotenv


def main() -> None:
    load_dotenv()

    token = os.environ.get("SPEECHIFY_API_KEY")
    if not token:
        raise SystemExit("Set SPEECHIFY_API_KEY (copy .env.example to .env).")

    # TODO: write your recipe here. See agents/speechify-tts.md for the API surface.
    resp = requests.get(
        "https://api.speechify.ai/v1/audio/models",
        headers={"Authorization": f"Bearer {token}"},
        timeout=60,
    )
    resp.raise_for_status()
    print(resp.json())


if __name__ == "__main__":
    main()
