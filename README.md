# free automatic local ai short maker

## what it does

this is a linux tool which uses ollama (llm), faster-whisper(captions), kokoro(tts) and ffmpeg)(video rendering) to create 1 - 2 minute long videos to post on places like instagram and tiktok.

it does this by making ollama generate a script based on a randomly selected topic, this script is then put through kokoro which creates the narration, that narration is then put through faster-whisper which creates captions, music is then added on top of this and then finally ffmpeg puts it all together and adds a background.

## requirements

i have not tested this on anything other than my computer which uses arch linux

it needs:

python 3.10.22, uv, ollama, ffmpeg, gitl
i also recomend at least 8gb of vram

## installation

#### 1.) install dependencies

> sudo pacman -Syu --needed uv ollama ffmpeg git
> 
> uv python install 3.10.22


##### 1.1) clone the repo and cd into it

> git clone https://github.com/bloumoose/local-video-maker.git
> cd local-video-maker

#### 2.) run the installer

> ./install.sh

#### 3.) enable ollama and download the model

> sudo systemctl enable --now ollama
> ollama pull llama3.2

#### 4.) add kokoro files

the kokoro files arent added in this repo because they are big files so add them to

> assets/kokoro/ 

#### 5.) activate venv

> source venv/bin/activate

## usage

#### generating a story from a prompt

> python gen_story.py "a wierd neighbour"

#### testing if everything works

> python run_fake.py

#### pasting in a story youve written or found

> paste_story.py

## extra

i have a life so if there is any issues i probably wont fix them for weeks

