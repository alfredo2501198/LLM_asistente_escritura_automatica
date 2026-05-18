import json

try:
    import streamlit as st
except ImportError:
    st = None

RUTA = "data/conversations/historial.json"



def obtener_historial():

    try:

        with open(RUTA, "r", encoding="utf-8") as f:

            historial = json.load(f)

        return historial

    except:

        return []



def mostrar_historial_streamlit():

    if st is None:
        raise RuntimeError("Streamlit no esta instalado en el entorno actual")

    historial = obtener_historial()

    if len(historial) == 0:

        st.warning("No existe historial")
        return

    for item in reversed(historial):

        st.divider()

        st.subheader(f"Interacción #{item['id']}")

        st.write(f"📅 Fecha: {item['fecha']}")
        st.write(f"👤 Usuario: {item['usuario']}")
        st.write(f"🤖 Respuesta: {item['respuesta']}")

        st.write("🎤 Audio del usuario")
        st.audio(item['audio_entrada'])

        st.write("🔊 Audio del asistente")
        st.audio(item['audio_salida'])


def mostrar_historial():

    historial = obtener_historial()

    if len(historial) == 0:
        print("No existe historial")
        return

    for item in reversed(historial):
        print("\n" + "=" * 40)
        print(f"Interaccion #{item['id']}")
        print(f"Fecha: {item['fecha']}")
        print(f"Usuario: {item['usuario']}")
        print(f"Respuesta: {item['respuesta']}")

        if item.get('audio_entrada'):
            print(f"Audio usuario: {item['audio_entrada']}")

        if item.get('audio_salida'):
            print(f"Audio asistente: {item['audio_salida']}")
        