from typing import Optional
from pydantic import BaseModel, EmailStr, Field, field_validator

class AuthorBase(BaseModel):
    name: str
    email: EmailStr

class AuthorCreate(BaseModel):
    name: str = Field(..., description="The name of the author")
    email: EmailStr = Field(..., description="The email address of the author")

    @field_validator("name")
    @classmethod
    def validate_name(cls, v: str) -> str:
        if not v or not v.strip():
            raise ValueError("name must not be empty or whitespace only")
        return v.strip()

class AuthorUpdate(BaseModel):
    name: Optional[str] = Field(None, description="The name of the author")
    email: Optional[EmailStr] = Field(None, description="The email address of the author")

    @field_validator("name")
    @classmethod
    def validate_name(cls, v: Optional[str]) -> Optional[str]:
        if v is not None:
            if not v or not v.strip():
                raise ValueError("name must not be empty or whitespace only")
            return v.strip()
        return v

class AuthorResponse(BaseModel):
    id: int
    name: str
    email: EmailStr

    model_config = {
        "from_attributes": True
    }
