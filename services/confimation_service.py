from services.audio_service import escuchar_usuario
from services.tts_service import hablar
from utils.synonyms import AFIRMACIONES, NEGACIONES

def confirmar(texto):

    hablar(f"Escuché: {texto}")

    hablar("¿Es correcto?")

    respuesta = escuchar_usuario()

    if respuesta is None:
        return False

    respuesta = respuesta.lower()

    if respuesta in AFIRMACIONES:
        return True

    if respuesta in NEGACIONES:
        return False

    return False