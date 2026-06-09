from pydantic_settings import BaseSettings
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

class Settings(BaseSettings):
    DATABASE_URL: str
    DATABASE_NAME: str = ""
    DATABASE_USER: str = ""
    USER_PASSWORD: str = ""
    GROQ_API_KEY: str
    GEMINI_API_KEY: str
    GEMINI_MODE: str = "gemini-2.0-flash"
    LANGSMITH_API_KEY: str = ""
    GROQ_MODE: str = "llama-3.3-70b-versatile"

    class Config:
        env_file = str(BASE_DIR / ".env")
        env_file_encoding = "utf-8"

settings = Settings()