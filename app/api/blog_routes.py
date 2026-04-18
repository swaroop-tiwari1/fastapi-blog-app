from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.models.blog import Blog
from app.schemas.blog import BlogCreate
from app.utils.oauth2 import get_current_user

router = APIRouter(prefix="/blogs")

@router.post("/")
def create_blog(request: BlogCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    blog = Blog(title=request.title, content=request.content, author_id=user.id)
    db.add(blog)
    db.commit()
    return {"message": "Blog created"}

@router.get("/")
def get_all(db: Session = Depends(get_db)):
    return db.query(Blog).all()