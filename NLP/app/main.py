from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app.ollama_client import generate_response


app = FastAPI(
    title="Lab 2 NLP LLM Service",
    description="FastAPI wrapper for Ollama with Qwen2.5:0.5B model.",
    version="1.0.0",
)


class GenerateRequest(BaseModel):

    """
        Схема запроса для генерации текста

        Атрибуты:
            prompt: Текстовый запрос, который будет передан языковой модели

    """

    prompt: str


class GenerateResponse(BaseModel):

    """
        Схема ответа сгенерированного текста

        Атрибуты:
            response: Текст, сгенерированный языковой моделью
    """

    response: str


@app.get("/")
def root() -> dict[str, str]:

    """
        Возвращает базовый статус сервиса

        Возвращает:
            Словарь с сообщением о состоянии сервиса
    """
    return {"status": "LLM service is running"}


@app.post("/generate", response_model=GenerateResponse)
def generate(request: GenerateRequest) -> GenerateResponse:
    """
        Генерирует ответ языковой модели на основе переданного запроса

        Аргументы:
            request: Объект запроса, содержащий входной текстовый prompt

        Возвращает:
            Объект ответа, содержащий сгенерированный текст

        Исключения:
            HTTPException: Возникает, если запрос к модели завершился с ошибкой
    """
    try:
        model_response = generate_response(request.prompt)
        return GenerateResponse(response=model_response)
    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error)) from error
