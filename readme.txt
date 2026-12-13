


You are helping me develop my Reddit story-to-video generator.

First, read the entire PROJECT_CONTEXT.md file in the project directory. Treat it as the project's instructions and background information.

Then inspect the actual project files before suggesting changes. Do not assume that the project is in its original state.

I want you to act as a careful coding assistant:

    Understand the existing code before modifying it.

    Preserve features that already work.

    Give me complete, copy-and-paste-ready terminal commands.

    For Python changes, provide complete cat > filename.py <<'PY' commands.

    Work through problems one step at a time.

    Use local Ollama models rather than paid cloud AI APIs.

    Explain any new dependencies and why they are needed.

Start by checking the project structure and identifying anything missing from the setup. Do not change any files until you have explained what you found.
REDDIT STORY-TO-VIDEO GENERATOR PROJECT HANDOVER, ARCH LINUX REINSTALL
GUIDE, AND LOCAL LLM INSTRUCTIONS

PURPOSE This document explains my project, how to back it up, how to
reinstall it on Arch Linux, and how a local LLM should help me maintain
it. Treat details as historical context and verify the actual repository
before making changes.

1.  PROJECT GOAL

I am building a local AI-powered Reddit-style story-to-video generator
based on RedditVideoMakerBot. I want story generation to run locally
through Ollama. I do not want normal operation to depend on paid OpenAI
API calls or an OpenAI API key.

The pipeline generates or accepts a story, turns it into narration,
combines it with background video and music, and renders a finished
video. I may change local LLM models, so keep model names and endpoints
configurable where practical.

2.  COMPUTER AND ENVIRONMENT

Operating system: Arch Linux Project directory:
/home/blou/RedditVideoMakerBot Python virtual environment: venv/
Previously used local LLM runtime: Ollama Previously used model:
llama3.2 Ollama endpoint: http://localhost:11434

Hardware: - AMD Radeon RX 580 8GB - AMD Ryzen 5 5500 - No NVIDIA GPU or
CUDA

Important technical history: - Use FFmpeg libx264 CPU encoding as the
known safe option. - Previous VAAPI/hardware encoding attempts caused
GPU hangs, timeouts and resets. - Vulkan scaling was slower than CPU
scaling in previous tests. - The installed ONNX Runtime did not provide
a usable ROCm provider for this RX 580. - Use python -m pip, not bare
pip, because bare pip previously targeted a different system Python. -
The virtual environment has been named venv, not .venv.

3.  IMPORTANT PROJECT FILES

-   gen_story.py: generates original stories using local Ollama and
    writes the fixture.
-   make_style_guide.py: analyses example stories and creates a style
    guide.
-   story_generation/story_style_guide.txt: writing-style guidance used by the generator.
-   story_generation/examples/stories/: example stories.
-   paste_story.py: accepts a pasted story, writes the fixture and runs
    the fake pipeline.
-   run_fake.py: runs the video pipeline using a local fixture instead
    of fetching Reddit.
-   tests/fixtures/fake_thread.json: fake Reddit thread/story fixture.
-   config.toml: project configuration; inspect for secrets before
    committing.
-   TTS/: text-to-speech integrations, including Kokoro.
-   video_creation/: video rendering, background handling and final
    audio/video assembly.
-   video_creation/data/videos.json: previously created containing [];
    check whether it is still needed.
-   songs/: background music.
-   assets/kokoro/: Kokoro model and voice data.

Do not assume every path still exists. Inspect the current repository.

4.  STORY GENERATION REQUIREMENTS

Previous intended behaviour for gen_story.py: - Generate stories locally
through Ollama’s HTTP API. - Use story_generation/story_style_guide.txt as writing
guidance. - Do not append full example stories to the generation
prompt. - Use story_generation/examples/stories/ as style inspiration only, not plots to copy. -
Avoid copying characters, relationships, settings, events, event
sequences, twists or endings. - Invent genuinely different premises, not
just different names or objects. - Keep a mixture of funny and serious
stories, previously weighted about 80% comedy and 20% serious. - Story
length must be 301–799 words, targeting 500–700. - Output exactly two
short comments, each under 200 characters. - Write output to
tests/fixtures/fake_thread.json. - Validate JSON, comment count and word
count; retry if invalid. - A topic argument may be supplied on the
command line.

A previous generator copied the plot of one example story. The intended
fix was to stop sending full example stories as templates and instead
send a separate style guide. Preserve this separation. Inspect the
current gen_story.py before editing; do not assume a proposed
replacement was installed.

5.  TEXT-TO-SPEECH: KOKORO

Kokoro has been integrated into TTS.

Previously used files: - assets/kokoro/kokoro-v1.0.onnx (full precision,
approximately 326 MB) - assets/kokoro/voices-v1.0.bin (approximately 27
MB) - assets/kokoro/kokoro-v1.0.int8.onnx (approximately 114 MB)

The int8 model previously failed with an ONNX Runtime ConvInteger
NOT_IMPLEMENTED error. The full-precision model worked, so prefer it
unless another model is tested successfully.

Previously used settings: - Voice: am_adam - Language: en-us - Speed:
1.08

Kokoro was registered in video_creation/voices.py as “Kokoro”:
KokoroTTS. The project configuration was changed to use Kokoro as the
default voice.

A title TTS call in TTS/engine_wrapper.py was previously replaced with a
tiny silent MP3 generated through FFmpeg, fixing an unwanted spoken
title. The title card was also removed from the story-mode method 1
branch in video_creation/final_video.py. Do not undo these changes
without checking why they were made.

A pronunciation preprocessor in TTS/Kokoro.py previously handled some
common abbreviations and converted “St.” to “Saint”. Inspect before
changing it.

6.  BACKGROUND VIDEO AND MUSIC

Background music requirements: - Randomly select one instrumental track
per video from songs/. - Previously used tracks: songs/hey kids.mp3 and
songs/numbers.mp3. - Loop music to the narration duration. - Keep music
quiet, approximately volume 0.15. - Do not obscure or alter narration. -
Final video should end with the narration, not continue for the full
background-video duration.

A custom merge_background_audio function was previously added to
video_creation/final_video.py. It selected a random song, looped it with
FFmpeg, applied volume 0.15 and mixed it with narration using amix with
duration=“first”. Check the current implementation before changing it.

A previous duration issue involved background video of roughly 319
seconds and narration of roughly 72 seconds. Final muxing must end with
the narration. Do not accidentally shorten background preparation; apply
appropriate shortest-stream behaviour to the final mux.

Background extraction history: - Some source clips used AV1. -
Stream-copy extraction failed and produced a tiny output with no usable
streams. - Re-encoding the selected clip to H.264 with libx264 was the
intended workaround. - A previous background.py edit needed
import ffmpeg; without it, a NameError occurred. - Check current code
and imports before editing.

Previous random segment selection chose a valid random start point in
the source video. Do not replace working random selection without
reason.

Music licensing: - Do not assume music can be redistributed in Git. - If
tracks are not licensed for redistribution, keep them out of Git and
document that users must supply their own licensed music.

7.  PERFORMANCE NOTES

Historical tests: - Disabling extra audio reduced a render from about
22m20s to 16m34s. - A faster x264 preset reduced a render to about
14m6s. - CPU FFmpeg re-encoding was needed for some AV1 background
clips. - RX 580 hardware encoding was unstable; libx264 is the known
safe option. - Vulkan scaling was slower than CPU scaling in previous
tests.

These are historical measurements, not guaranteed current performance.

8.  BACK UP BEFORE REINSTALLING ARCH

DO NOT WIPE THE CURRENT SYSTEM UNTIL THE BACKUP HAS BEEN VERIFIED.

Run on the existing system:

cd /home/blou/RedditVideoMakerBot
source venv/bin/activate

mkdir -p /home/blou/local-video-maker-clean/docs/reinstall-backup

python --version > /home/blou/local-video-maker-clean/docs/reinstall-backup/python-version.txt
python -m pip freeze > /home/blou/local-video-maker-clean/docs/reinstall-backup/requirements-lock.txt
pacman -Qqe > /home/blou/local-video-maker-clean/docs/reinstall-backup/arch-packages.txt
ollama list > /home/blou/local-video-maker-clean/docs/reinstall-backup/ollama-models.txt
git status --short --branch > /home/blou/local-video-maker-clean/docs/reinstall-backup/git-status.txt

deactivate

Copy the entire docs/reinstall-backup directory to an external drive or
another safe location. Do not rely only on GitHub.

Also back up: - Source code and project changes. - config.toml, after
checking it for secrets. - story_generation/story_style_guide.txt and story_generation/examples/stories/. -
tests/fixtures/fake_thread.json. - songs/, if the music can legally be
backed up and redistributed. - assets/kokoro/ model and voice files. -
Any local assets not downloaded automatically. - Custom configuration
and scripts.

The Python lock file does not back up model weights, music, system
packages or project data.

9.  PRIVATE GITHUB BACKUP

The intended GitHub repository is PRIVATE.

Before committing: - Check for API keys, passwords, tokens and
credentials. - Do not commit .env files or secrets. - Do not commit
venv/. - Do not commit generated videos or temporary render files. -
Decide whether large model files should be stored separately. - Check
music licensing. - Keep an independent backup; private GitHub is not
enough by itself.

Suggested .gitignore if the repository does not already have one:

venv/ .venv/ pycache/ *.py[cod] .pytest_cache/

.env .env. .key secrets/ config.local.toml

assets/temp/ results/ .mp4 .mkv .mov .wav *.webm

.onnx .safetensors *.gguf

Do not blindly overwrite an existing .gitignore. The example does not
ignore all MP3 files because songs/ may contain project music. Decide
based on licensing and size.

When the clean clone is ready for its first commit, and after checking the
staged files:

cd ~/local-video-maker-clean
git status --short --branch
git remote -v

Stage only the reviewed project files when ready, using their explicit paths:

git add path/to/reviewed-file
git status

Inspect the staged file list carefully before committing. Only after
the staged files have been reviewed and approved:

git commit -m "Initial project backup"
git push

The repository already has an origin remote because it was cloned
from GitHub. Check git remote -v before changing any remote settings.

10. REINSTALL ARCH LINUX

After reinstalling Arch, update the system and install the main
packages:

sudo pacman -Syu
sudo pacman -S --needed git uv ffmpeg ollama yt-dlp base-devel

The AMD graphics packages previously tested were:

sudo pacman -S --needed mesa vulkan-radeon libva-mesa-driver mesa-vdpau

These are optional starting points. The working video pipeline uses
CPU-based FFmpeg encoding with libx264. Do not assume AMD hardware
encoding works on the RX 580.

Clone the private repository:

cd ~
git clone YOUR_PRIVATE_GITHUB_REPOSITORY_URL local-video-maker-clean
cd ~/local-video-maker-clean

Restore docs/reinstall-backup/ from your external backup if necessary.

Create a Python 3.10.22 environment using uv:

uv python install 3.10.22
uv venv --python 3.10.22 venv
uv pip install --python venv/bin/python -r requirements.txt

Verify the environment:

uv pip check --python venv/bin/python

If installation fails because Arch, Python or package versions have
changed, diagnose the error before changing versions or dependencies.

Enable Ollama:

sudo systemctl enable --now ollama

Pull the previous model if still wanted:

ollama pull llama3.2

If using a different local model, pull that model instead. Check
installed models:

ollama list

Restore the Kokoro model and voice files into assets/kokoro/.
These model files are excluded from Git because of their size.

Music files in songs/ are excluded from Git until their
redistribution rights have been confirmed. Keep local copies backed
up separately if you want to retain them after cloning the repository.

Background videos are downloaded automatically by yt-dlp when a
selected background video is missing. The Minecraft background uses
the configured bbswitzer source. It is not stored in Git. The video
is downloaded into assets/backgrounds/video/ when needed.

If a download fails, check the YouTube URL in
utils/background_videos.json and the installed yt-dlp version.

Test:

python gen_story.py "A strange neighbour"

Render the test video:

python run_fake.py

Installing dependencies does not prove the full pipeline works.
Generate a test story, render a test video, and inspect the result.

11. LOCAL LLM PROJECT INSTRUCTIONS

Create and maintain PROJECT_CONTEXT.md in the project root. Supply it to
the local LLM at the start of a new session.

The local LLM must: - Read PROJECT_CONTEXT.md before suggesting
changes. - Inspect the actual repository and current file contents
before editing. - Treat this document as context, but verify current
state. - Not assume the project is in its original RedditVideoMakerBot
state. - Prefer local Ollama models. - Not add OpenAI API calls, cloud
LLM dependencies, subscriptions or paid services unless I explicitly
ask. - Keep the project local-first. - Preserve working features. - Not
rewrite large files without explaining why. - Ask me to show unknown
file contents before editing, unless it can inspect them itself. - Give
one troubleshooting step at a time. - Provide complete terminal-ready
commands. - For Python changes, provide complete file-writing commands
in this format:

cat > filename.py <<'PY'
[complete Python file]
PY

-   Never provide isolated Python snippets that require me to manually
    find and edit lines.
-   Briefly explain each command.
-   Wait for command output before claiming success or continuing
    diagnostics.
-   Diagnose the actual error before proposing a fix.
-   Explain new dependencies and why they are needed.
-   Track changed files and decisions so work can continue across
    sessions.
-   Never expose secrets in logs, prompts, code or Git commits.

12. FIRST PROMPT TO GIVE THE LOCAL LLM

“You are helping me develop my Reddit story-to-video generator.

First, read the entire PROJECT_CONTEXT.md file in the project directory.
Treat it as the project’s instructions and background information.

Then inspect the actual project files before suggesting changes. Do not
assume that the project is in its original state.

I want you to act as a careful coding assistant: - Understand the
existing code before modifying it. - Preserve features that already
work. - Give me complete, copy-and-paste-ready terminal commands. - For
Python changes, provide complete cat > filename.py <<'PY' commands. -
Work through problems one step at a time. - Use local Ollama models
rather than paid cloud AI APIs. - Explain any new dependencies and why
they are needed.

Start by checking the project structure and identifying anything missing
from the setup. Do not change any files until you have explained what
you found.”

13. FUTURE SETUP SCRIPT

After the current environment is backed up and the repository inspected,
create a setup.sh script to automate a fresh installation.

It should eventually: - Install required Arch system packages. - Create
the Python virtual environment. - Install project Python dependencies. -
Enable or explain how to start Ollama. - Pull or select the chosen local
model. - Create required data directories. - Check for Kokoro model and
voice files. - Explain where users should put their own licensed music
and background assets. - Run dependency and configuration checks.

Do not write setup.sh by guessing. First inspect imports, configuration,
asset paths and the saved requirements file. Make it safe to rerun and
avoid overwriting user data.

14. FINAL CHECKLIST

Before reinstalling:

[ ] Save docs/reinstall-backup/requirements-lock.txt.
[ ] Save docs/reinstall-backup/python-version.txt.
[ ] Save docs/reinstall-backup/arch-packages.txt.
[ ] Save docs/reinstall-backup/ollama-models.txt.
[ ] Copy docs/reinstall-backup/ to an external drive.
[ ] Back up all source code and project changes.
[ ] Back up story_generation/story_style_guide.txt.
[ ] Back up story_generation/examples/stories/.
[ ] Back up Kokoro model and voice files.
[ ] Back up licensed music and other required assets.
[ ] Check config.toml and tracked files for secrets.
[ ] Check Git staged files before committing.
[ ] Verify the private GitHub repository contains the code.
[ ] Verify the independent external backup can be read.

After reinstalling:

[ ] Install Arch system packages.
[ ] Clone the private repository.
[ ] Restore the backup folder and local assets.
[ ] Create the Python virtual environment.
[ ] Install Python requirements.
[ ] Start Ollama and install the selected model.
[ ] Restore Kokoro model and voice files.
[ ] Restore music and background assets.
[ ] Run gen_story.py.
[ ] Run run_fake.py.
[ ] Inspect the generated video and audio.

END OF PROJECT HANDOVER
⋮⋮
⋮⋮
