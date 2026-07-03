from .alarme import criar_alarme
from .spotify import abrir_spotify, alternar_reproducao, musica_anterior, proxima_musica

# Schemas no formato esperado pelo tool-calling do Ollama.
# O nome de cada schema deve bater com o nome da função em REGISTRY.
SCHEMAS = [
    {
        "type": "function",
        "function": {
            "name": "criar_alarme",
            "description": "Agenda um alarme sonoro para um horário específico do dia, hoje.",
            "parameters": {
                "type": "object",
                "properties": {
                    "horario": {
                        "type": "string",
                        "description": "Horário no formato HH:MM (24h), ex.: '07:30'.",
                    },
                    "mensagem": {
                        "type": "string",
                        "description": "Mensagem opcional para mostrar quando o alarme disparar.",
                    },
                },
                "required": ["horario"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "abrir_spotify",
            "description": "Abre o aplicativo desktop do Spotify.",
            "parameters": {
                "type": "object",
                "properties": {},
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "alternar_reproducao",
            "description": "Pausa a música se estiver tocando, ou retoma se estiver pausada.",
            "parameters": {
                "type": "object",
                "properties": {},
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "proxima_musica",
            "description": "Pula para a próxima música da fila.",
            "parameters": {
                "type": "object",
                "properties": {},
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "musica_anterior",
            "description": "Volta para a música anterior.",
            "parameters": {
                "type": "object",
                "properties": {},
            },
        },
    },
]

REGISTRY = {
    "criar_alarme": criar_alarme,
    "abrir_spotify": abrir_spotify,
    "alternar_reproducao": alternar_reproducao,
    "proxima_musica": proxima_musica,
    "musica_anterior": musica_anterior,
}
