from typing import Annotated
from sqlalchemy.orm import Session
from fastapi import Depends
from app.db.database import get_db
from app.models.user import User
from app.services import user as user_service
import jwt
from fastapi.security import OAuth2PasswordBearer
from app.core.exceptions import InvalidToken
from app.core.security import decode_access_token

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
def get_existing_user(user_id:int , db: DbSession)-> User:
    return user_service.get_user_or_404(db, user_id)

ExistingUser = Annotated[User, Depends(get_existing_user)]
