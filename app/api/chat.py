import google.generativeai as genai
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.core.config import GOOGLE_API_KEY

router = APIRouter()

# Google AI Sozlamalari
if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY topilmadi. .env faylini tekshiring.")

genai.configure(api_key=GOOGLE_API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

class ChatRequest(BaseModel):
    question: str

@router.post("/chat")
def ask_gemini(request: ChatRequest):
    """
    Foydalanuvchidan savol qabul qilib, Gemini'dan javob oladi.
    Bu endpoint himoyalanmagan va umumiy test uchun mo'ljallangan.
    """
    try:
        response = model.generate_content(request.question)
        return {"status": "ok", "answer": response.text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))