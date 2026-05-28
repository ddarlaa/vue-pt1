from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
import json
import os

app = FastAPI(title="ElectroLibrary API")

# Настройка CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Модель данных книги
class Book(BaseModel):
    id: Optional[int] = None
    title: str
    author: str
    description: Optional[str] = ""
    publisher: Optional[str] = ""
    pages: Optional[int] = None
    cover_url: Optional[str] = ""
    isbn: Optional[str] = ""
    language: Optional[str] = "ru"
    created_at: Optional[str] = None

class BookCreate(BaseModel):
    title: str
    author: str
    description: Optional[str] = ""
    publisher: Optional[str] = ""
    pages: Optional[int] = None

# Моковые данные
MOCK_BOOKS = [
    {
        "id": 1,
        "title": "Война и мир",
        "author": "Лев Толстой",
        "description": "Роман-эпопея Льва Толстого, описывающий русское общество в эпоху войн против Наполеона в 1805—1812 годах.",
        "publisher": "Эксмо",
        "pages": 1225,
        "cover_url": "https://img.freepik.com/free-vector/abstract-elegant-winter-book-cover_23-2148798745.jpg",
        "isbn": "978-5-389-06246-7",
        "language": "ru",
        "created_at": "2024-01-15T10:00:00"
    },
    {
        "id": 2,
        "title": "Преступление и наказание",
        "author": "Фёдор Достоевский",
        "description": "Роман о молодом человеке, который решается на убийство и переживает глубокие психологические переживания.",
        "publisher": "АСТ",
        "pages": 671,
        "cover_url": "https://img.freepik.com/free-vector/abstract-elegant-winter-book-cover_23-2148798745.jpg",
        "isbn": "978-5-17-105915-6",
        "language": "ru",
        "created_at": "2024-01-16T10:00:00"
    },
    {
        "id": 3,
        "title": "1984",
        "author": "Джордж Оруэлл",
        "description": "Антиутопический роман о тоталитарном обществе, где Большой Брат следит за каждым.",
        "publisher": "Питер",
        "pages": 328,
        "cover_url": "https://img.freepik.com/free-vector/abstract-elegant-winter-book-cover_23-2148798745.jpg",
        "isbn": "978-5-4461-1248-0",
        "language": "ru",
        "created_at": "2024-01-17T10:00:00"
    },
    {
        "id": 4,
        "title": "Мастер и Маргарита",
        "author": "Михаил Булгаков",
        "description": "Роман о дьяволе и его свите, посетивших Москву 1930-х годов.",
        "publisher": "Эксмо",
        "pages": 480,
        "cover_url": "https://img.freepik.com/free-vector/abstract-elegant-winter-book-cover_23-2148798745.jpg",
        "isbn": "978-5-389-15678-4",
        "language": "ru",
        "created_at": "2024-01-18T10:00:00"
    },
    {
        "id": 5,
        "title": "To Kill a Mockingbird",
        "author": "Harper Lee",
        "description": "A novel about racial injustice and the destruction of innocence in the American South.",
        "publisher": "J.B. Lippincott & Co.",
        "pages": 281,
        "cover_url": "https://img.freepik.com/free-vector/abstract-elegant-winter-book-cover_23-2148798745.jpg",
        "isbn": "978-0-06-112008-4",
        "language": "en",
        "created_at": "2024-01-19T10:00:00"
    }
]

# Загрузка данных из файла или использование моковых данных
def load_books():
    if os.path.exists('books.json'):
        with open('books.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    return MOCK_BOOKS

def save_books(books):
    with open('books.json', 'w', encoding='utf-8') as f:
        json.dump(books, f, ensure_ascii=False, indent=2)

# Инициализация данных
books = load_books()

# GET - получить все книги
@app.get("/api/books")
async def get_books():
    return books

# GET - получить книгу по ID
@app.get("/api/books/{book_id}")
async def get_book(book_id: int):
    book = next((b for b in books if b["id"] == book_id), None)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

# POST - создать новую книгу
@app.post("/api/books")
async def create_book(book: BookCreate):
    new_id = max([b["id"] for b in books], default=0) + 1
    new_book = {
        "id": new_id,
        "title": book.title,
        "author": book.author,
        "description": book.description,
        "publisher": book.publisher,
        "pages": book.pages,
        "cover_url": "https://img.freepik.com/free-vector/abstract-elegant-winter-book-cover_23-2148798745.jpg",
        "isbn": "",
        "language": "ru",
        "created_at": datetime.now().isoformat()
    }
    books.append(new_book)
    save_books(books)
    return new_book

# Health check endpoint
@app.get("/api/health")
async def health_check():
    return {"status": "ok", "message": "ElectroLibrary API is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)