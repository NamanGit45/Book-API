from typing import Annotated
from fastapi import APIRouter, Query
from app.core.dependencies import DbSession, ExistingUser
from app.schemas.book import BookCreate, BookResponse
from app.schemas.user import UserCreate, UserResponse
from app.services import book as book_service
from app.services import user as user_service

router = APIRouter(prefix="/users", tags=["users"])


@router.post("", response_model=UserResponse, status_code=201)
def create_user(data: UserCreate, db: DbSession):
    return user_service.create_user(db, data)


@router.post("/{user_id}/books", response_model=BookResponse, status_code=201)
def create_book(data: BookCreate, user: ExistingUser, db: DbSession):
    return book_service.create_book(db, user.id, data)


@router.get("/{user_id}/books", response_model=list[BookResponse])
def list_books(
    user: ExistingUser,
    db: DbSession,
    author: str | None = None,
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
):
    return book_service.list_books(db, user.id, author, skip, limit)
