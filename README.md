# Best Friend AI 🤖

AI-powered personal companion with long-term memory, built with FastAPI + LangGraph + PostgreSQL.

## Features

- 🧠 **Long-term memory** — remembers everything about you
- 💬 **Context-aware** — uses conversation history
- 🔄 **LangGraph pipeline** — memory → response → save
- 🐳 **Docker ready** — one command deployment

## Tech Stack

- **Backend:** FastAPI, SQLAlchemy, Alembic
- **AI:** LangChain, LangGraph, LangSmith, RAG
- **Database:** PostgreSQL
- **Infrastructure:** Docker, Docker Compose

## Project Structure



## Project Structure

```
app/
├── ai/
│   ├── chain.py      ← LangGraph pipeline
│   ├── memory.py     ← memory management
│   └── prompts.py    ← system prompts
├── routers/
│   ├── chat.py       ← /chat endpoints
│   └── memory.py     ← /memory endpoints
├── models.py         ← SQLAlchemy models
├── schemas.py        ← Pydantic schemas
├── database.py       ← DB connection
└── config.py         ← settings
```





## Quick Start

**1. Clone:**
```bash
git clone https://github.com/soyibjonxomidjonov/bestfriend.git
cd bestfriend
```

**2. Environment:**
```bash
cp .env.example .env
# Fill in your API keys
```

**3. Run:**
```bash
docker-compose up --build
```

**4. API Docs:**






## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/user` | Create user |
| POST | `/api/chat` | Chat with AI |
| GET | `/api/history/get/{user_id}` | Get history |
| DELETE | `/api/history/{user_id}` | Clear history |
| GET | `/api/memory/{user_id}` | Get memories |
| DELETE | `/api/memory/clear/{user_id}` | Clear memories |

## Environment Variables

```env
DATABASE_URL=postgresql+asyncpg://user:password@db:5432/dbname
DATABASE_NAME=bestfriend_db
DATABASE_USER=your_user
USER_PASSWORD=your_password
GROQ_API_KEY=your_groq_key
MODEL_NAME=llama-3.3-70b-versatile
```

## Author

**Soyibjon Xomidjonov** — Python Backend & AI Developer

[![GitHub](https://img.shields.io/badge/GitHub-soyibjonxomidjonov-black)](https://github.com/soyibjonxomidjonov)
