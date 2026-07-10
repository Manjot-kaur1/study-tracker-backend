from fastapi import (APIRouter,Depends,HTTPException,status,Response,Cookie)
from sqlalchemy.orm import Session
from database import get_db
from models import User
from Schemas.auth import LoginRequest
from security import (verify_password,create_access_token,verify_access_token)
from config import settings
from datetime import timedelta

router = APIRouter()


@router.post("/login",status_code=status.HTTP_200_OK)

def login_user(result: LoginRequest,response: Response,db: Session = Depends(get_db)):

    existing_user = db.query(User).filter( User.email == result.email).first()

    if not existing_user:

        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )

    if not verify_password(
        result.password,
        existing_user.password_hash
    ):

        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )
    payload = {
    "user_id": existing_user.user_id
    }

    access_token = create_access_token(
        payload,
        timedelta(
            minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
        )
    )   

    refresh_token = create_access_token(
        payload,
        timedelta(days=7)
    )

    response.set_cookie(
        key="access_token",
        value=access_token,
        httponly=True
    )

    print("Setting cookies...")

    response.set_cookie(
    key="refresh_token",
    value=refresh_token,
    httponly=True
)

    return {
        "message": "Login successful"
    }

@router.post("/refresh")
def refresh_access_token(
    response: Response,
    refresh_token: str = Cookie(...)
):

    payload = verify_access_token(refresh_token)

    new_access_token = create_access_token(
        {
            "user_id": payload["user_id"]
        },
        timedelta(
            minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
        )
    )

    response.set_cookie(
        key="access_token",
        value=new_access_token,
        httponly=True
    )

    return {
        "message": "Access token refreshed"
    }

@router.post("/logout")
def logout(response: Response):

    response.delete_cookie("access_token")
    response.delete_cookie("refresh_token")
    return {
        "message": "Logged out successfully"
    }