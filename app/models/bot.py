import datetime
import enum
from sqlalchemy import (
    func,
    String,
    DateTime,
    Text,
    ForeignKey,
    Enum,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db import Base
from app.models.client import Client

class BotStatus(enum.Enum):
    TRIAL = "TRIAL"
    ACTIVE = "ACTIVE"
    TRIAL_EXPIRED = "TRIAL_EXPIRED"
    INACTIVE = "INACTIVE"

class PlanType(enum.Enum):
    TRIAL = "TRIAL"
    MONTHLY = "MONTHLY"
    LIFETIME = "LIFETIME"

class Bot(Base):
    __tablename__ = "bots"

    id: Mapped[int] = mapped_column(primary_key=True)
    client_id: Mapped[int] = mapped_column(ForeignKey("clients.id"))
    telegram_token: Mapped[str] = mapped_column(String(100), unique=True, nullable=True)
    knowledge_base: Mapped[str] = mapped_column(Text, nullable=True)
    status: Mapped[BotStatus] = mapped_column(Enum(BotStatus), default=BotStatus.TRIAL)
    plan_type: Mapped[PlanType] = mapped_column(Enum(PlanType), default=PlanType.TRIAL)
    subscription_expires_at: Mapped[datetime.datetime] = mapped_column(
        DateTime(timezone=True), nullable=True
    )

    # Bog'lanish (Relationship)
    owner: Mapped["Client"] = relationship(back_populates=None) # Orqaga bog'lanishni keyinroq qo'shamiz