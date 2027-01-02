from typing import Annotated
from fastapi import APIRouter, Query
from app.core.dependencies import CurrentUser, DbSession
from app.schemas.book import BookCreate, BookResponse
from app.schemas.user import UserCreate, UserResponse
from app.services import book as book_service
from app.services import user as user_service

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/me", response_model=UserResponse)
def read_me(current_user: CurrentUser):
    return current_user
