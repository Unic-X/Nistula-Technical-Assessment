# Nistula Guest messaging API

FastAPI service that accepts inbound guest messages from several channels, classifies the intent, drafts a reply with an LLM, and returns a confidence score plus a recommended **action** (for example, send as-is or escalate).

The codebase follows a **layered layout** (delivery → use cases → repositories) with **dependency injection** so handlers and use cases stay easy to read and test. Request and response shapes are validated with **Pydantic**.

## Architecture


| Layer                 | Role                                                          |
| --------------------- | ------------------------------------------------------------- |
| `app/delivery/`       | HTTP router and webhook handler                               |
| `app/usecase/`        | Classification, confidence scoring, orchestration (`process`) |
| `app/repository/`     | LLM clients behind a single contract                          |
| `app/models/`         | Request, response, and internal DTOs                          |
| `app/di/container.py` | Wires concrete implementations into the handler               |


### Swappable LLM (Strategy + DI)

All LLM backends implement the same method: `async def generate_reply(unified_message) -> str`, formalised by the `**ReplyRepository`** `typing.Protocol` in `app/repository/reply_repository.py`. That is a **Strategy**-style plug-in point: add another class with the same method signature and inject it without changing the use case.

Shared system prompt text lives in `app/repository/prompts.py` so every backend behaves consistently.

**Choosing a backend:** open `app/di/container.py` and make `get_reply_repository()` return the implementation you want:

- `ClaudeRepository` : Anthropic Messages API  
- `GptRepository` : OpenAI Chat Completions  
- `GroqRepository` : Groq OpenAI-compatible chat

The project currently wires `**GroqRepository`** in that function; change the return value to switch providers.

## Configuration

Create a `.env` in the project root. Variables read by `app/config/config.py`:


| Variable                          | Purpose                                               |
| --------------------------------- | ----------------------------------------------------- |
| `ANTHROPIC_API_KEY`               | Anthropic API key (Claude)                            |
| `CLAUDE_MODEL`                    | Claude model id (default: `claude-sonnet-4-20250514`) |
| `OPENAI_API_KEY` or `GPT_API_KEY` | OpenAI API key (GPT)                                  |
| `GPT_MODEL`                       | OpenAI model (default: `gpt-4o-mini`)                 |
| `GROQ_API_KEY`                    | Groq API key                                          |
| `GROQ_MODEL`                      | Groq model (default: `llama-3.3-70b-versatile`)       |


Only the variables for the provider you actually use need to be set.

## Run locally

```sh
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Interactive docs: [http://localhost:8000/docs](http://localhost:8000/docs)

## Run with Docker

```sh
docker build -t nistula .
docker run --rm -p 8000:8000 --env-file .env nistula
```

`--env-file .env` loads your API keys and model overrides from a local `.env` file.

## HTTP API

`**POST /webhook/message**`

Body (JSON): `source`, `guest_name`, `message`, `timestamp`, `booking_ref`, `property_id`.  
`source` must be one of: `whatsapp`, `booking_com`, `airbnb`, `instagram`, `direct`.

Response: `message_id`, `query_type`, `drafted_reply`, `confidence_score`, `action`.

Request flow

![flow diagram](flow.png)

## Database

`schema.sql` describes a proposed PostgreSQL schema (guests, reservations, messages, and related tables). It documents the target data model; currently its not integrated into the application.


Entity relationship diagram
![flow diagram](ERD.png)