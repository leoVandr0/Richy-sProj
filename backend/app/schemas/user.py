from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class UserBase(BaseModel):
    """Base user schema"""
    username: str
    email: Optional[EmailStr] = None
    is_active: bool = True
    is_superuser: bool = False

class UserCreate(UserBase):
    """Schema for creating a new user"""
    password: str = Field(..., min_length=8, max_length=100)

class UserUpdate(UserBase):
    """Schema for updating an existing user"""
    password: Optional[str] = Field(None, min_length=8, max_length=100)
    email: Optional[EmailStr] = None

class UserInDBBase(UserBase):
    """Base schema for user stored in DB"""
    id: Optional[int] = None

    class Config:
        orm_mode = True

# Additional schemas that can be used in responses
class User(UserInDBBase):
    """User schema for API responses"""
    pass

class UserInDB(UserInDBBase):
    """User schema for internal use (includes hashed password)"""
    hashed_password: str
