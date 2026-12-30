from typing import Annotated
from sqlalchemy.orm import Session
from fastapi import Depends
from app.db.database import get_db
from app.models.user import User
from app.services import user as user_service

DbSession = Annotated[Session, Depends(get_db)]

def get_existing_user(user_id:int , db: DbSession)-> User:
    return user_service.get_user_or_404(db, user_id)

ExistingUser = Annotated[User, Depends(get_existing_user)]
