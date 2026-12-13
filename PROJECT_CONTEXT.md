# Local Video Maker — Project Context

## 1. Project purpose

This is a customised, local-first Reddit-style story-to-video generator.

It uses:
- Ollama for locally generated stories.
- Kokoro ONNX for narration.
- Faster-Whisper for captions.
- FFmpeg and MoviePy for video rendering.

The goal is to avoid paid OpenAI API calls and keep story generation local.

## 2. Repository locations

- Working repository: /home/blou/local-video-maker-clean
- Original project: /home/blou/RedditVideoMakerBot
- Private GitHub repository: https://github.com/bloumoose/local-video-maker
- Recovery backup: /home/blou/local-video-maker-restructure-backup-20261211-165513

Only work in the clean repository. Do not modify the original project.

## 3. Hardware and environment

- Arch Linux
- AMD Radeon RX 580 8GB
- AMD Ryzen 5 5500
- No NVIDIA GPU or CUDA
- Python 3.10.22 managed with uv
- Ollama running locally at http://localhost:11434

The working video pipeline uses CPU-based FFmpeg encoding with libx264. Previous AMD hardware-encoding attempts caused hangs, timeouts or resets.

## 4. Main dependencies

Important dependencies include:

- kokoro-onnx==0.6.1
- soundfile==0.14.0
- faster-whisper==1.2.1
- PRAW
- MoviePy
- FFmpeg
- Ollama

The Python environment is stored in venv/.

Use uv to manage packages. The environment does not necessarily include pip.

Install dependencies:

    uv pip install --python venv/bin/python -r requirements.txt

Check dependencies:

    uv pip check --python venv/bin/python

## 5. Project structure

Important files and directories:

- gen_story.py — local story generation.
- run_fake.py — fake-thread video testing.
- main.py — main application.
- install.sh — dependency installer.
- story_generation/ — story style guide and example stories.
- tools/ — helper scripts.
- tests/fixtures/ — test data.
- TTS/ — narration engines.
- video_creation/ — video rendering and captions.
- assets/ — project assets and Kokoro files.
- songs/ — local music files.
- docs/ — documentation and recovery material.
- output/ — generated output.

The story style guide is at:
story_generation/story_style_guide.txt

Example stories are at:
story_generation/examples/stories/

The fake Reddit thread is at:
tests/fixtures/fake_thread.json

## 6. Local installation

Install the main Arch packages:

    sudo pacman -Syu
    sudo pacman -S --needed git uv ffmpeg ollama yt-dlp base-devel

Run the project installer:

    cd ~/local-video-maker-clean
    ./install.sh

Activate the environment:

    source venv/bin/activate

Enable Ollama:

    sudo systemctl enable --now ollama

The previously used local model is llama3.2.

Check installed models:

    ollama list

If the model is missing:

    ollama pull llama3.2

Kokoro model and voice files must be restored separately into assets/kokoro/. They are excluded from Git because of their size.

## 7. Testing the project

Generate a test story:

    python gen_story.py "A strange neighbour"

Run the fake-thread video pipeline:

    python run_fake.py

run_fake.py uses tests/fixtures/fake_thread.json instead of fetching a real Reddit post. It uses local story images and avoids the normal Reddit-fetching and background-audio steps.

A complete test video has previously been generated successfully:

results/test/I lived ten years of another life while unconscious.mp4

The pipeline has worked with Kokoro narration and CPU-based FFmpeg encoding.

After changes, inspect the generated video rather than assuming a successful script exit means the result is correct.

## 8. Known issues and limitations

- Use CPU-based FFmpeg encoding with libx264.
- Do not assume AMD hardware encoding works reliably on the RX 580.
- The attempted Kokoro int8 ONNX model failed because ONNX Runtime did not support the required ConvInteger operation. Use the standard Kokoro model.
- Earlier tests showed unnatural-sounding speech.
- Earlier tests showed captions with black backgrounds.
- Narration quality and caption appearance still need review and improvement.
- Background videos are downloaded when needed and are not stored in Git.
- Background video sources are configured in utils/background_videos.json.

## 9. Large files and music

These files are excluded from Git:

- Kokoro model weights.
- Kokoro voice weights.
- Downloaded background videos.
- MP3 files in songs/.

The music files are excluded until their redistribution rights have been confirmed. Keep local copies backed up separately.

Do not remove assets just to reduce repository size without checking whether the application uses them.

## 10. Development rules

1. Work only in /home/blou/local-video-maker-clean.
2. Do not modify /home/blou/RedditVideoMakerBot.
3. Do not edit README.md unless explicitly asked.
4. Keep the project local-first.
5. Do not introduce paid API dependencies without explicit approval.
6. Prefer small, tested changes over broad rewrites.
7. Inspect scripts before changing them.
8. After Python changes, run python -m py_compile on changed scripts.
9. Run relevant tests and inspect generated videos.
10. Do not delete files or features without checking their purpose.
11. Never expose or commit API keys, passwords or tokens.
12. Do not commit or push without the owner's explicit approval.

## 11. Terminal and Git preferences

- Provide complete, copy-and-paste-ready Bash commands.
- Work in manageable steps and check output before proceeding.
- The less pager is unavailable.
- Use GIT_PAGER=cat git diff or git --no-pager for Git output.
- Review all staged and unstaged changes before committing.
- Ask for separate approval before pushing to GitHub.

## 12. GitHub status and pre-upload checks

The intended remote is:

https://github.com/bloumoose/local-video-maker.git

The repository has been verified as private.

The project has been reorganised and staged for review. Do not assume it is ready to publish.

Before committing, check:

    git status --short
    git diff --check
    git diff --cached --check
    GIT_PAGER=cat git diff
    GIT_PAGER=cat git diff --cached
    git lfs ls-files

Review the staged and unstaged files for:

- API keys, passwords and other secrets.
- Local configuration files.
- Generated videos and temporary output.
- Large model files.
- Music and other assets with uncertain redistribution rights.
- Unnecessary backups or duplicate files.

Do not commit until the owner has reviewed the changes and explicitly approved the commit.

Ask for separate approval before pushing.
