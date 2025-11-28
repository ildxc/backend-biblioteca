from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime
from models import UserRole


# Auth Schemas
class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    email: Optional[str] = None


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserRegister(BaseModel):
    email: EmailStr
    password: str
    full_name: str
    role: Optional[UserRole] = UserRole.CLIENT


# User Schemas
class UserBase(BaseModel):
    email: EmailStr
    full_name: str
    role: UserRole
    is_active: bool


class UserCreate(UserBase):
    password: str


class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    full_name: Optional[str] = None
    role: Optional[UserRole] = None
    is_active: Optional[bool] = None


class UserResponse(UserBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


# Book Schemas
class BookBase(BaseModel):
    title: str
    author: str
    isbn: str
    category: Optional[str] = None


class BookCreate(BookBase):
    pass


class BookUpdate(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None
    isbn: Optional[str] = None
    category: Optional[str] = None
    status: Optional[str] = None


class BookResponse(BookBase):
    id: int
    status: str
    created_at: datetime

    class Config:
        from_attributes = True


# Loan Schemas
class LoanBase(BaseModel):
    book_id: int
    due_date: datetime


class LoanCreate(LoanBase):
    user_id: Optional[int] = None


class LoanUpdate(BaseModel):
    return_date: Optional[datetime] = None
    status: Optional[str] = None


class LoanResponse(LoanBase):
    id: int
    user_id: int
    loan_date: datetime
    return_date: Optional[datetime]
    status: str
    created_at: datetime
    book: BookResponse
    user: UserResponse

    class Config:
        from_attributes = True
