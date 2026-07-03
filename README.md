# UNO

UNO é um assistente pessoal de voz e chat, no estilo Alexa, projetado para rodar inteiramente em hardware próprio — sem custo de API, sem dependência de serviços em nuvem pagos. O único custo operacional é energia elétrica e conexão de internet doméstica.

## Status do projeto

**Fase de planejamento e definição de arquitetura.** Nenhuma linha de código do assistente foi escrita ainda. Este repositório documenta as decisões técnicas tomadas até aqui e serve como ponto de partida para a implementação. Não há instruções de instalação porque não há, no momento, nada para instalar.

## Visão geral da arquitetura

O sistema segue o mesmo modelo da Alexa: um dispositivo físico fino (boca/orelha) captura áudio e se comunica com um servidor local (cérebro) responsável por todo o processamento pesado.

- **Dispositivo (edge):** ESP32 com microfone I2S e speaker, conectado via WiFi. Captura o áudio do usuário e reproduz a resposta do assistente.
- **Servidor (processamento):** notebook local (Acer Nitro 5 — Intel i5 12ª geração, GTX 1650 4GB VRAM, 16GB RAM) executa o pipeline completo:
  1. **STT** (speech-to-text) — transcreve o áudio recebido do dispositivo.
  2. **LLM** (decisão) — interpreta a intenção e decide qual ação executar, via tool-calling.
  3. **Execução da ação** — o servidor executa a ferramenta escolhida pelo modelo (ex.: criar alarme, abrir Spotify).
  4. **TTS** (text-to-speech) — converte a resposta em áudio e a envia de volta ao dispositivo.

Como referência de protocolo para a comunicação ESP32 ↔ servidor, o projeto estuda e pretende reaproveitar conceitos do **Wyoming Satellite / ESPHome Voice Assistant** (usado pelo Home Assistant), que já resolve o streaming de áudio nesse cenário.

## Stack técnica

| Camada | Tecnologia |
|---|---|
| Servidor / API | Python + FastAPI (HTTP/WebSocket) |
| LLM local | Ollama — candidatos: Llama 3.1 8B Instruct ou Qwen2.5 7B Instruct (quantizados Q4) |
| STT | faster-whisper |
| TTS | Piper |
| Wake word | openWakeWord |
| Front-end | HTML/CSS/Canvas, servido pelo próprio backend FastAPI |

**Sobre "treinar" o assistente:** não se trata de fine-tuning dos pesos do modelo (inviável para 7-8B no hardware disponível). O comportamento é ajustado via system prompt/regras em texto e tool-calling — o LLM decide qual função chamar (ex.: "abrir Spotify", "criar alarme") e o servidor a executa.

## Interface

A tela principal exibe uma esfera ("orbe") pulsante e brilhante, no estilo de assistentes de IA (referência visual: Siri, JARVIS), com três estados visuais controlados via WebSocket pelo backend:

- Ocioso / ouvindo
- Pensando
- Falando

Um painel de chat sobreposto pode ser aberto para exibir o histórico da conversa, sem substituir a tela principal.

## Escopo da v1

O escopo inicial é deliberadamente restrito a assistente de voz/chat. Análise de imagem ou arquivo está fora do escopo desta versão.

## Empacotamento (fases futuras)

O empacotamento em aplicação desktop é planejado, mas não é o foco inicial:

1. Desenvolvimento via `localhost` no navegador (iteração rápida com DevTools).
2. Empacotamento com `pywebview` — janela nativa reaproveitando o mesmo HTML/CSS/JS (alternativa avaliada: Electron).
3. Geração de executável (`.exe`) com PyInstaller.

## Roadmap / próximos passos (ordem de MVP)

1. **Loop texto → decisão → ação**, sem voz nenhuma: validar o LLM decidindo e executando 1-2 ferramentas simples (ex.: criar alarme, abrir Spotify).
2. **STT/TTS**: adicionar reconhecimento e síntese de voz somente após o loop de decisão estar validado.
3. **Wake word e integração física**: por último, adicionar detecção de palavra de ativação (openWakeWord) e a integração real com o dispositivo ESP32.

Histórico detalhado de decisões técnicas em [CHANGELOG.md](./CHANGELOG.md).
