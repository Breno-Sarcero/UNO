# Changelog

Todas as decisões técnicas e de produto relevantes deste projeto são registradas aqui, em ordem cronológica reversa.

## 2026-07-02

### Arquitetura
- Definido o modelo de dispositivo fino + servidor local: um ESP32 (escolhido por possuir WiFi e capacidade de processamento de áudio, ao contrário de placas como Arduino Uno/Nano) atua como boca e orelha do assistente, enquanto um servidor local concentra todo o processamento pesado — mesmo modelo adotado pela Alexa.
- Adotado como referência de protocolo para a comunicação ESP32 ↔ servidor o projeto open-source Wyoming Satellite / ESPHome Voice Assistant, utilizado pelo Home Assistant, que já resolve o streaming de áudio nesse cenário.

### Hardware e modelo de linguagem
- Hardware do servidor definido: notebook Acer Nitro 5 (Intel i5 12ª geração, GTX 1650 4GB VRAM, 16GB RAM, 2.5TB de armazenamento).
- Avaliado que essa configuração (4GB VRAM + 16GB RAM) viabiliza a execução local de modelos de 7 a 8 bilhões de parâmetros quantizados (Q4), com offload combinado de GPU e CPU via Ollama. Modelos de 3B (ex.: Llama 3.2 3B) ficam como alternativa mais leve caso o desempenho de 7-8B seja insuficiente. Modelos acima de 70B foram descartados por inviabilidade de hardware.
- Modelos candidatos para o papel de LLM principal: Llama 3.1 8B Instruct e Qwen2.5 7B Instruct — este último com melhor suporte nativo a tool-calling, relevante para a decisão de ações (ex.: abrir Spotify, criar alarme).
- Esclarecido que "treinar" o assistente não envolve fine-tuning de pesos (inviável nesse hardware para modelos de 7-8B nesta fase). O comportamento é ajustado via system prompt/regras em texto combinado a tool-calling, em que o modelo decide qual função chamar e o servidor a executa. Fine-tuning leve (LoRA) sobre um modelo menor (3B) é considerado viável como evolução futura, não como ponto de partida.

### Stack do servidor
- Linguagem do servidor definida como Python, por ser o ecossistema com melhor suporte nativo às ferramentas de IA local (Ollama, faster-whisper, Piper) e por reaproveitar experiência prévia com FastAPI.
- O servidor é desenhado como serviço/API local (comunicação via HTTP/WebSocket), sem necessidade de interface gráfica própria nesta fase — a decisão de empacotamento em aplicação com janela é tratada separadamente.
- Stack definida: Ollama (LLM), faster-whisper (STT), Piper (TTS), openWakeWord (wake word).

### Escopo e ordem de implementação (MVP)
- Definida a ordem de desenvolvimento do MVP: primeiro validar o loop texto → decisão → ação com um conjunto pequeno de ferramentas (ex.: alarme, Spotify), sem nenhum componente de voz. Só depois disso são adicionados STT e TTS, e a camada de wake word é a última a ser incorporada.
- Escopo da v1 restrito a assistente de voz/chat — análise de imagem ou arquivo fica fora desta versão, mantendo o conjunto de ferramentas e o modelo mais simples.

### Interface
- Definida a interface principal como uma esfera pulsante e brilhante (orbe de IA, referência visual a assistentes como Siri e JARVIS), com três estados — ocioso/ouvindo, pensando e falando — controlados via WebSocket pelo backend.
- A troca de estados é simplificada para esses três estágios fixos, em vez de análise em tempo real da forma de onda do áudio, priorizando velocidade de implementação; evolução para um modo audio-reativo fica como possibilidade futura.
- O histórico de conversa é exibido em um painel de chat sobreposto à tela principal, não como uma tela separada.
- Stack de interface definida como HTML/CSS/Canvas, servida pelo mesmo backend em Python/FastAPI.

### Empacotamento
- Definido o fluxo de empacotamento em três etapas: (1) desenvolvimento via `localhost` no navegador, para iteração rápida; (2) empacotamento com `pywebview`, reaproveitando o mesmo HTML/CSS/JS em uma janela nativa (alternativa avaliada: Electron); (3) geração de executável com PyInstaller.
- Confirmado que o uso de `pywebview` não duplica a implementação da interface — é o mesmo código de front-end, apenas embalado em uma janela nativa em uma etapa posterior. Estrutura de pastas sugerida: `frontend/` (HTML/CSS/JS), `backend/` (FastAPI), `app.py` (ponto de entrada do pywebview).

### Repositório
- Definido que o projeto será open source, com este `CHANGELOG.md` e o `README.md` como documentação pública do progresso técnico.
