# app/api/v1/auth.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel, Field
import bcrypt
from app.core.database import get_db
from app.models.user import User
from app.services.knowledge_service import get_user_knowledge

router = APIRouter()

# ---------- 简化的密码工具（直接用 bcrypt） ----------
def hash_pw(pw: str) -> str:
    return bcrypt.hashpw(pw.encode(), bcrypt.gensalt()).decode()

def verify_pw(pw: str, hashed: str) -> bool:
    return bcrypt.checkpw(pw.encode(), hashed.encode())

# ---------- 请求模型 ----------
class RegisterReq(BaseModel):
    username: str = Field(..., min_length=2, max_length=50)
    password: str = Field(..., min_length=4, max_length=72)  # bcrypt 限制

class LoginReq(BaseModel):
    username: str
    password: str

# ---------- 注册 ----------
@router.post("/api/register")
def register(req: RegisterReq, db: Session = Depends(get_db)):
    if db.query(User).filter(User.username == req.username).first():
        raise HTTPException(400, "用户名已存在")
    user = User(username=req.username, hashed_password=hash_pw(req.password))
    db.add(user)
    db.commit()
    db.refresh(user)
    return {"code": 200, "message": "注册成功", "user_id": user.id}

# ---------- 登录 ----------
@router.post("/api/login")
def login(req: LoginReq, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == req.username).first()
    if not user or not verify_pw(req.password, user.hashed_password):
        raise HTTPException(400, "用户名或密码错误")
    return {
        "code": 200,
        "message": "登录成功",
        "user_id": user.id,
        "username": user.username,
        "knowledge": get_user_knowledge(db, user.id)
    }