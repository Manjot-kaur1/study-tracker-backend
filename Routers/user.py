from fastapi import APIRouter,Depends,HTTPException,status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from models import User
from Schemas.user import (UserResponse,UserCreate,UserUpdate,PasswordUpdate)
from database import get_db
from security import ( hash_password,verify_password,get_current_user)

router = APIRouter()


@router.get("/users",response_model=list[UserResponse])
def get_all(db:Session=Depends(get_db)):
    data = ( db.query(User).all())
    return data

@router.get("/users/{user_id}",response_model=UserResponse)
def get_specific(user_id:int,db:Session=Depends(get_db)):
    data=(
        db.query(User)
        .filter(User.user_id==user_id)
        .first()
    )
    if not data:
        raise HTTPException(
            status_code=404,
            detail="No Data Found"
        )
    return data

@router.post("/users",
response_model=UserResponse,
status_code=status.HTTP_201_CREATED)
def addData(user: UserCreate,db:Session=Depends(get_db)):
    new_user = User(
        username=user.username,
        email=user.email,
        password_hash=hash_password(user.password)
    )

    try:
        db.add(new_user)
        db.commit()
        db.refresh(new_user)

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )
    return new_user

@router.put(
    "/users/me",
    response_model=UserResponse,
    status_code=status.HTTP_200_OK
)
def update_user(
    user: UserUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    current_user.username = user.username

    if user.email:
        current_user.email = user.email

    try:
        db.commit()
        db.refresh(current_user)

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="Email already exists"
        )

    return current_user

@router.put("/users/password",status_code=status.HTTP_200_OK)
def change_password(
    user: PasswordUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # 1. verify current password
    if not verify_password(
        user.current_password,
        current_user.password_hash
    ):
        raise HTTPException(
            status_code=401,
            detail="Incorrect password"
        )

    # 2. update password
    current_user.password_hash = hash_password(
        user.new_password
    )

    try:
        db.commit()
        db.refresh(current_user)

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Password update failed"
        )

    return {
        "message": "password updated successfully"
    }

@router.delete(
    "/user/me",
    status_code=status.HTTP_200_OK
)

def delete_user(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    try:

        db.delete(
            current_user
        )

        db.commit()

    except Exception:

        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="Delete failed"
        )

    return {
        "message":
        "User and related notes deleted"
    }