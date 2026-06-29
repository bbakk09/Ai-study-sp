from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import ValidationError
from app.core.database import SessionLocal
from app.models.contact import ContactMessage
from app.schemas.contact import ContactMessageCreate

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/api/contact")
def submit_contact(
    data: ContactMessageCreate,  # 依赖 Pydantic 自动验证
    db: Session = Depends(get_db)
):
    # Pydantic 会自动验证，如果无效会返回 422
    new_msg = ContactMessage(
        name=data.name,
        email=data.email,
        subject=data.subject,
        message=data.message
    )
    db.add(new_msg)
    db.commit()
    db.refresh(new_msg)
    return {"code": 200, "message": "留言成功", "id": new_msg.id}
