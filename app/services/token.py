from datetime import datetime, timedelta, timezone
from sqlalchemy import select, update
from sqlalchemy.orm import Session
from app.core.config import settings
from app.core.exceptions import InvalidToken
from app.core.security import create_access_token, create_refresh_token, hash_token
from app.models.refresh_token import RefreshToken
from app.schemas.user import Token


def issue_tokens(db: Session, user_id: int) -> Token:
    raw = create_refresh_token()
    expires = datetime.now(timezone.utc) + timedelta(
        days=settings.refresh_token_expire_days
    )
    db.add(
        RefreshToken(user_id=user_id, token_hash=hash_token(raw), expires_at=expires)
    )
    db.commit()
    return Token(access_token=create_access_token(user_id), refresh_token=raw)


def _find(db: Session, raw: str) -> RefreshToken | None:
    query = select(RefreshToken).where(RefreshToken.token_hash == hash_token(raw))
    return db.scalar(query.with_for_update())  # lock the row


def rotate_tokens(db: Session, raw: str) -> Token:
    token = _find(db, raw)
    if token is None or token.expires_at < datetime.now(timezone.utc):
        raise InvalidToken()
    if token.revoked:  # reused, so possibly stolen: revoke them all
        db.execute(
            update(RefreshToken)
            .where(RefreshToken.user_id == token.user_id)
            .values(revoked=True)
        )
        db.commit()
        raise InvalidToken()
    token.revoked = True
    return issue_tokens(db, token.user_id)


def revoke_token(db: Session, raw: str) -> None:
    token = _find(db, raw)
    if token:
        token.revoked = True
        db.commit()
