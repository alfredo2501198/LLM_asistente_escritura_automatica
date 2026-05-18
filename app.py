from services.audio_service import escuchar_usuario
from services.tts_service import hablar
from services.confirmation_service import confirmar
from services.openai_service import generar_texto
from services.storage_service import guardar_interaccion
from services.playback_service import mostrar_historial

def main():

    hablar("Bienvenido al asistente de escritura automática")

    while True:

        print("\n1. Nueva interacción")
        print("2. Ver historial")
        print("3. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":

            hablar("Diga el tema")

            texto_usuario = escuchar_usuario()

            if texto_usuario is None:

                hablar("No entendí el audio")
                continue

            print("Usuario:", texto_usuario)

            es_correcto = confirmar(texto_usuario)

            if not es_correcto:

                hablar("Intentemos nuevamente")
                continue

            respuesta = generar_texto(texto_usuario)

            print("\nRespuesta:\n")
            print(respuesta)

            guardar_interaccion(
                texto_usuario,
                respuesta
            )

            hablar("Interacción guardada correctamente")

        elif opcion == "2":

            mostrar_historial()

        elif opcion == "3":

            hablar("Hasta luego")
            break

if __name__ == "__main__":
    main()