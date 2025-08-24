from pydantic import BaseModel, EmailStr
import datetime

class ClientPublic(BaseModel):
    id: int
    email: EmailStr
    company_name: str | None = None
    created_at: datetime.datetime

    class Config:
        from_attributes = True # SQLAlchemy modelidan avtomatik ma'lumot olish uchun