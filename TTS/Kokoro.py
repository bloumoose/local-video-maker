import re
import subprocess
from pathlib import Path

import soundfile as sf
from kokoro_onnx import Kokoro as KokoroModel


def preprocess_text(text):
    # Expand abbreviations containing full stops first.
    replacements = {
        r'\be\.g\.': 'for example',
        r'\bi\.e\.': 'that is',
        r'\betc\.': 'etcetera',
        r'\bvs\.': 'versus',
        r'\bMr\.': 'Mister',
        r'\bMrs\.': 'Missus',
        r'\bMs\.': 'Miss',
        r'\bDr\.': 'Doctor',
        r'\bProf\.': 'Professor',
        r'\bRev\.': 'Reverend',
        r'\bJr\.': 'Junior',
        r'\bSr\.': 'Senior',
        r'\bSt\.': 'Saint',
    }

    for pattern, replacement in replacements.items():
        text = re.sub(pattern, replacement, text, flags=re.IGNORECASE)

    # Convert dotted initialisms: U.S.A. -> U S A
    def expand_dotted(match):
        letters = re.findall(r'[A-Za-z]', match.group())
        return ' '.join(letters)

    text = re.sub(
        r'\b(?:[A-Za-z]\.){2,}',
        expand_dotted,
        text
    )

    # Convert selected standalone initialisms into spoken letters.
    initialisms = {
        'EMP': 'E M P',
        'CPU': 'C P U',
        'GPU': 'G P U',
        'FBI': 'F B I',
        'CIA': 'C I A',
        'USA': 'U S A',
        'UK': 'U K',
        'NASA': 'N A S A',
        'AI': 'A I',
        'DNA': 'D N A',
        'BBC': 'B B C',
        'CEO': 'C E O',
        'ATM': 'A T M',
        'USB': 'U S B',
        'AD': 'A D',
        'BC': 'B C',
    }

    for abbreviation, spoken in initialisms.items():
        text = re.sub(
            rf'\b{abbreviation}\b',
            spoken,
            text,
            flags=re.IGNORECASE
        )

    return text


class KokoroTTS:
    def __init__(self):
        self.max_chars = 5000
        project_root = Path(__file__).resolve().parent.parent

        model_path = project_root / "assets/kokoro/kokoro-v1.0.onnx"
        voices_path = project_root / "assets/kokoro/voices-v1.0.bin"

        if not model_path.exists() or not voices_path.exists():
            raise FileNotFoundError("Kokoro model or voice file is missing.")

        self.tts = KokoroModel(str(model_path), str(voices_path))

    def run(self, text, filepath, random_voice=False):
        wav_path = f"{filepath}.wav"

        # Clean up abbreviations and titles before speech generation.
        spoken_text = preprocess_text(text)

        try:
            audio, sample_rate = self.tts.create(
                spoken_text,
                voice="am_adam",
                speed=1.08,
                lang="en-us",
            )

            sf.write(wav_path, audio, sample_rate)

            subprocess.run(
                [
                    "ffmpeg",
                    "-y",
                    "-hide_banner",
                    "-loglevel", "error",
                    "-i", wav_path,
                    "-codec:a", "libmp3lame",
                    "-q:a", "2",
                    filepath,
                ],
                check=True,
            )
        finally:
            if Path(wav_path).exists():
                Path(wav_path).unlink()
