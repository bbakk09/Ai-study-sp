# app/api/v1/admin.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.core.database import get_db
from app.models.user import User
from app.models.knowledge import UserKnowledge
from app.models.chat import ChatHistory
from app.models.stats import LearningStats
from datetime import date

router = APIRouter(prefix="/api/admin", tags=["admin"])

@router.get("/stats")
def get_stats(db: Session = Depends(get_db)):
    total_users = db.query(User).count()
    total_questions = db.query(ChatHistory).filter(ChatHistory.role == "user").count()
    avg_mastery = db.query(func.avg(UserKnowledge.mastery_level)).scalar() or 0
    active_users = db.query(LearningStats).filter(
        LearningStats.last_study_date == date.today()
    ).count()
    return {
        "code": 200,
        "data": {
            "users": total_users,
            "questions": total_questions,
            "avg_mastery": round(float(avg_mastery) * 100, 1),
            "active_users": active_users
        }
    }

@router.get("/users")
def get_users(db: Session = Depends(get_db)):
    result = []
    for u in db.query(User).all():
        stats = db.query(LearningStats).filter(LearningStats.user_id == u.id).first()
        knowledge = db.query(UserKnowledge).filter(UserKnowledge.user_id == u.id).all()
        avg_mastery = sum(float(k.mastery_level) for k in knowledge) / len(knowledge) if knowledge else 0
        result.append({
            "id": u.id,
            "username": u.username,
            "questions": stats.total_questions if stats else 0,
            "mastery": round(avg_mastery * 100, 1),
            "days": stats.study_days if stats else 0,
            "status": "active" if stats and stats.streak_days > 0 else "learning",
        })
    return {"code": 200, "data": result}

@router.get("/knowledge")
def get_knowledge(db: Session = Depends(get_db)):
    points = db.query(
        UserKnowledge.knowledge_point,
        func.avg(UserKnowledge.mastery_level),
        func.count(UserKnowledge.user_id),
        func.avg(UserKnowledge.question_count)
    ).group_by(UserKnowledge.knowledge_point).all()
    return {
        "code": 200,
        "data": [{
            "name": p[0],
            "mastery": round(float(p[1]) * 100, 1) if p[1] else 0,
            "count": p[2],
            "avg_q": round(p[3] or 0, 1)
        } for p in points]
    }

@router.get("/history")
def get_history(db: Session = Depends(get_db), limit: int = 100):
    rows = db.query(ChatHistory, User.username).join(
        User, ChatHistory.user_id == User.id
    ).filter(ChatHistory.role == "user"
    ).order_by(ChatHistory.created_at.desc()).limit(limit).all()
    result = []
    for h, username in rows:
        reply = db.query(ChatHistory).filter(
            ChatHistory.user_id == h.user_id,
            ChatHistory.role == "assistant",
            ChatHistory.created_at > h.created_at
        ).order_by(ChatHistory.created_at.asc()).first()
        result.append({
            "user": username,
            "question": h.content[:100],
            "answer": reply.content[:100] if reply else "",
            "points": h.knowledge_points or "未分类",
            "time": h.created_at.strftime("%Y-%m-%d %H:%M") if h.created_at else ""
        })
    return {"code": 200, "data": result}