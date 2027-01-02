from typing import Annotated
from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from app.core.dependencies import DbSession
from app.core.security import create_access_token
from app.schemas.user import Token, UserCreate, UserResponse, RefreshRequest
from app.services import user as user_service
from app.services import token as token_service

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/signup", response_model=UserResponse, status_code=201)
def signup(data: UserCreate, db: DbSession):
    return user_service.create_user(db, data)


@router.post("/login", response_model=Token)
def login(form: Annotated[OAuth2PasswordRequestForm, Depends()], db: DbSession):
    user = user_service.authenticate_user(db, form.username, form.password)
    return token_service.issue_tokens(db, user.id)


@router.post("/refresh", response_model=Token)
def refresh(data: RefreshRequest, db: DbSession):
    return token_service.rotate_tokens(db, data.refresh_token)


@router.post("/logout", status_code=204)
def logout(data: RefreshRequest, db: DbSession):
    token_service.revoke_token(db, data.refresh_token)
