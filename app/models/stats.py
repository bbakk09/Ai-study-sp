from sqlalchemy import Column, Integer, String, Date, TIMESTAMP
from sqlalchemy.sql import func
from app.core.database import Base

class LearningStats(Base):
    __tablename__ = "learning_stats"
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(String(36), nullable=False, unique=True)
    total_questions = Column(Integer, default=0)
    study_days = Column(Integer, default=0)
    streak_days = Column(Integer, default=0)
    last_study_date = Column(Date, nullable=True)
    updated_at = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())