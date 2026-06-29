from fastapi import APIRouter, Depends, HTTPException, File, Form, UploadFile
from sqlalchemy.orm import Session
from pydantic import ValidationError
import os
import shutil
import uuid
from app.core.database import SessionLocal
from app.models.join import JoinRequest
from app.schemas.join import JoinRequestCreate

router = APIRouter()

UPLOAD_DIR = "uploads/resumes"
os.makedirs(UPLOAD_DIR, exist_ok=True)  # 自动创建目录


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/api/join")
async def submit_join(
        name: str = Form(...),
        phone: str = Form(...),
        email: str = Form(...),
        position: str = Form(...),
        intro: str = Form(None),
        resume: UploadFile = File(...),
        db: Session = Depends(get_db)
):
    # 1. 验证表单数据
    try:
        validated_data = JoinRequestCreate(
            name=name,
            phone=phone,
            email=email,
            position=position,
            intro=intro
        )
    except ValidationError as e:
        raise HTTPException(status_code=422, detail=e.errors())

    # 2. 验证文件类型和大小（前端也会验证，后端双重保障）
    allowed_extensions = ['.pdf', '.doc', '.docx']
    ext = os.path.splitext(resume.filename)[1].lower()
    if ext not in allowed_extensions:
        raise HTTPException(status_code=400, detail="仅支持 PDF/DOC/DOCX 格式文件")

    # 限制 5MB
    file_size = 0
    # 由于 UploadFile 是流式的，我们读取一段来限制大小，但最好一次性读取判断
    # 这里简单读取全部内容判断（小文件适用）
    content = await resume.read()
    if len(content) > 5 * 1024 * 1024:
        raise HTTPException(status_code=400, detail="文件大小不能超过 5MB")

    # 3. 保存文件
    # 生成唯一文件名，防止覆盖
    unique_name = f"{uuid.uuid4().hex}_{resume.filename}"
    file_path = os.path.join(UPLOAD_DIR, unique_name)
    with open(file_path, "wb") as f:
        f.write(content)

    # 4. 保存记录到数据库
    db_record = JoinRequest(
        name=validated_data.name,
        phone=validated_data.phone,
        email=validated_data.email,
        position=validated_data.position,
        intro=validated_data.intro,
        resume_filename=unique_name  # 或存储完整路径
    )
    db.add(db_record)
    db.commit()
    db.refresh(db_record)

    return {"code": 200, "message": "投递成功", "id": db_record.id}
