from datetime import datetime
from pathlib import Path
import json
import os
import sqlite3

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from models import BookPayload


app = FastAPI(title="ElectroLibrary API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = Path(os.getenv("DATA_DIR", BASE_DIR / "data"))
DB_PATH = DATA_DIR / "tasks.db"


DEFAULT_BOOKS = [
    {
        "title": "Война и мир",
        "author": "Лев Толстой",
        "description": "Роман-эпопея о русском обществе в эпоху войн против Наполеона.",
        "publisher": "Эксмо",
        "pages": 1225,
        "cover_url": "https://covers.openlibrary.org/b/isbn/9785389062467-L.jpg",
        "isbn": "978-5-389-06246-7",
        "language": "ru",
        "year": 1869,
        "category": "16+",
        "status": "available",
        "favorite": False,
        "reserved": False,
        "themes": ["классика", "история"],
    },
    {
        "title": "Преступление и наказание",
        "author": "Федор Достоевский",
        "description": "Роман о выборе, вине и внутренней борьбе человека.",
        "publisher": "АСТ",
        "pages": 671,
        "cover_url": "https://covers.openlibrary.org/b/isbn/9785171123949-L.jpg",
        "isbn": "978-5-17-112394-9",
        "language": "ru",
        "year": 1866,
        "category": "16+",
        "status": "available",
        "favorite": True,
        "reserved": False,
        "themes": ["классика", "психология"],
    },
    {
        "title": "1984",
        "author": "George Orwell",
        "description": "Антиутопия о мире тотального контроля и борьбе за свободу.",
        "publisher": "Питер",
        "pages": 328,
        "cover_url": "https://covers.openlibrary.org/b/isbn/9780451524935-L.jpg",
        "isbn": "978-0-451-52493-5",
        "language": "en",
        "year": 1949,
        "category": "16+",
        "status": "borrowed",
        "favorite": False,
        "reserved": True,
        "themes": ["антиутопия", "политика"],
    },
]


def get_connection():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def row_to_book(row):
    book = dict(row)
    book["favorite"] = bool(book["favorite"])
    book["reserved"] = bool(book["reserved"])
    book["themes"] = json.loads(book["themes"] or "[]")
    return book


def book_to_db_values(book: BookPayload, created_at: Optional[str] = None):
    return {
        "title": book.title,
        "author": book.author,
        "description": book.description or "",
        "publisher": book.publisher or "",
        "pages": book.pages,
        "cover_url": book.cover_url or "",
        "isbn": book.isbn or "",
        "language": book.language or "ru",
        "year": book.year,
        "category": book.category or "16+",
        "status": book.status or "available",
        "favorite": int(bool(book.favorite)),
        "reserved": int(bool(book.reserved)),
        "themes": json.dumps(book.themes or [], ensure_ascii=False),
        "created_at": created_at or datetime.now().isoformat(),
    }


def init_db():
    with get_connection() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                description TEXT DEFAULT '',
                publisher TEXT DEFAULT '',
                pages INTEGER,
                cover_url TEXT DEFAULT '',
                isbn TEXT DEFAULT '',
                language TEXT DEFAULT 'ru',
                year INTEGER,
                category TEXT DEFAULT '16+',
                status TEXT DEFAULT 'available',
                favorite INTEGER DEFAULT 0,
                reserved INTEGER DEFAULT 0,
                themes TEXT DEFAULT '[]',
                created_at TEXT NOT NULL
            )
            """
        )
        count = connection.execute("SELECT COUNT(*) FROM books").fetchone()[0]

        if count == 0:
            for book in DEFAULT_BOOKS:
                payload = BookPayload(**book)
                values = book_to_db_values(payload)
                connection.execute(
                    """
                    INSERT INTO books (
                        title, author, description, publisher, pages, cover_url,
                        isbn, language, year, category, status, favorite,
                        reserved, themes, created_at
                    )
                    VALUES (
                        :title, :author, :description, :publisher, :pages,
                        :cover_url, :isbn, :language, :year, :category,
                        :status, :favorite, :reserved, :themes, :created_at
                    )
                    """,
                    values,
                )


@app.on_event("startup")
async def startup():
    init_db()


@app.get("/api/books")
async def get_books():
    with get_connection() as connection:
        rows = connection.execute("SELECT * FROM books ORDER BY id").fetchall()
    return [row_to_book(row) for row in rows]


@app.get("/api/books/{book_id}")
async def get_book(book_id: int):
    with get_connection() as connection:
        row = connection.execute("SELECT * FROM books WHERE id = ?", (book_id,)).fetchone()

    if row is None:
        raise HTTPException(status_code=404, detail="Book not found")

    return row_to_book(row)


@app.post("/api/books")
async def create_book(book: BookPayload):
    values = book_to_db_values(book)

    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO books (
                title, author, description, publisher, pages, cover_url,
                isbn, language, year, category, status, favorite,
                reserved, themes, created_at
            )
            VALUES (
                :title, :author, :description, :publisher, :pages,
                :cover_url, :isbn, :language, :year, :category,
                :status, :favorite, :reserved, :themes, :created_at
            )
            """,
            values,
        )
        book_id = cursor.lastrowid
        row = connection.execute("SELECT * FROM books WHERE id = ?", (book_id,)).fetchone()

    return row_to_book(row)


@app.put("/api/books/{book_id}")
async def update_book(book_id: int, book: BookPayload):
    existing = await get_book(book_id)
    values = book_to_db_values(book, created_at=existing["created_at"])
    values["id"] = book_id

    with get_connection() as connection:
        connection.execute(
            """
            UPDATE books SET
                title = :title,
                author = :author,
                description = :description,
                publisher = :publisher,
                pages = :pages,
                cover_url = :cover_url,
                isbn = :isbn,
                language = :language,
                year = :year,
                category = :category,
                status = :status,
                favorite = :favorite,
                reserved = :reserved,
                themes = :themes,
                created_at = :created_at
            WHERE id = :id
            """,
            values,
        )
        row = connection.execute("SELECT * FROM books WHERE id = ?", (book_id,)).fetchone()

    return row_to_book(row)


@app.delete("/api/books/{book_id}")
async def delete_book(book_id: int):
    await get_book(book_id)

    with get_connection() as connection:
        connection.execute("DELETE FROM books WHERE id = ?", (book_id,))

    return {"deleted": True, "id": book_id}


@app.get("/api/health")
async def health_check():
    return {"status": "ok", "message": "ElectroLibrary API is running"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
