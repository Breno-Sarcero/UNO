from backend.llm import SYSTEM_PROMPT, responder


def main() -> None:
    historico = [{"role": "system", "content": SYSTEM_PROMPT}]

    print("UNO (MVP texto) — digite 'sair' para encerrar.\n")
    while True:
        texto = input("> ").strip()
        if texto.lower() in {"sair", "exit", "quit"}:
            break
        if not texto:
            continue

        historico.append({"role": "user", "content": texto})
        try:
            resposta = responder(historico)
        except Exception as erro:  # falha de conexão com o Ollama, modelo ausente, etc.
            print(f"[erro] {erro}")
            continue

        print(resposta)


if __name__ == "__main__":
    main()
