from datetime import datetime

from pydantic import EmailStr
from sqlmodel import SQLModel


class UserCreate(SQLModel):
    email: EmailStr
    username: str
    password: str


class UserRead(SQLModel):
    id: int
    email: EmailStr
    username: str
    created_at: datetime


class LoginRequest(SQLModel):
    email: EmailStr
    password: str


class Token(SQLModel):
    access_token: str
    token_type: str = "bearer"
