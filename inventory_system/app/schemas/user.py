""" USERS SCHEMA"""
from typing import Optional
from pydantic import BaseModel

"""CREATE USER SCHEMA"""
class UserCreate(BaseModel):
    username: str
    password: str
    role: Optional[str] = "user"

"""DELETE USER SCHEMA"""
class UserOut(BaseModel):
    username: str
    role: str

    class Config:
        orm_mode = True
