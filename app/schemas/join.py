from pydantic import BaseModel, EmailStr, Field, validator
from typing import Optional
import re


class JoinRequestCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=50, description="姓名")
    phone: str = Field(..., description="手机号")
    email: EmailStr = Field(..., description="邮箱")
    position: str = Field(..., min_length=1, max_length=100)
    intro: Optional[str] = Field(None, max_length=500)

    @validator('phone')
    def validate_phone(cls, v):
        # 简单手机号格式校验（中国大陆）
        if not re.match(r'^1[3-9]\d{9}$', v):
            raise ValueError('手机号格式不正确')
        return v
