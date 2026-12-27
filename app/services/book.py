from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.book import Book
from app.schemas.book import BookCreate, BookUpdate


def create_book(db: Session, data: BookCreate) -> Book:
    book = Book(**data.model_dump())
    db.add(book)
    db.commit()
    db.refresh(book)
    return book


def get_book(db: Session, book_id: int) -> Book | None:
    return db.get(Book, book_id)


def list_books(
    db: Session,
    author: str | None = None,
    skip: int = 0,
    limit: int = 100,
) -> list[Book]:
    query = select(Book)
    if author:
        query = query.where(Book.author == author)
    query = query.order_by(Book.id).offset(skip).limit(limit)
    return list(db.scalars(query).all())


def update_book(db: Session, book: Book, data: BookUpdate) -> Book:
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(book, key, value)
    db.commit()
    db.refresh(book)
    return book


def delete_book(db: Session, book: Book) -> None:
    db.delete(book)
    db.commit()
