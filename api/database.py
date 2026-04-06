# api/database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os

# ---------------------------------------------
# رابط Neon DB (PostgreSQL) الحقيقي
# يمكنك وضعه في متغير بيئة DATABASE_URL
# ---------------------------------------------
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://neondb_owner:npg_1Bd9WTVufHRK@ep-long-waterfall-a7crphax-pooler.ap-southeast-2.aws.neon.tech/neondb?sslmode=require&channel_binding=require"
)

# ---------------------------------------------
# إنشاء محرك الاتصال
# ---------------------------------------------
engine = create_engine(
    DATABASE_URL,
    connect_args={},  # PostgreSQL لا يحتاج check_same_thread
)

# ---------------------------------------------
# جلسات التعامل مع قاعدة البيانات
# ---------------------------------------------
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# ---------------------------------------------
# قاعدة البيانات الأساسية (Base) لتعريف النماذج
# ---------------------------------------------
Base = declarative_base()