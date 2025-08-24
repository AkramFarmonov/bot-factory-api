import os
from dotenv import load_dotenv

# .env faylini yuklaymiz
load_dotenv()

# Google API kalitini o'qib olamiz
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# Ma'lumotlar bazasi sozlamalari
DATABASE_USER = "postgres"
DATABASE_PASSWORD = "Gisobot201415" # O'zingizning parolingizni yozing
DATABASE_HOST = "localhost"
DATABASE_PORT = "5432"
DATABASE_NAME = "bot_factory_db"

# To'liq ulanish manzili (Connection String)
DATABASE_URL = f"postgresql+psycopg://{DATABASE_USER}:{DATABASE_PASSWORD}@{DATABASE_HOST}:{DATABASE_PORT}/{DATABASE_NAME}"