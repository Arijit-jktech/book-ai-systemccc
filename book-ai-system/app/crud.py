from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from .models import Book, Review
from .schemas import BookCreate, ReviewCreate

async def create_book(db: AsyncSession, book_in: BookCreate, summary=None):
    book = Book(
        title=book_in.title,
        author=book_in.author,
        genre=book_in.genre,
        year_published=book_in.year_published,
        summary=summary
    )
    db.add(book)
    await db.commit()
    await db.refresh(book)
    return book
