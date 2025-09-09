"""
Usage:
1) Install uv: https://docs.astral.sh/uv/getting-started/installation
2) Put this file (main.py) in a new folder.
3) Download both files into the same folder:
   - https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
   - https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
4) Run:
   uv venv --seed -p 3.12
   # Windows PowerShell:
   .venv\Scripts\Activate.ps1
   # macOS/Linux:
   # source .venv/bin/activate
   uv pip install -U kokoro-onnx soundfile espeakng
   uv run main.py
"""

import soundfile as sf
from g2p_en import G2p
import os

from kokoro_onnx import Kokoro
from kokoro_onnx.tokenizer import Tokenizer

# Init G2P via g2p_en (English)
g2p = G2p()


def text_to_ipa(t: str) -> str:
    # g2p_en returns a list of phonemes; Kokoro expects a space-separated string
    return " ".join(g2p(t))


# Init Kokoro
kokoro = Kokoro("kokoro-v1.0.onnx", "voices-v1.0.bin")
tokenizer = Tokenizer()

# Text → Kokoro phonemes
text = "Misaki is a G2P engine designed for Kokoro models."
phonemes = tokenizer.phonemize(text, lang="en-us")
print("Phonemes:", phonemes)

# Synthesize (pass IPA, so is_phonemes=True)
# List available voices
voices = kokoro.get_voices()
print(f"Available voices ({len(voices)}):", voices)

samples, sr = kokoro.create(phonemes, voice="bf_emma", is_phonemes=True)


# make a folder sound
os.makedirs("sounds", exist_ok=True)

# Save
sf.write("sounds/audio.wav", samples, sr)
print("Created sounds/audio.wav")
