from pydantic import BaseModel, EmailStr


class UserCreate (BaseModel):
    email: EmailStr
    password: str
    nickname: str


class UserRead (BaseModel):
    id: int
    email: EmailStr
    nickname: str

    class Config:
        from_attributes = True

