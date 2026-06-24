from typing import Optional

from pydantic import BaseModel, Field


class BookPayload(BaseModel):
    title: str
    author: str
    description: Optional[str] = ""
    publisher: Optional[str] = ""
    pages: Optional[int] = None
    cover_url: Optional[str] = ""
    isbn: Optional[str] = ""
    language: Optional[str] = "ru"
    year: Optional[int] = None
    category: Optional[str] = "16+"
    status: Optional[str] = "available"
    favorite: Optional[bool] = False
    reserved: Optional[bool] = False
    themes: list[str] = Field(default_factory=list)
