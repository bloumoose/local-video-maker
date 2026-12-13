import json
import os
from pathlib import Path

import reddit.subreddit as rs
import main
from utils import settings

PROJECT_ROOT = Path(__file__).resolve().parent
FIXTURE = PROJECT_ROOT / "tests" / "fixtures" / "fake_thread.json"

METADATA_KEYS = {
    "optional", "default", "example", "options", "explanation",
    "type", "nmin", "nmax", "oob_error", "input_error",
}


def build_defaults(template):
    """Convert the configuration template into ordinary settings values."""
    result = {}

    for key, value in template.items():
        if isinstance(value, dict) and METADATA_KEYS.intersection(value):
            if "default" in value:
                result[key] = value["default"]
            else:
                value_type = value.get("type", "str")
                result[key] = {
                    "bool": False,
                    "int": 0,
                    "float": 0.0,
                }.get(value_type, "")
        elif isinstance(value, dict):
            result[key] = build_defaults(value)
        else:
            result[key] = value

    return result


def fake_get_subreddit_threads(*args, **kwargs):
    data = json.loads(FIXTURE.read_text(encoding="utf-8"))

    return {
        "thread_url": (
            f"https://www.reddit.com/r/test/comments/{data['id']}/"
        ),
        "thread_title": data["title"],
        "thread_id": data["id"],
        "is_nsfw": False,
        "thread_post": [
            sentence.strip() + "."
            for sentence in data["selftext"].split(".")
            if sentence.strip()
        ],
        "comments": [
            {
                "comment_body": comment["body"],
                "comment_url": (
                    f"https://www.reddit.com/r/test/comments/"
                    f"{data['id']}/_/{comment['id']}/"
                ),
                "comment_id": comment["id"],
                "comment_author": comment["author"],
                "comment_length": len(comment["body"]),
            }
            for comment in data["comments"]
        ],
    }


def skip_background_audio_download(*args, **kwargs):
    print("Skipping background music download (local test mode).")


def main_test():
    os.chdir(PROJECT_ROOT)

    if not FIXTURE.is_file():
        raise FileNotFoundError(f"Fake Reddit fixture not found: {FIXTURE}")

    template = settings.toml.load(
        str(PROJECT_ROOT / "utils" / ".config.template.toml")
    )
    settings.config = build_defaults(template)

    # Fake credentials: the local fixture means Reddit is never contacted.
    settings.config["reddit"]["creds"].update({
        "client_id": "local_test_client_id",
        "client_secret": "local_test_client_secret",
        "username": "local_test_user",
        "password": "local_test_password",
        "2fa": False,
    })

    settings.config["reddit"]["thread"].update({
        "subreddit": "test",
        "post_id": "",
        "random": False,
    })

    # Use the one background video already present locally.
    background = settings.config["settings"]["background"]
    background["background_video"] = "minecraft"
    background["background_audio_volume"] = 0
    settings.config["settings"]["storymode"] = True
    settings.config["settings"]["storymodemethod"] = 1

    # Use local Kokoro rather than a cloud TTS provider.
    settings.config["settings"]["tts"]["voice_choice"] = "Kokoro"

    # Replace Reddit fetching and prevent background audio downloads.
    rs.get_subreddit_threads = fake_get_subreddit_threads
    main.get_subreddit_threads = fake_get_subreddit_threads
    main.download_background_audio = skip_background_audio_download

    print("Starting local fake-story video test...")
    print("Reddit: local fixture")
    print("TTS: Kokoro")
    print("Background video: minecraft (local file)")
    print("Background music: disabled")
    print("Normal config.toml will not be modified.")

    main.main()


if __name__ == "__main__":
    main_test()
