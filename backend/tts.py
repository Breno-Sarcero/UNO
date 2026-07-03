import wave
from pathlib import Path

from piper import PiperVoice

MODEL_PATH = Path(__file__).parent.parent / "models" / "piper" / "voz.onnx"

_voice = PiperVoice.load(str(MODEL_PATH))


def sintetizar(texto: str, caminho_saida: str) -> None:
    with wave.open(caminho_saida, "wb") as wav_file:
        _voice.synthesize_wav(texto, wav_file)
