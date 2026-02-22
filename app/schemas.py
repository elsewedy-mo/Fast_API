from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Literal, Optional


class User(BaseModel):
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: int
    email: str
    created_at: datetime

    class Config:
        from_attributes = True

class UserLogin(BaseModel):
    email: EmailStr
    password: str


## From User
class PostBase(BaseModel):
    title: str 
    content: str 
    published: bool = True

class PostCreate(PostBase):
    pass


## To User
class Post(BaseModel):
    id: int
    title: str
    created_at: datetime
    user_id: int
    user: UserOut

    class Config:
        from_attributes = True


class PostOut(BaseModel):
    Post: Post
    votes: int

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str
    class Config:
        from_attributes = True

class TokenData(BaseModel):
    user_id: Optional[int] = None


class Vote(BaseModel):
    post_id: int
    dir: Literal[0, 1]