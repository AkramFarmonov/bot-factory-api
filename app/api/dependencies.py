from fastapi import Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.db import SessionLocal, engine # engine'ni ham import qilamiz
from app.models.client import Client
from app.core.security import oauth2_scheme, decode_access_token

async def get_db():
    async with SessionLocal() as session:
        yield session

async def get_current_user(token: str = Depends(oauth2_scheme), db: AsyncSession = Depends(get_db)) -> Client:
    """Tokendan foydalanuvchini oladi va bazadan topib qaytaradi."""
    token_data = decode_access_token(token)
    result = await db.execute(select(Client).where(Client.email == token_data.email))
    user = result.scalar_one_or_none()
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )
    return user