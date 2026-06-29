# app/api/v1/chat.py
from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.core.database import get_db
from app.services.deepseek_service import stream_chat
from app.services.knowledge_service import (
    get_user_knowledge, update_knowledge, save_chat, update_stats
)

router = APIRouter()

class AskReq(BaseModel):
    user_id: str
    question: str

@router.post("/api/ask")
async def ask(req: AskReq, db: Session = Depends(get_db)):
    # 保存用户问题
    save_chat(db, req.user_id, "user", req.question)

    async def generate():
        full = ""
        async for chunk in stream_chat(req.question):
            full += chunk
            yield chunk
        # 流结束后更新知识图谱
        update_knowledge(db, req.user_id, req.question, full)
        save_chat(db, req.user_id, "assistant", full)
        update_stats(db, req.user_id)

    return StreamingResponse(
        generate(),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache", "Connection": "keep-alive"}
    )

@router.get("/api/knowledge/{user_id}")
def get_knowledge(user_id: str, db: Session = Depends(get_db)):
    return {"code": 200, "knowledge": get_user_knowledge(db, user_id)}