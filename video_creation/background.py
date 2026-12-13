import json
import random
import re
import ffmpeg
from pathlib import Path
from random import randrange
from typing import Any, Dict, Tuple

import yt_dlp
from moviepy import AudioFileClip, VideoFileClip
from moviepy.video.io.ffmpeg_tools import ffmpeg_extract_subclip

from utils import settings
from utils.console import print_step, print_substep


def load_background_options():
    _background_options = {}
    # Load background videos
    with open("./utils/background_videos.json") as json_file:
        _background_options["video"] = json.load(json_file)

    # Load background audios
    with open("./utils/background_audios.json") as json_file:
        _background_options["audio"] = json.load(json_file)

    # Remove "__comment" from backgrounds
    del _background_options["video"]["__comment"]
    del _background_options["audio"]["__comment"]

    for name in list(_background_options["video"].keys()):
        pos = _background_options["video"][name][3]

        if pos != "center":
            _background_options["video"][name][3] = lambda t: ("center", pos + t)

    return _background_options


def get_start_and_end_times(video_length: int, length_of_clip: int) -> Tuple[int, int]:
    """Choose a random section that fits inside the source video."""
    max_start = int(length_of_clip) - int(video_length)

    if max_start < 0:
        raise Exception("Your background is too short for this video length")

    random_time = randrange(0, max_start + 1)
    print_substep(
        f"Random background section: {random_time}s to {random_time + video_length}s"
    )
    return random_time, random_time + video_length


def get_background_config(mode: str):
    """Fetch the background/s configuration"""
    try:
        choice = str(settings.config["settings"]["background"][f"background_{mode}"]).casefold()
    except AttributeError:
        print_substep("No background selected. Picking random background'")
        choice = None

    # Handle default / not supported background using default option.
    # Default : pick random from supported background.
    if not choice or choice not in background_options[mode]:
        choice = random.choice(list(background_options[mode].keys()))

    return background_options[mode][choice]


def download_background_video(background_config: Tuple[str, str, str, Any]):
    """Downloads the background/s video from YouTube."""
    Path("./assets/backgrounds/video/").mkdir(parents=True, exist_ok=True)
    # note: make sure the file name doesn't include an - in it
    uri, filename, credit, _ = background_config
    if Path(f"assets/backgrounds/video/{credit}-{filename}").is_file():
        return
    print_step(
        "We need to download the backgrounds videos. they are fairly large but it's only done once. 😎"
    )
    print_substep("Downloading the backgrounds videos... please be patient 🙏 ")
    print_substep(f"Downloading {filename} from {uri}")
    ydl_opts = {
        "format": "bestvideo[height<=1080][ext=mp4]",
        "outtmpl": f"assets/backgrounds/video/{credit}-{filename}",
        "retries": 10,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download(uri)
    print_substep("Background video downloaded successfully! 🎉", style="bold green")


def download_background_audio(background_config: Tuple[str, str, str]):
    """Downloads the background/s audio from YouTube."""
    Path("./assets/backgrounds/audio/").mkdir(parents=True, exist_ok=True)
    # note: make sure the file name doesn't include an - in it
    uri, filename, credit = background_config
    if Path(f"assets/backgrounds/audio/{credit}-{filename}").is_file():
        return
    print_step(
        "We need to download the backgrounds audio. they are fairly large but it's only done once. 😎"
    )
    print_substep("Downloading the backgrounds audio... please be patient 🙏 ")
    print_substep(f"Downloading {filename} from {uri}")
    ydl_opts = {
        "outtmpl": f"./assets/backgrounds/audio/{credit}-{filename}",
        "format": "bestaudio/best",
        "extract_audio": True,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([uri])

    print_substep("Background audio downloaded successfully! 🎉", style="bold green")


def chop_background(background_config: Dict[str, Tuple], video_length: int, reddit_object: dict):
    """Extract background audio and video for the requested duration."""

    thread_id = re.sub(r"[^\w\s-]", "", reddit_object["thread_id"])
    temp_dir = Path(f"assets/temp/{thread_id}")
    temp_dir.mkdir(parents=True, exist_ok=True)

    if settings.config["settings"]["background"]["background_audio_volume"] == 0:
        print_step("Volume was set to 0. Skipping background audio creation . . .")
    else:
        print_step("Finding a spot in the backgrounds audio to chop...✂️")

        audio_choice = f"{background_config['audio'][2]}-{background_config['audio'][1]}"
        audio_path = f"assets/backgrounds/audio/{audio_choice}"

        with AudioFileClip(audio_path) as background_audio:
            start_time_audio, end_time_audio = get_start_and_end_times(
                video_length, background_audio.duration
            )
            background_audio.subclipped(
                start_time_audio, end_time_audio
            ).write_audiofile(
                str(temp_dir / "background.mp3"),
                logger=None,
            )

    print_step("Finding a spot in the backgrounds video to chop...✂️")

    video_choice = f"{background_config['video'][2]}-{background_config['video'][1]}"
    video_path = f"assets/backgrounds/video/{video_choice}"

    with VideoFileClip(video_path) as video:
        start_time_video, end_time_video = get_start_and_end_times(
            video_length, video.duration
        )

    # Re-encode the selected section because stream-copy extraction
    # produces an empty file with this AV1 background video.
    duration = end_time_video - start_time_video
    (
        ffmpeg
        .input(video_path, ss=start_time_video, t=duration)
        .output(
            str(temp_dir / "background.mp4"),
            vcodec="libx264",
            preset="ultrafast",
            pix_fmt="yuv420p",
            an=None,
        )
        .overwrite_output()
        .run(quiet=True)
    )

    print_substep("Background video chopped successfully!", style="bold green")
    return background_config["video"][2]


# Create a tuple for downloads background (background_audio_options, background_video_options)
background_options = load_background_options()
