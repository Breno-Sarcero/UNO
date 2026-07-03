from faster_whisper import WhisperModel

_model = WhisperModel("small", device="cpu", compute_type="int8")


def transcrever(caminho_audio: str) -> str:
    segmentos, _ = _model.transcribe(caminho_audio, language="pt")
    return " ".join(segmento.text.strip() for segmento in segmentos).strip()
