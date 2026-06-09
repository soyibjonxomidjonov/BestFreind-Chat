from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete
from app.database import get_db
from app.models import Memory
from app.schemas import MemoryCreate, MemoryResponse


router = APIRouter()


@router.post('/memory', response_model=MemoryResponse)
async def create_memory(memory: MemoryCreate, db: AsyncSession =  Depends(get_db)):
    """Yangi foydalanuvchi yaratish"""

    db_memory = Memory(
        user_id=memory.user_id,
        content=memory.content
    )
    db.add(db_memory)
    await db.commit()
    await db.refresh(db_memory)
    return db_memory


@router.get("/memories/{user_id}", response_model=list[MemoryResponse])
async def get_memories(user_id: int, db: AsyncSession = Depends(get_db)):
    """Foydalanuvchi xotiralarini ko'rish"""
    result = await db.execute(select(Memory).where(Memory.user_id == user_id).order_by(Memory.created_at.desc()))

    memories = result.scalars().all()

    return list(memories)


@router.delete("/memory/{memory_id}")
async def delete_memory(memory_id: int, db: AsyncSession = Depends(get_db)):
    """Xotirani o'chirish"""
    result = await db.execute(
        select(Memory).where(Memory.id == memory_id)
    )
    memory = result.scalar_one_or_none()

    if not memory:
        raise HTTPException(status_code=404, detail="Xotira topilmadi")


    await db.delete(memory)
    await db.commit()
    return {"message": "Xotira o'chirildi"}


@router.delete("/memory/clear/{user_id}")
async def delete_history(user_id: int, db: AsyncSession = Depends(get_db)):
    """Barcha xotiralarni tozalash"""
    await db.execute(
        delete(Memory).where(Memory.user_id == user_id)
    )
    await db.commit()
    return {"message": "Barcha xotiralar tozalandi"}













