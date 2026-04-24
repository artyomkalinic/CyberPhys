import os
import requests
from dotenv import load_dotenv

load_dotenv()

SERVICE_URL = os.getenv("SERVICE_URL")


def send_prompt(prompt: str) -> str:

    """
        Отправляет текстовый запрос (prompt) в LLM-сервис на базе FastAPI и возвращает сгенерированный ответ

        Аргументы:
            prompt: Текстовый запрос, передаваемый в языковую модель

        Возвращает:
            Текстовый ответ, сгенерированный языковой моделью

        Исключения:
            requests.exceptions.RequestException: Возникает, если не удалось выполнить запрос к сервису
    """

    payload = {"prompt": prompt}

    response = requests.post(SERVICE_URL, json=payload, timeout=120)
    response.raise_for_status()

    return response.json()["response"]


def main() -> None:
    """
        Отправляет несколько тестовых запросов к развернутому LLM-сервису и выводит полученные ответы
    """
    prompts = [     
        "Как правильно запекать курицу в духовке?",
        "Что такое компилятор?",
        "В чем отличие компилятора от интерпретатора?",
        "Что такое магические методы в Python?",
        "Какой алгоритм сортировки самый эффективный для больших массивов данных?",
        "Объясни, что такое нейронные сети и как они работают?",
        "Сколько будет 2 + 2 * 2?",
        "Напиши функцию на Python, которая проверяет, является ли число простым.",
        "Определи, является ли это сообщение спамом: 'You won a free IPhone 17 Pro Max! Click the link below now!'",
        "Что такое NLP и какие задачи она решает?"
    ]

    for index, prompt in enumerate(prompts, start=1):
        print(f"\nRequest {index}: {prompt}")
        print("-" * 80)

        answer = send_prompt(prompt)

        print(answer)


if __name__ == "__main__":
    main()
