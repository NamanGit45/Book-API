from sqlalchemy import select
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.core.exceptions import DuplicateBook, BookNotFound
from app.models.book import Book
from app.schemas.book import BookCreate, BookUpdate


def _commit(db: Session) -> None:
    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        if exc.orig.diag.constraint_name == "uq_books_owner_title_author":
            raise DuplicateBook() from exc
        raise


def create_book(db: Session, owner_id: int, data: BookCreate) -> Book:
    book = Book(**data.model_dump(), owner_id=owner_id)
    db.add(book)
    _commit(db)
    db.refresh(book)
    return book


def get_book_or_404(db: Session, book_id: int) -> Book:
    book = db.get(Book, book_id)
    if book is None:
        raise BookNotFound(book_id)
    return book


# def get_book(db: Session, book_id: int) -> Book | None:
#     return db.get(Book, book_id)


def list_books(
    db: Session, owner_id: int, author: str | None, skip: int, limit: int
) -> list[Book]:
    query = select(Book).where(Book.owner_id == owner_id)
    if author:
        query = query.where(Book.author == author)
    query = query.order_by(Book.id).offset(skip).limit(limit)
    return list(db.scalars(query).all())


def update_book(db: Session, book: Book, data: BookUpdate) -> Book:
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(book, key, value)
    # db.commit()
    _commit(db)
    db.refresh(book)
    return book


def delete_book(db: Session, book: Book) -> None:
    db.delete(book)
    db.commit()
