from fastapi import APIRouter, Depends
from app.schemas.client import ClientPublic
from app.api.dependencies import get_current_user
from app.models.client import Client

router = APIRouter()

@router.get("/me", response_model=ClientPublic)
async def read_users_me(current_user: Client = Depends(get_current_user)):
    """Joriy tizimga kirgan foydalanuvchi ma'lumotlarini qaytaradi."""
    return current_user