D:\bestfriend\
    ├── app\
    │   ├── __init__.py
    │   ├── main.py
    │   ├── models.py          ← SQLAlchemy modellari
    │   ├── schemas.py         ← Pydantic schemas (request/response)
    │   ├── database.py        ← DB connection
    │   ├── config.py          ← settings, env variables
    │   ├── routers\
    │   │   ├── __init__.py
    │   │   ├── chat.py        ← /chat endpoints
    │   │   └── memory.py      ← /memory endpoints
    │   └── ai\
    │       ├── __init__.py
    │       ├── chain.py       ← LangGraph zanjiri
    │       ├── memory.py      ← xotira boshqaruvi
    │       └── prompts.py     ← system promptlar
    ├── alembic\               ← migrations
    ├── .env
    ├── requirements.txt
    └── docker-compose.yml