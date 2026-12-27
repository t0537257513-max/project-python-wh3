# Python Homework 3 - FastAPI + OpenAI

A small FastAPI server with two endpoints:

- `GET /models` - returns the list of available model names
- `POST /chat` - sends one message to the chosen model (no history)

## Requirements

- Python (see `.python-version`)
- uv
- An OpenAI API key

## Setup

1. Clone the repository and enter its folder.
2. Install dependencies: `uv sync`
3. Create your env file: `copy .env.example .env`
4. Put your API key in `.env`.

## Run

`uv run --env-file .env fastapi dev main.py`

Then open http://127.0.0.1:8000/docs

## Example request for POST /chat

```json
{"model": "gpt-5.4-mini", "message": "What is AWS?"}
```

## Screenshots

![GET /models](screenshots/models.png)
![POST /chat](screenshots/chat.png)