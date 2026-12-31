from sqlalchemy import Select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.core.exceptions import DuplicateEmail, UserNotFound, InvalidCredentials
from app.core.security import hash_password, verify_password
from app.models.user import User
from app.schemas.user import UserCreate

DUMMY_HASH = hash_password("dummy-password")


def create_user(db: Session, data: UserCreate) -> User:
    user = User(
        name=data.name,
        email=data.email.lower(),
        hashed_password=hash_password(data.password),
                )
    db.add(user)
    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        raise DuplicateEmail() from exc
    db.refresh(user)
    return user

def authenticate_user(db: Session, email: str, password: str) -> User:
    user = db.scalar(Select(User).where(User.email == email.lower()))
    hashed = user.hashed_password if user else DUMMY_HASH
    password_ok = verify_password(password, hashed)
    if user is None or not password_ok:
        raise InvalidCredentials()
    return user


def get_user_or_404(db: Session, user_id: int) -> User:
    user = db.get(User, user_id)
    if user is None:
        raise UserNotFound(user_id)
    return user
