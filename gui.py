import streamlit as st
from services.audio_service import grabar_audio, transcribir_audio
from services.openai_service import generar_texto
from services.storage_service import guardar_interaccion
from services.tts_service import hablar, guardar_audio_respuesta

from services.playback_service import (
    mostrar_historial_streamlit
)

st.set_page_config(
    page_title="Asistente de Escritura",
    layout="wide"
)

st.title("🎙️ Asistente Inteligente de Escritura")

menu = st.sidebar.selectbox(
    "Menú",
    [
        "Nueva interacción",
        "Historial"
    ]
)

if menu == "Nueva interacción":

    st.header("🎤 Nueva interacción")

    duracion = st.slider(
        "Duración de grabación",
        3,
        15,
        5
    )

    if st.button("🎙️ Grabar audio"):

        audio_path = grabar_audio(duracion)

        texto_usuario = transcribir_audio(audio_path)

        if texto_usuario is None:

            st.error("No se pudo reconocer el audio")

        else:

            st.success("Audio transcrito correctamente")

            st.write("### Texto reconocido")
            st.write(texto_usuario)

            respuesta = generar_texto(texto_usuario)

            st.write("### Respuesta generada")
            st.write(respuesta)

            hablar(respuesta)

            audio_respuesta = guardar_audio_respuesta(
                respuesta
            )

            guardar_interaccion(
                texto_usuario,
                respuesta,
                audio_path,
                audio_respuesta
            )

            st.success("Interacción guardada")

            st.write("### 🔊 Audio de respuesta")
            st.audio(audio_respuesta)


if menu == "Historial":

    st.header("📚 Historial de interacciones")

    mostrar_historial_streamlit()
    