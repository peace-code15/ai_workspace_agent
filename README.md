# 🤖 AI Workspace Agent

An end-to-end AI agent with **RAG**, **tool usage**, and a **FastAPI** backend.

---

## How It Works

```
User Query → FastAPI → Agent → FAISS Retrieval + LLM  →  Response
                                    └── email? → Email Tool
```

---

## Features

- **RAG Pipeline** — embed query → FAISS search → LLM-augmented response
- **Agent Routing** — keyword-based intent dispatch (tools or RAG)
- **Tool Usage** — email generation, text summarization
- **FastAPI** — REST API with Pydantic validation + auto `/docs`
- **Structured Logging** — named loggers, console + file output
- **Tests** — pytest suite covering routing and tool dispatch

---

## Tech Stack

`FastAPI` · `OpenAI GPT-4.1-mini` · `FAISS` · `Pydantic` · `Jinja2` · `pytest` · `python-dotenv`

---

## Setup

```bash
git clone https://github.com/YOUR_USERNAME/ai_workspace_agent.git
cd ai_workspace_agent

python -m venv venv && source venv/bin/activate
pip install -r requirements.txt

cp .env.example .env   # add your OPENAI_API_KEY
uvicorn app.main:app --reload --port 8000
```

Open **http://localhost:8000** · API docs at **http://localhost:8000/docs**

---

## API

**`POST /query`**
```json
// Request
{ "query": "What is FAISS?" }

// Response
{ "response": "FAISS is a library for efficient similarity search..." }
```

**`GET /health`** → `{ "status": "ok" }`

---

## Tests

```bash
pytest tests/ -v
```

---

## Project Structure

```
app/
├── main.py          # FastAPI entry point
├── api/             # Routes + Pydantic schemas
├── core/            # Config + logger
├── services/        # Agent, LLM, retrieval, tools
└── db/              # FAISS vector store
data/
├── docs.json        # Document corpus
└── index.faiss      # Pre-built vector index
tests/               # pytest suite
```

---

*Built with FastAPI · OpenAI · FAISS*