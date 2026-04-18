from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db

from app.core.security import get_current_user

from sqlalchemy import Column, Integer, String, ForeignKey
from app.database.session import Base
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.blog import BlogCreate
from app.core.security import get_current_user

class Blog(Base):
    __tablename__ = "blogs"

    id = Column(Integer, primary_key=True)
    title = Column(String)
    content = Column(String)

    author_id = Column(Integer, ForeignKey("users.id"))
    
from pydantic import BaseModel

class BlogCreate(BaseModel):
    title: str
    content: str   
    
from sqlalchemy import Column, Integer, String, ForeignKey
from app.database.base import Base

class Blog(Base):
    __tablename__ = "blogs"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    content = Column(String)

    author_id = Column(Integer, ForeignKey("users.id"))     