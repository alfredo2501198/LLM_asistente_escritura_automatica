import speech_recognition as sr
import sounddevice as sd
import soundfile as sf
import numpy as np
from datetime import datetime
import os

recognizer = sr.Recognizer()

AUDIO_INPUT_PATH = "data/audio/input"

os.makedirs(AUDIO_INPUT_PATH, exist_ok=True)


def grabar_audio(duracion=5, samplerate=44100):

    fecha = datetime.now().strftime("%Y%m%d_%H%M%S")

    archivo = f"{AUDIO_INPUT_PATH}/input_{fecha}.wav"

    print("🎤 Grabando audio...")

    audio = sd.rec(
        int(duracion * samplerate),
        samplerate=samplerate,
        channels=1,
        dtype='float32'
    )

    sd.wait()

    sf.write(archivo, audio, samplerate)

    print("✅ Audio guardado:", archivo)

    return archivo


def transcribir_audio(audio_path):

    with sr.AudioFile(audio_path) as source:

        audio = recognizer.record(source)

    try:

        texto = recognizer.recognize_google(
            audio,
            language="es-MX"
        )

        return texto

    except:

        return None


def escuchar_usuario(duracion=5):

    audio_path = grabar_audio(duracion)

    return transcribir_audio(audio_path)