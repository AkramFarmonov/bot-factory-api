from pydantic import BaseModel, constr
import datetime
from app.models.bot import BotStatus, PlanType

class BotBase(BaseModel):
    knowledge_base: str | None = None

class BotCreate(BotBase):
    # Telegram tokeni uchun maxsus validatsiya
    telegram_token: constr(min_length=40, max_length=50)

class BotPublic(BotBase):
    id: int
    status: BotStatus
    plan_type: PlanType
    subscription_expires_at: datetime.datetime | None = None

    class Config:
        from_attributes = True