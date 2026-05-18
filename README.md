# Asistente Inteligente de Escritura

Proyecto en Python para grabar voz, transcribirla, generar una respuesta con OpenAI, reproducirla con TTS y guardar el historial de interacciones.

## Funcionalidades

- Grabación de audio desde micrófono.
- Transcripción de voz a texto con `SpeechRecognition`.
- Generación de texto con OpenAI.
- Síntesis de voz con `pyttsx3`.
- Guardado y consulta de historial en JSON.
- Interfaz de consola y versión gráfica con Streamlit.

## Requisitos

- Python 3.9 o superior.
- Micrófono y permisos de audio en tu sistema.
- Una API key válida de OpenAI.

## Instalación

1. Crea y activa un entorno virtual.

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

2. Instala las dependencias.

   ```bash
   venv/bin/python -m pip install -r requirements.txt
   ```

3. Configura la variable de entorno de OpenAI.

   Crea un archivo `.env` en la raíz del proyecto con este contenido:

   ```env
   OPENAI_API_KEY=tu_clave_real_aqui
   ```

## Uso

### Consola

Ejecuta la app principal:

```bash
venv/bin/python app.py
```

El flujo de consola permite:

- grabar una entrada de voz,
- confirmar la transcripción,
- generar una respuesta,
- guardar la interacción,
- consultar el historial.

### Interfaz gráfica

Ejecuta la versión con Streamlit:

```bash
venv/bin/streamlit run gui.py
```

En la interfaz gráfica puedes:

- grabar audio desde el navegador/app,
- ver el texto transcrito,
- generar una respuesta,
- escuchar la respuesta,
- revisar el historial.

## Diferencia entre `app.py` y `gui.py`

Aunque ambos usan los mismos servicios internos, no son el mismo programa:

- `app.py`: versión de consola (CLI). Se usa desde terminal con menú de texto.
- `gui.py`: versión gráfica (Streamlit). Se usa con interfaz visual, botones y controles.

Recomendación rápida:

- Si quieres una prueba directa y ligera, usa `app.py`.
- Si prefieres una experiencia visual e interactiva, usa `gui.py`.

## Estructura del proyecto

- `app.py`: flujo principal por consola.
- `gui.py`: interfaz gráfica con Streamlit.
- `services/audio_service.py`: grabación y transcripción de audio.
- `services/openai_service.py`: generación de texto con OpenAI.
- `services/tts_service.py`: síntesis de voz.
- `services/storage_service.py`: guardado de historial.
- `services/playback_service.py`: visualización del historial.
- `services/confimation_service.py`: confirmación por voz.
- `utils/synonyms.py`: palabras de afirmación y negación.

## Historial y datos

- El historial se guarda en `data/conversations/historial.json`.
- Los audios de entrada y salida se guardan en `data/audio/input/` y `data/audio/output/`.
- Estas carpetas se crean automáticamente al ejecutar la aplicación.

## Notas importantes

- La generación de texto depende de `OPENAI_API_KEY`; sin esa variable, la app importa correctamente pero no podrá generar respuestas.
- El archivo de confirmación está nombrado como `confimation_service.py` en el código actual. Es un typo heredado del proyecto.
- Para usar audio en macOS, puede que necesites conceder permisos de micrófono y audio al terminal o a VS Code.

## Prueba rápida

Si quieres verificar que el proyecto responde sin abrir la interfaz, puedes ejecutar:

```bash
venv/bin/python - <<'PY'
from services.storage_service import guardar_interaccion
from services.playback_service import obtener_historial

before = len(obtener_historial())
guardar_interaccion('prueba_usuario', 'prueba_respuesta')
after = len(obtener_historial())

print('historial_before', before)
print('historial_after', after)
print('storage_ok', after >= before)
PY
```

## Dependencias principales

- `openai`
- `python-dotenv`
- `SpeechRecognition`
- `pyttsx3`
- `pyaudio`
- `sounddevice`
- `soundfile`
- `streamlit`
- `numpy`
