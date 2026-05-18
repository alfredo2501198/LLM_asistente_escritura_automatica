import json
import os
from datetime import datetime

RUTA = "data/conversations/historial.json"

os.makedirs("data/conversations", exist_ok=True)


def _leer_historial():

    if not os.path.exists(RUTA):
        return []

    try:
        with open(RUTA, "r", encoding="utf-8") as f:
            contenido = f.read().strip()

        if not contenido:
            return []

        historial = json.loads(contenido)

        if isinstance(historial, list):
            return historial

        return []
    except (json.JSONDecodeError, OSError):
        return []



def guardar_interaccion(
    usuario,
    respuesta,
    audio_entrada=None,
    audio_salida=None
):

    historial = _leer_historial()

    nueva_interaccion = {

        "id": len(historial) + 1,
        "fecha": str(datetime.now()),
        "usuario": usuario,
        "respuesta": respuesta,
        "audio_entrada": audio_entrada,
        "audio_salida": audio_salida
    }

    historial.append(nueva_interaccion)

    with open(RUTA, "w", encoding="utf-8") as f:

        json.dump(
            historial,
            f,
            indent=4,
            ensure_ascii=False
        )