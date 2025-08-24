from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import declarative_base
from app.core.config import DATABASE_URL

# Asinxron dvigatel yaratamiz
engine = create_async_engine(DATABASE_URL, echo=True)

# Asinxron sessiya yaratuvchi
SessionLocal = async_sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Barcha modellar uchun asos (Base Class)
Base = declarative_base()