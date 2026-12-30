from fastapi import APIRouter, status
from app.core.dependencies import DbSession
from app.schemas.book import BookResponse, BookUpdate
from app.services import book as book_service

router = APIRouter(prefix="/books", tags=["books"])


@router.get("/{book_id}", response_model=BookResponse)
def get_book(book_id: int, db: DbSession):
    return book_service.get_book_or_404(db, book_id)


@router.patch("/{book_id}", response_model=BookResponse)
def update_book(book_id: int, data: BookUpdate, db: DbSession):
    book = book_service.get_book_or_404(db, book_id)
    return book_service.update_book(db, book, data)


@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id: int, db: DbSession):
    book = book_service.get_book_or_404(db, book_id)
    book_service.delete_book(db, book)
