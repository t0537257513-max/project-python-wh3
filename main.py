import os

from fastapi import FastAPI, HTTPException
from openai import OpenAI, OpenAIError
from pydantic import BaseModel

app = FastAPI()
client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

MODELS = ["gpt-5.4-mini", "gpt-5.4"]


class ChatRequest(BaseModel):
    model: str
    message: str


@app.get("/models")
def get_models():
    return MODELS


@app.post("/chat")
def chat(request: ChatRequest):
    if request.model not in MODELS:
        raise HTTPException(status_code=400, detail="Unknown model")

    try:
        response = client.responses.create(
            model=request.model,
            input=request.message,
        )
    except OpenAIError as error:
        raise HTTPException(status_code=502, detail=str(error))

    return response.output_text



    