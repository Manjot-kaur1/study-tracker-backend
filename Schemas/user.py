from pydantic import (BaseModel,EmailStr,Field)

class UserResponse(BaseModel):
    user_id: int
    username: str
    email: EmailStr

    class Config:
        from_attributes = True


class UserCreate(BaseModel):

    username: str = Field(
        min_length=3,
        max_length=20
    )

    email: EmailStr

    password: str = Field(
        min_length=8,
        max_length=128
    )

class UserUpdate(BaseModel):

    username: str = Field(
        min_length=3,
        max_length=20
    )

    email: EmailStr | None = None

    
class PasswordUpdate(BaseModel):

    current_password: str

    new_password: str = Field(
        min_length=8,
        max_length=128
    )
