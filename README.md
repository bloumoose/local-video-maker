# Local Video Maker

A local-first AI video generator that turns stories into short-form videos using locally hosted AI models.

The project generates a story, converts it into spoken narration, creates captions and combines everything with background footage to produce a finished video.

## Features

- **Local story generation:** Uses Ollama to generate stories without requiring paid OpenAI API calls.
- **Text-to-speech:** Uses Kokoro ONNX for narration.
- **Automatic captions:** Uses Faster-Whisper to generate captions from the narration.
- **Video rendering:** Uses FFmpeg and MoviePy to combine narration, captions and background footage.
- **Background footage:** Downloads background videos when needed.
- **CLI workflow:** Designed to run from the terminal without the graphical interface.

## Requirements

The project is designed for Linux, particularly Arch Linux.

Main requirements:

- Python 3.10.22
- Git
- uv
- FFmpeg
- Ollama
- yt-dlp

The project also uses Python dependencies listed in `requirements.txt`.

## Installation

### 1. Install system dependencies

On Arch Linux:

```bash
sudo pacman -Syu
sudo pacman -S --needed git uv ffmpeg ollama yt-dlp base-devel
```

### 2. Download the repository

Clone the repository:

```bash
git clone https://github.com/bloumoose/local-video-maker.git
cd local-video-maker
```

### 3. Install Python dependencies

Run the installer:

```bash
chmod +x install.sh
./install.sh
```

Activate the virtual environment:

```bash
source venv/bin/activate
```

### 4. Set up Ollama

Enable and start Ollama:

```bash
sudo systemctl enable --now ollama
```

Download the story-generation model:

```bash
ollama pull llama3.2
```

Check that the model is installed:

```bash
ollama list
```

The project uses Ollama locally for story generation.

### 5. Restore Kokoro model files

The Kokoro model and voice-weight files are not included in the Git repository because of their size.

Restore the required files into:

```text
assets/kokoro/
```

## Running the project

### Generate a story

With the virtual environment activated:

```bash
python gen_story.py "A strange neighbour"
```

Replace the example prompt with your own story idea.

### Test the video pipeline

Run:

```bash
python run_fake.py
```

This uses the example Reddit thread stored in:

```text
tests/fixtures/fake_thread.json
```

It allows the video pipeline to be tested without fetching a real Reddit post.

## Project structure

```text
local-video-maker/
├── assets/
│   └── kokoro/
├── docs/
├── fonts/
├── reddit/
├── story_generation/
│   └── examples/
│       └── stories/
├── tests/
│   └── fixtures/
├── tools/
├── TTS/
├── utils/
├── video_creation/
├── gen_story.py
├── main.py
├── run_fake.py
├── install.sh
├── requirements.txt
└── PROJECT_CONTEXT.md
```

## Hardware and performance

The project has been tested on an AMD Radeon RX 580 8GB system.

Video encoding currently uses FFmpeg's `libx264` CPU encoder because previous AMD hardware-encoding attempts were unreliable.

Performance will depend on the computer and the models being used.

## Large files and excluded assets

The following are excluded from Git:

- Kokoro model weights.
- Kokoro voice weights.
- Downloaded background videos.
- Local MP3 files in `songs/`.
- Local test recordings.

These files may need to be restored separately when setting up the project on another computer.

## Development

Project-specific setup information, troubleshooting notes and development rules are documented in:

```text
PROJECT_CONTEXT.md
```

The project is intended to remain local-first. Paid API dependencies should not be introduced without explicit approval.
