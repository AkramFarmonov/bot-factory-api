from fastapi import FastAPI
from app.api import auth, clients, chat, bots, telegram

# FastAPI ilovasini yaratamiz
app = FastAPI(
    title="BotFactory API",
    description="Mijozlar uchun chatbotlarni boshqarish platformasi",
    version="0.1.0"
)

# Barcha API Router'larni ulaymiz
app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
app.include_router(clients.router, prefix="/users", tags=["Users"])
app.include_router(bots.router, prefix="/bots", tags=["Bots"])
app.include_router(telegram.router, prefix="/telegram", tags=["Telegram Webhook"])
app.include_router(chat.router, prefix="/api", tags=["Chat"])

@app.get("/")
def read_root():
    """
    API ishlayotganini tekshirish uchun oddiy endpoint.
    """
    return {"status": "ok", "message": "BotFactory API ishga tushdi!"}