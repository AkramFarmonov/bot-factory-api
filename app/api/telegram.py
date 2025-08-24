import httpx
from fastapi import APIRouter, Request, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dependencies import get_db
from app.models.bot import Bot, BotStatus
from app.core.config import GOOGLE_API_KEY
import google.generativeai as genai

router = APIRouter()

# Gemini modelini sozlash
genai.configure(api_key=GOOGLE_API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

async def send_telegram_message(token: str, chat_id: int, text: str):
    """Telegramga xabar yuborish uchun yordamchi funksiya."""
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = {"chat_id": chat_id, "text": text}
    async with httpx.AsyncClient() as client:
        await client.post(url, json=payload)

@router.post("/webhook/{token}")
async def telegram_webhook(token: str, request: Request, db: AsyncSession = Depends(get_db)):
    """
    Barcha Telegram botlaridan keladigan yangilanishlarni qabul qiladi.
    """
    update = await request.json()

    # Xabarni va chat ID'ni ajratib olamiz
    try:
        chat_id = update["message"]["chat"]["id"]
        user_message = update["message"]["text"]
    except KeyError:
        # Agar bu matnli xabar bo'lmasa, e'tibor bermaymiz
        return {"status": "not a message"}

    # Token bo'yicha botni bazadan qidiramiz
    result = await db.execute(select(Bot).where(Bot.telegram_token == token))
    bot = result.scalar_one_or_none()

    if not bot:
        # Agar bunday tokenli bot topilmasa, hech narsa qilmaymiz
        return {"status": "bot not found"}

    # Botning statusini tekshiramiz (obuna va h.k.)
    if bot.status != BotStatus.ACTIVE and bot.status != BotStatus.TRIAL:
        await send_telegram_message(
            token, chat_id, "Kechirasiz, ushbu bot hozirda faol emas. Iltimos, egasi bilan bog'laning."
        )
        return {"status": "bot inactive"}

    # Bilimlar bazasi va savolni Gemini'ga yuboramiz
    try:
        prompt = f"""
        Sen mijozlarga yordam beruvchi chatbotsan. Faqat va faqat quyidagi BAZA MA'LUMOTLARI asosida javob ber. 
        Agar savolga javob baza ma'lumotlarida bo'lmasa, "Bu savol bo'yicha menda ma'lumot yo'q" deb javob ber. 
        O'zingdan hech narsa to'qima.

        BAZA MA'LUMOTLARI:
        ---
        {bot.knowledge_base}
        ---

        MIJOZNING SAVOLI:
        "{user_message}"
        """

        response = model.generate_content(prompt)
        ai_answer = response.text

        # Javobni Telegramga qaytarib yuboramiz
        await send_telegram_message(token, chat_id, ai_answer)

    except Exception as e:
        # Agar AI bilan bog'lanishda xato bo'lsa
        await send_telegram_message(token, chat_id, f"Kechirasiz, hozirda sun'iy intellekt bilan bog'lanishda xatolik yuz berdi.")
        raise HTTPException(status_code=500, detail=str(e))

    return {"status": "ok"}