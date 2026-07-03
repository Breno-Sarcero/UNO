import json

import ollama

from .tools import REGISTRY, SCHEMAS

MODEL = "qwen2.5:7b-instruct"

SYSTEM_PROMPT = (
    "Você é UNO, um assistente pessoal local. Responda em português do Brasil, "
    "de forma direta e curta. Quando o pedido do usuário corresponder a uma das "
    "ferramentas disponíveis, chame a ferramenta em vez de apenas descrever a ação."
)


def _executar_tool_call(tool_call) -> dict:
    nome = tool_call["function"]["name"]
    argumentos = tool_call["function"].get("arguments") or {}
    if isinstance(argumentos, str):
        argumentos = json.loads(argumentos)

    funcao = REGISTRY.get(nome)
    if funcao is None:
        resultado = f"Ferramenta desconhecida: {nome}"
    else:
        resultado = funcao(**argumentos)

    return {"role": "tool", "content": str(resultado)}


def responder(historico: list) -> str:
    """Envia o histórico de mensagens ao modelo, executa as tools que ele pedir
    e retorna a resposta final em texto para o usuário."""
    resposta = ollama.chat(model=MODEL, messages=historico, tools=SCHEMAS)
    mensagem = resposta["message"]

    tool_calls = mensagem.get("tool_calls")
    if not tool_calls:
        historico.append(mensagem)
        return mensagem["content"]

    historico.append(mensagem)
    for tool_call in tool_calls:
        historico.append(_executar_tool_call(tool_call))

    resposta_final = ollama.chat(model=MODEL, messages=historico)
    historico.append(resposta_final["message"])
    return resposta_final["message"]["content"]
