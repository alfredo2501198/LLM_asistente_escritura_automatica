import pyttsx3
from datetime import datetime
import os

engine = pyttsx3.init()

OUTPUT_PATH = "data/audio/output"

os.makedirs(OUTPUT_PATH, exist_ok=True)


def hablar(texto):

    print("Asistente:", texto)

    engine.say(texto)
    engine.runAndWait()



def guardar_audio_respuesta(texto):

    fecha = datetime.now().strftime("%Y%m%d_%H%M%S")

    archivo = f"{OUTPUT_PATH}/output_{fecha}.mp3"

    engine.save_to_file(texto, archivo)
    engine.runAndWait()

    return archivo