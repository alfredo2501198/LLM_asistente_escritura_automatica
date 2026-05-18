from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = None


def _get_client():

    global client

    if client is not None:
        return client

    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        raise RuntimeError(
            "Falta OPENAI_API_KEY. Configura la variable en tu entorno o archivo .env"
        )

    client = OpenAI(api_key=api_key)

    return client

def generar_texto(prompt):

    openai_client = _get_client()

    response = openai_client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "system",
                "content": "Eres un asistente profesional de escritura."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content