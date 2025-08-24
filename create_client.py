import asyncio
import sys

# Windows'da asyncio bilan ishlash uchun maxsus sozlama
if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    
from passlib.context import CryptContext
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db import SessionLocal
from app.models.client import Client

# Parolni xeshlash uchun kontekst yaratamiz
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

async def create_first_client():
    """Birinchi test mijozini yaratadigan asinxron funksiya."""

    print("Ma'lumotlar bazasi sessiyasini ishga tushirmoqdaman...")
    db: AsyncSession = SessionLocal()

    # Test uchun email va parol
    TEST_EMAIL = "test@example.com"
    TEST_PASSWORD = "testpassword123"

    try:
        # Bunday email bilan mijoz mavjudligini tekshirish
        result = await db.execute(select(Client).where(Client.email == TEST_EMAIL))
        existing_client = result.scalar_one_or_none()

        if existing_client:
            print(f"Mijoz '{TEST_EMAIL}' allaqachon mavjud.")
            return

        print(f"'{TEST_EMAIL}' uchun yangi mijoz yaratmoqdaman...")

        # Parolni xeshlaymiz
        hashed_password = pwd_context.hash(TEST_PASSWORD)

        new_client = Client(
            email=TEST_EMAIL,
            password_hash=hashed_password,
            company_name="Test Kompaniyasi"
        )

        db.add(new_client)
        await db.commit()

        print("="*30)
        print("✅ MUAFFAQIYATLI YARATILDI!")
        print(f"Email: {TEST_EMAIL}")
        print(f"Parol (oddiy): {TEST_PASSWORD}")
        print(f"Parol (xeshlangan): {hashed_password[:30]}...") # Xeshning bir qismini ko'rsatamiz
        print("="*30)

    except Exception as e:
        print(f"❌ Xatolik yuz berdi: {e}")
        await db.rollback()
    finally:
        await db.close()
        print("Baza sessiyasi yopildi.")

# Asosiy asinxron funksiyani ishga tushirish
if __name__ == "__main__":
    asyncio.run(create_first_client())