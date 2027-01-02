from typing import Annotated
import jwt
from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from app.core.exceptions import BookNotFound, InvalidToken
from app.core.security import decode_access_token
from app.db.database import get_db
from app.models.book import Book
from app.models.user import User
from app.services import book as book_service

DbSession = Annotated[Session, Depends(get_db)]
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")


def get_current_user(
    token: Annotated[str, Depends(oauth2_scheme)], db: DbSession
) -> User:
    try:
        user_id = decode_access_token(token)
    except (jwt.InvalidTokenError, ValueError) as exc:
        raise InvalidToken() from exc
    user = db.get(User, user_id)
    if user is None:
        raise InvalidToken()
    return user


CurrentUser = Annotated[User, Depends(get_current_user)]


def get_owned_book(book_id: int, current_user: CurrentUser, db: DbSession) -> Book:
    book = book_service.get_book_or_404(db, book_id)
    if book.owner_id != current_user.id:
        raise BookNotFound(book_id)
    return book


OwnedBook = Annotated[Book, Depends(get_owned_book)]
