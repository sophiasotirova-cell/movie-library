from pydantic import BaseModel, Field
from typing import Literal


class UserCreate(BaseModel):
    username: str = Field(min_length=2 , max_length=50)
    password: str = Field(min_length=6, max_length=128)

class UserLogin(BaseModel):
    username: str
    password: str

class UserResponse(BaseModel):
    user_id : int
    username: str
    role: Literal['USER', 'ADMIN'] = 'USER'
    
class UserInDb(BaseModel):
    user_id : int
    username: str
    password_hash: str
    role: Literal['USER', 'ADMIN'] = 'USER'

class MovieBase(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    director: str | None = Field(max_length=255, default= None)
    release_year: int = Field(ge=1888, le=2100)

class MovieCreate(MovieBase):
    pass

class MovieUpdate(BaseModel):
    title: str | None = Field(min_length=1, max_length=255, default= None) 
    director: str | None = Field(max_length=255, default= None)
    release_year: int | None = Field(ge=1888, le=2100, default=None)

class MovieResponse(MovieBase):
    movie_id : int
    rating: float | None = Field(default=None, ge=0, le=10)

class Token(BaseModel):
    access_token : str
    token_type : str = 'bearer'