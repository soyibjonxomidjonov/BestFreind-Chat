from pydantic import BaseModel
from datetime import datetime
from typing import Optional


# User
class UserCreate(BaseModel):
    name: str


class UserResponse(BaseModel):
    id: int
    name: str
    created_at: datetime

    class Config:
        from_attributes  = True


# Chat
class ChatRequest(BaseModel):
    user_id: int
    message: str

class ChatResponse(BaseModel):
    response: str
    user_id: int

# Conversation
class ConversationResponse(BaseModel):
    id: int
    role: str
    content: str
    created_at: datetime


    class Config:
        from_attributes  = True


# Memory
class MemoryCreate(BaseModel):
    user_id: int
    content: str

class MemoryResponse(BaseModel):
    id: int
    user_id: int
    content: str
    created_at: datetime

    class Config:
        from_attributes  = True















