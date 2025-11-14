from pydantic import BaseModel, Field
from typing import Optional

class ReviewCreate(BaseModel):
    user_id: str
    review_text: str
    rating: float = Field(..., ge=0.0, le=5.0)

class ReviewRead(ReviewCreate):
    id: int
    class Config:
        orm_mode = True

class BookCreate(BaseModel):
    title: str
    author: str
    genre: Optional[str]
    year_published: Optional[int]
    content: Optional[str]

class BookRead(BaseModel):
    id: int
    title: str
    author: str
    genre: Optional[str]
    year_published: Optional[int]
    summary: Optional[str]
    class Config:
        orm_mode = True
