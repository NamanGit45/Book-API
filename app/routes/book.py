from typing import Annotated
from fastapi import APIRouter, Query
from app.core.dependencies import CurrentUser, DbSession, OwnedBook
from app.schemas.book import BookCreate, BookResponse, BookUpdate
from app.services import book as book_service

router = APIRouter(prefix="/books", tags=["books"])


@router.post("", response_model=BookResponse, status_code=201)
def create_book(data: BookCreate, user: CurrentUser, db: DbSession):
    return book_service.create_book(db, user.id, data)


@router.get("", response_model=list[BookResponse])
def list_books(
    user: CurrentUser,
    db: DbSession,
    author: str | None = None,
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
):
    return book_service.list_books(db, user.id, author, skip, limit)


@router.get("/{book_id}", response_model=BookResponse)
def get_book(book: OwnedBook):
    return book


@router.patch("/{book_id}", response_model=BookResponse)
def update_book(data: BookUpdate, book: OwnedBook, db: DbSession):
    return book_service.update_book(db, book, data)


@router.delete("/{book_id}", status_code=204)
def delete_book(book: OwnedBook, db: DbSession):
    book_service.delete_book(db, book)
