# app/core/database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# 直接从环境变量读取，不用 python-dotenv
import os
DATABASE_URL = os.getenv("DATABASE_URL", "mysql+pymysql://root:Mysql135@localhost/ai_sp?charset=utf8mb4")

engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# 一个函数搞定所有地方的 db 依赖
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()