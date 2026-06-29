# app/services/knowledge_service.py
from sqlalchemy.orm import Session
from app.models.knowledge import UserKnowledge
from app.models.chat import ChatHistory
from app.models.stats import LearningStats
from datetime import date

# 关键词映射（够用即可）
KEYWORDS = {
    "三角函数": ["sin", "cos", "tan", "三角函数"],
    "二次函数": ["二次函数", "顶点式", "抛物线"],
    "概率统计": ["概率", "统计", "期望", "方差"],
    "定语从句": ["定语从句", "关系代词", "who", "which"],
    "勾股定理": ["勾股定理", "直角三角形"],
    "欧姆定律": ["欧姆定律", "电流", "电压", "电阻"],
    "Python基础": ["Python", "def", "class", "列表", "字典"],
    "作文结构": ["作文", "议论文", "记叙文"],
}

def extract_points(text: str) -> list:
    """提取知识点（关键词匹配，够用）"""
    found = []
    for point, keywords in KEYWORDS.items():
        for kw in keywords:
            if kw.lower() in text.lower():
                found.append(point)
                break
    return list(set(found))

def update_knowledge(db: Session, user_id: str, question: str, answer: str):
    """更新知识图谱（合并了旧版的 analyze_understanding）"""
    points = extract_points(question + " " + answer)
    if not points:
        return
    # 简单评分：提问长度 + 是否有追问词
    gain = 0.02 + (0.01 if len(question) > 15 else 0) + (0.02 if "?" in question else 0)
    for point in points:
        rec = db.query(UserKnowledge).filter(
            UserKnowledge.user_id == user_id,
            UserKnowledge.knowledge_point == point
        ).first()
        if rec:
            rec.mastery_level = min(1.0, float(rec.mastery_level) + gain)
            rec.question_count += 1
        else:
            db.add(UserKnowledge(
                user_id=user_id,
                knowledge_point=point,
                mastery_level=0.3 + gain,
                question_count=1
            ))
    db.commit()

def get_user_knowledge(db: Session, user_id: str) -> dict:
    """获取用户知识图谱，无记录时返回默认值并初始化"""
    records = db.query(UserKnowledge).filter(
        UserKnowledge.user_id == user_id,
        UserKnowledge.mastery_level < 1.0
    ).all()
    if records:
        return {r.knowledge_point: float(r.mastery_level) for r in records}
    # 无记录 → 初始化默认值
    defaults = {"三角函数": 0.34, "二次函数": 0.75, "概率统计": 0.68, "定语从句": 0.62}
    for point, level in defaults.items():
        db.add(UserKnowledge(user_id=user_id, knowledge_point=point, mastery_level=level))
    db.commit()
    return defaults

def save_chat(db: Session, user_id: str, role: str, content: str):
    """保存对话记录"""
    db.add(ChatHistory(user_id=user_id, role=role, content=content))
    db.commit()

def update_stats(db: Session, user_id: str):
    """更新学习统计"""
    stats = db.query(LearningStats).filter(LearningStats.user_id == user_id).first()
    today = date.today()
    if stats:
        stats.total_questions += 1
        if stats.last_study_date != today:
            stats.study_days += 1
            stats.streak_days = stats.streak_days + 1 if stats.last_study_date and (today - stats.last_study_date).days == 1 else 1
            stats.last_study_date = today
    else:
        db.add(LearningStats(
            user_id=user_id,
            total_questions=1,
            study_days=1,
            streak_days=1,
            last_study_date=today
        ))
    db.commit()