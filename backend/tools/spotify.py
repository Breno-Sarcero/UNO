import ctypes
import os

_VK_MEDIA_NEXT_TRACK = 0xB0
_VK_MEDIA_PREV_TRACK = 0xB1
_VK_MEDIA_PLAY_PAUSE = 0xB3
_KEYEVENTF_EXTENDEDKEY = 0x1
_KEYEVENTF_KEYUP = 0x2


def _tecla_midia(vk_code: int) -> None:
    # Teclas de mídia do Windows controlam o player com foco de mídia do sistema
    # (SMTC), não dependem da janela do Spotify estar em foco.
    ctypes.windll.user32.keybd_event(vk_code, 0, _KEYEVENTF_EXTENDEDKEY, 0)
    ctypes.windll.user32.keybd_event(vk_code, 0, _KEYEVENTF_EXTENDEDKEY | _KEYEVENTF_KEYUP, 0)


def abrir_spotify() -> str:
    """Abre o app desktop do Spotify via protocolo de URI (precisa estar instalado)."""
    try:
        os.startfile("spotify:")
        return "Spotify aberto."
    except OSError:
        return "Não consegui abrir o Spotify — verifique se o app está instalado."


def alternar_reproducao() -> str:
    """Pausa ou retoma a música que está tocando (alterna o estado atual)."""
    _tecla_midia(_VK_MEDIA_PLAY_PAUSE)
    return "Alternei play/pause."


def proxima_musica() -> str:
    _tecla_midia(_VK_MEDIA_NEXT_TRACK)
    return "Pulei para a próxima música."


def musica_anterior() -> str:
    _tecla_midia(_VK_MEDIA_PREV_TRACK)
    return "Voltei para a música anterior."
