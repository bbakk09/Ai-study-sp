from sqlalchemy import Column, Integer, String, Text, TIMESTAMP
from sqlalchemy.sql import func
from app.core.database import Base


class JoinRequest(Base):
    __tablename__ = "join_requests"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(50), nullable=False)
    phone = Column(String(20), nullable=False)
    email = Column(String(100), nullable=False)
    position = Column(String(100), nullable=False)
    intro = Column(Text, nullable=True)
    resume_filename = Column(String(200), nullable=True)
    created_at = Column(TIMESTAMP, server_default=func.now())
    