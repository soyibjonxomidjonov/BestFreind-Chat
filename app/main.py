from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.database import engine, Base
from app.routers import chat, memory



@asynccontextmanager
async def lifespan(app: FastAPI):
    yield

app = FastAPI(
    title="Best Friend AI",
    description="Aiden — sizning AI do'stingiz",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(chat.router, prefix='/api', tags=["Chat"])
app.include_router(memory.router, prefix='/api', tags=["Memory"])



@app.get("/")
async def root():
    return {"message": "Aiden shu yerda — gaplashishga tayyor!"}