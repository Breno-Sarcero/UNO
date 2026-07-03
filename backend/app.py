import base64
import tempfile
from pathlib import Path

from fastapi import FastAPI, UploadFile
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from backend.llm import SYSTEM_PROMPT, responder
from backend.stt import transcrever
from backend.tts import sintetizar

FRONTEND_DIR = Path(__file__).parent.parent / "frontend"

app = FastAPI()
app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")

historico = [{"role": "system", "content": SYSTEM_PROMPT}]


@app.get("/")
def index():
    return FileResponse(FRONTEND_DIR / "index.html")


@app.post("/api/conversar")
async def conversar(audio: UploadFile):
    with tempfile.NamedTemporaryFile(suffix=".webm", delete=False) as entrada:
        entrada.write(await audio.read())
        caminho_entrada = entrada.name

    transcricao = transcrever(caminho_entrada)
    Path(caminho_entrada).unlink(missing_ok=True)

    if not transcricao:
        return {"transcricao": "", "resposta": "", "audio_base64": ""}

    historico.append({"role": "user", "content": transcricao})
    resposta = responder(historico)

    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as saida:
        caminho_saida = saida.name
    sintetizar(resposta, caminho_saida)
    audio_bytes = Path(caminho_saida).read_bytes()
    Path(caminho_saida).unlink(missing_ok=True)

    return {
        "transcricao": transcricao,
        "resposta": resposta,
        "audio_base64": base64.b64encode(audio_bytes).decode("ascii"),
    }
