from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.database import get_db
from app.models import User, Conversation
from app.schemas import ChatRequest, ChatResponse, UserCreate, UserResponse, ConversationResponse
from app.ai.chain import process_message


router = APIRouter()


@router.post('/user', response_model=UserResponse, status_code=201)
async def create_user(user: UserCreate, db: AsyncSession =  Depends(get_db)):
    """Yangi foydalanuvchi yaratish"""

    db_user = User(name=user.name)
    db.add(db_user)
    await db.commit()
    await db.refresh(db_user)
    return db_user



@router.get("/user/{user_id}", response_model=UserResponse)
async def get_user(user_id: int, db: AsyncSession = Depends(get_db)):
    """Foydalanuvchini olish"""
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()

    if not user:
        raise HTTPException(status_code=404, detail="Foydalanuvchi topilmadi")

    return user


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest, db: AsyncSession = Depends(get_db)):
    """AI bilan suhbat"""
    # user mavjudligini tekshirish

    result = await db.execute(select(User).where(User.id == request.user_id))
    user = result.scalar_one_or_none()

    if not user:
        raise HTTPException(status_code=404, detail="Foydalanuvchi topilmadi")

    response = await process_message(db, request.user_id, request.message)

    return ChatResponse(
        response=response,
        user_id=request.user_id
    )


@router.get("/history/get/{user_id}", response_model=list[ConversationResponse])
async def get_history(user_id: int, db: AsyncSession = Depends(get_db)):
    """Suhbat tarixini ko'rish"""
    print(f"Kelgan user_id: {user_id}, type: {type(user_id)}")

    result = await db.execute(
        select(Conversation)
        .where(Conversation.user_id == user_id)
        .order_by(Conversation.created_at.desc())
    )

    conversations = result.scalars().all()
    print(f"Topilgan suhbatlar soni: {len(conversations)}")

    return list(conversations)




@router.delete("/history/{user_id}")
async def delete_history(user_id: int, db: AsyncSession = Depends(get_db)):
    """Suhbat tarixini tozalash"""
    result = await db.execute(
        select(Conversation).where(Conversation.user_id == user_id)
    )

    conversations = result.scalars().all()


    for conv in conversations:
        await db.delete(conv)

    await db.commit()
    return {"message": "Tarix tozalandi"}


@router.delete("/delete/{user_id}")
async def delete_user(user_id: int, db: AsyncSession = Depends(get_db)):
    """User butunlay o'chirish """
    result = await db.execute(
        select(User).where(User.id == user_id)
    )

    user = result.scalars().first()
    if user is None:
        raise HTTPException(status_code=404, detail="User topilmadi")

    await db.delete(user)
    await db.commit()
    return {"message": "User o'chirildi"}




