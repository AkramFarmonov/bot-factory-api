from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.api.dependencies import get_db, get_current_user
from app.models.client import Client
from app.models.bot import Bot
from app.schemas.bot import BotCreate, BotPublic
import datetime

router = APIRouter()

@router.post("/", response_model=BotPublic, status_code=status.HTTP_201_CREATED)
async def create_bot_for_user(
    bot_data: BotCreate,
    db: AsyncSession = Depends(get_db),
    current_user: Client = Depends(get_current_user)
):
    """
    Joriy foydalanuvchi uchun yangi bot yaratadi.
    Yangi botga avtomatik 15 kunlik sinov muddati beriladi.
    """
    # Yangi bot ob'ektini yaratamiz
    new_bot = Bot(
        client_id=current_user.id,
        telegram_token=bot_data.telegram_token,
        knowledge_base=bot_data.knowledge_base,
        subscription_expires_at=datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(days=15)
    )
    db.add(new_bot)
    await db.commit()
    await db.refresh(new_bot)

    return new_bot

@router.get("/me", response_model=list[BotPublic])
async def get_my_bots(
    db: AsyncSession = Depends(get_db),
    current_user: Client = Depends(get_current_user)
):
    """
    Joriy foydalanuvchiga tegishli barcha botlarni qaytaradi.
    """
    result = await db.execute(select(Bot).where(Bot.client_id == current_user.id))
    bots = result.scalars().all()
    return bots