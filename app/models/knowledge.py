from sqlalchemy import Column, Integer, String, DECIMAL, TIMESTAMP, UniqueConstraint
from sqlalchemy.sql import func
from app.core.database import Base

class UserKnowledge(Base):
    __tablename__ = "user_knowledge"
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(String(36), nullable=False)
    knowledge_point = Column(String(100), nullable=False)
    mastery_level = Column(DECIMAL(3,2), default=0.00)
    question_count = Column(Integer, default=0)
    last_practiced = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())
    __table_args__ = (UniqueConstraint('user_id', 'knowledge_point'),)