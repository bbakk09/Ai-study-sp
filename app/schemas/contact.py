from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class ContactMessageCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=50)
    email: EmailStr
    subject: Optional[str] = Field(None, max_length=200)
    message: str = Field(..., min_length=1, max_length=1000)
