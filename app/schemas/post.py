from typing import Optional
from pydantic import BaseModel, Field, field_validator

class PostAuthorResponse(BaseModel):
    name: str
    email: str

    model_config = {
        "from_attributes": True
    }

class PostCreate(BaseModel):
    title: str = Field(..., description="The title of the post")
    content: str = Field(..., description="The content of the post")
    author_id: int = Field(..., description="The ID of the author")

    @field_validator("title", "content")
    @classmethod
    def validate_not_empty(cls, v: str, info) -> str:
        if not isinstance(v, str):
            raise ValueError(f"{info.field_name} must be a string")
        if not v or not v.strip():
            raise ValueError(f"{info.field_name} must not be empty or whitespace only")
        return v.strip()

class PostUpdate(BaseModel):
    title: Optional[str] = Field(None, description="The title of the post")
    content: Optional[str] = Field(None, description="The content of the post")

    @field_validator("title", "content")
    @classmethod
    def validate_not_empty(cls, v: Optional[str], info) -> Optional[str]:
        if v is not None:
            if not isinstance(v, str):
                raise ValueError(f"{info.field_name} must be a string")
            if not v or not v.strip():
                raise ValueError(f"{info.field_name} must not be empty or whitespace only")
            return v.strip()
        return v

class PostResponse(BaseModel):
    id: int
    title: str
    content: str
    author_id: int

    model_config = {
        "from_attributes": True
    }

class PostWithAuthorResponse(BaseModel):
    id: int
    title: str
    content: str
    author_id: int
    author: PostAuthorResponse

    model_config = {
        "from_attributes": True
    }
