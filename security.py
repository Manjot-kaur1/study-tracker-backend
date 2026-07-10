from pwdlib import PasswordHash
from datetime import datetime, timedelta, timezone
from config import settings
from jose import JWTError, jwt
from fastapi import HTTPException, Depends, Cookie
from sqlalchemy.orm import Session
from models import User
from database import get_db

password_hash = PasswordHash.recommended()


def hash_password(password: str) -> str:
    return password_hash.hash(password)


def verify_password(
    plain_password: str,
    hashed_password: str
) -> bool:

    return password_hash.verify(
        plain_password,
        hashed_password
    )


def create_access_token(
    data: dict,
    expires_delta: timedelta
) -> str:

    to_encode = data.copy()

    expire = datetime.now(timezone.utc) + expires_delta

    to_encode["exp"] = expire

    token = jwt.encode(
        to_encode,
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM
    )

    return token


def verify_access_token(token: str):

    try:

        payload = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM]
        )

        return payload

    except JWTError:

        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )


def get_current_user(
    access_token: str = Cookie(...),
    db: Session = Depends(get_db)
):

    payload = verify_access_token(access_token)

    user_id = payload["user_id"]

    user = (
        db.query(User)
        .filter(User.user_id == user_id)
        .first()
    )

    if user is None:

        raise HTTPException(
            status_code=401,
            detail="User not found"
        )

    return user