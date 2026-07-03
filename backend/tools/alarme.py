import threading
import winsound
from datetime import datetime, timedelta


def _disparar(mensagem: str) -> None:
    for _ in range(5):
        winsound.Beep(1000, 400)
    print(f"\n[ALARME] {mensagem}\n> ", end="", flush=True)


def criar_alarme(horario: str, mensagem: str = "Alarme!") -> str:
    """Agenda um beep + mensagem no console para o horário HH:MM informado (hoje, ou amanhã se já passou)."""
    try:
        hora, minuto = map(int, horario.split(":"))
    except ValueError:
        return f"Horário inválido: '{horario}'. Use o formato HH:MM."

    agora = datetime.now()
    disparo = agora.replace(hour=hora, minute=minuto, second=0, microsecond=0)
    if disparo <= agora:
        disparo += timedelta(days=1)

    delay_segundos = (disparo - agora).total_seconds()
    timer = threading.Timer(delay_segundos, _disparar, args=(mensagem,))
    timer.daemon = True
    timer.start()

    return f"Alarme agendado para {disparo.strftime('%d/%m %H:%M')}."
