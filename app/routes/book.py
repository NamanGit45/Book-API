from typing import Annotated

from fastapi import APIRouter, Depends, Query, status, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.services import book as book_service
from app.schemas.book import BookCreate, BookUpdate, BookResponse

router  = APIRouter(prefix="/books", tags=["books"])
DbSession = Annotated[Session, Depends(get_db)]

@router.post("/", response_model=BookResponse, status_code = status.HTTP_201_CREATED)
def create_book(data: BookCreate, db: DbSession):
    return book_service.create_book(db, data)

@router.get("/{book_id}", response_model=BookResponse)
def get_book(book_id: int, db: DbSession):
    return book_service.get_book_or_404(db, book_id)
    # book = book_service.get_book(db, book_id)
    # if not book:
    #     raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    # return book

@router.get("/", response_model=list[BookResponse])
def list_books(db: DbSession, 
               author: str | None = None, 
               skip: Annotated[int, Query(ge=0)] = 0, 
               limit: Annotated[int, Query(ge=1, le=100)] = 10):
    return book_service.list_books(db, author, skip, limit)

@router.patch("/{book_id}", response_model=BookResponse)
def update_book(book_id: int, data: BookUpdate, db: DbSession):
    book = book_service.get_book_or_404(db, book_id)
    return book_service.update_book(db, book, data)
    # book = book_service.get_book(db, book_id)
    # if not book:
    #     raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    # return book_service.update_book(db, book, data)


@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id: int, db: DbSession):
    # book = book_service.get_book(db, book_id)
    book = book_service.get_book_or_404(db, book_id)
    # if not book:
    #     raise HTTPException(
    #         status_code=status.HTTP_404_NOT_FOUND, detail="Book not found"
    #     )
    book_service.delete_book(db, book)
    return None
