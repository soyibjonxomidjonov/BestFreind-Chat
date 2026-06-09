from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models import Memory, Conversation
from app.config import settings
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
from app.ai.prompts import MEMORY_EXTRACTION_PROMPT


llm = ChatGroq(
    api_key=settings.GROQ_API_KEY,
    model=settings.GROQ_MODE
)

async def get_conversation_history(db: AsyncSession, user_id: int, limit: int = 20):
    """So'nggi suhbatlarni olish"""
    result = await db.execute(
        select(Conversation)
        .where(Conversation.user_id == user_id)
        .order_by(Conversation.created_at.desc())
        .limit(limit)
    )

    conversations = result.scalars().all()
    conversations = list(reversed(conversations))

    history = ""
    for conv in conversations:
        if conv.role == "user":
            history += f"Sen: {conv.content}\n"
        else:
            history += f"Aiden: {conv.content}\n"

    return history


async def get_memories(db: AsyncSession, user_id: int):
    """Foydalanuvchi haqida saqlangan faktlarni olish"""
    result = await db.execute(
        select(Memory)
        .where(Memory.user_id == user_id)
        .order_by(Memory.created_at.desc())
    )

    memories = result.scalars().all()

    if not memories:
        return "Hozircha saqlangan xotira yo'q."

    return  "\n".join([m.content for m in memories])

async def save_message(db: AsyncSession, user_id: int, role: str, content: str):
    """Suhbatni DB ga saqlash"""
    conversation = Conversation(
        user_id=user_id,
        role=role,
        content=content
    )
    db.add(conversation)
    await db.commit()

async def extract_memory_save_memories(db: AsyncSession, user_id: int, user_msg: str, ai_msg: str):
    """Suhbatdan muhim faktlarni ajratib saqlash"""
    conversation_text = f"Foydalanuvchi: {user_msg}\nAiden: {ai_msg}"

    prompt = MEMORY_EXTRACTION_PROMPT.format(conversation=conversation_text)

    response = await llm.ainvoke([HumanMessage(content=prompt)])
    extracted = response.content.strip()

    if extracted and extracted.lower()  != "yo'q":
        memory = Memory(
            user_id=user_id,
            content=extracted
        )
        db.add(memory)
        await db.commit()









