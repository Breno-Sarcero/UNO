const orb = document.getElementById("orb");
const statusEl = document.getElementById("status");
const player = document.getElementById("player");
const chatPanel = document.getElementById("chat-panel");
const chatLog = document.getElementById("chat-log");
const toggleChatBtn = document.getElementById("toggle-chat");
const closeChatBtn = document.getElementById("close-chat");

const ESTADOS = ["ouvindo", "pensando", "falando"];
let mediaRecorder = null;
let audioChunks = [];
let gravando = false;

function setEstado(nome, texto) {
  orb.classList.remove(...ESTADOS);
  if (nome) orb.classList.add(nome);
  statusEl.textContent = texto;
}

function adicionarMensagem(autor, texto) {
  if (!texto) return;
  const bolha = document.createElement("div");
  bolha.className = `msg ${autor}`;
  bolha.textContent = texto;
  chatLog.appendChild(bolha);
  chatLog.scrollTop = chatLog.scrollHeight;
}

function base64ParaBlob(base64, mime) {
  const bytes = atob(base64);
  const buffer = new Uint8Array(bytes.length);
  for (let i = 0; i < bytes.length; i++) buffer[i] = bytes.charCodeAt(i);
  return new Blob([buffer], { type: mime });
}

async function iniciarGravacao() {
  if (gravando) return;
  try {
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
    mediaRecorder = new MediaRecorder(stream);
    audioChunks = [];
    mediaRecorder.ondataavailable = (e) => audioChunks.push(e.data);
    mediaRecorder.onstop = () => {
      stream.getTracks().forEach((track) => track.stop());
      enviarAudio(new Blob(audioChunks, { type: "audio/webm" }));
    };
    mediaRecorder.start();
    gravando = true;
    setEstado("ouvindo", "ouvindo...");
  } catch (erro) {
    setEstado(null, "não consegui acessar o microfone");
  }
}

function pararGravacao() {
  if (!gravando) return;
  gravando = false;
  mediaRecorder.stop();
  setEstado("pensando", "pensando...");
}

async function enviarAudio(blob) {
  const formData = new FormData();
  formData.append("audio", blob, "fala.webm");

  try {
    const resposta = await fetch("/api/conversar", { method: "POST", body: formData });
    const dados = await resposta.json();

    if (!dados.transcricao) {
      setEstado(null, "não entendi, segure e fale de novo");
      return;
    }

    adicionarMensagem("user", dados.transcricao);
    adicionarMensagem("uno", dados.resposta);

    if (dados.audio_base64) {
      player.src = URL.createObjectURL(base64ParaBlob(dados.audio_base64, "audio/wav"));
      setEstado("falando", "falando...");
      player.onended = () => setEstado(null, "segure para falar");
      await player.play();
    } else {
      setEstado(null, "segure para falar");
    }
  } catch (erro) {
    setEstado(null, "erro ao falar com o servidor");
  }
}

orb.addEventListener("pointerdown", (e) => {
  e.preventDefault();
  iniciarGravacao();
});
orb.addEventListener("pointerup", pararGravacao);
orb.addEventListener("pointerleave", () => {
  if (gravando) pararGravacao();
});

toggleChatBtn.addEventListener("click", () => chatPanel.classList.add("open"));
closeChatBtn.addEventListener("click", () => chatPanel.classList.remove("open"));
