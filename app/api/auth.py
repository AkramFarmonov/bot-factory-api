from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db import SessionLocal
from app.models.client import Client
from app.schemas.auth import Token
from app.core.security import verify_password, create_access_token

router = APIRouter()

# Baza sessiyasini olish uchun funksiya
async def get_db():
    async with SessionLocal() as session:
        yield session

@router.post("/login", response_model=Token)
async def login_for_access_token(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()], 
    db: AsyncSession = Depends(get_db)
):
    # Foydalanuvchini email (form_data.username) bo'yicha bazadan qidiramiz
    result = await db.execute(select(Client).where(Client.email == form_data.username))
    user = result.scalar_one_or_none()

    # Foydalanuvchi topilmasa yoki parol (form_data.password) noto'g'ri bo'lsa xatolik beramiz
    if not user or not verify_password(form_data.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email yoki parol noto'g'ri",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Token yaratamiz
    access_token = create_access_token(data={"sub": user.email})

    return {"access_token": access_token, "token_type": "bearer"}