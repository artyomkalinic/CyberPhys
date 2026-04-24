import os
import requests
from dotenv import load_dotenv

load_dotenv()

OLLAMA_URL = os.getenv("OLLAMA_URL")
MODEL_NAME = os.getenv("MODEL_NAME")


def generate_response(prompt: str) -> str:

    """
        Отправляет текстовый запрос (prompt) на сервер Ollama и возвращает сгенерированный моделью ответ

        Аргументы:
            prompt: Текстовый запрос пользователя, передаваемый в языковую модель

        Возвращает:
            Сгенерированный текстовый ответ модели Qwen2.5:0.5B

        Исключения:
            requests.exceptions.RequestException: Возникает, если запрос к серверу Ollama завершился с ошибкой
    """

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload, timeout=120)
    response.raise_for_status()

    data = response.json()
    return data.get("response", "")
