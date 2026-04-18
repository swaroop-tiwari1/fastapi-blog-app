from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.models.user import User
from app.schemas.user import UserCreate, UserLogin
from app.utils.hashing import hash_password, verify_password
from app.utils.token import create_token

router = APIRouter(prefix="/users")

@router.post("/register")
def register(request: UserCreate, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == request.email).first()
    if user:
        raise HTTPException(status_code=400, detail="User exists")

    new_user = User(
        email=request.email,
        password=hash_password(request.password)
    )

    db.add(new_user)
    db.commit()

    return {"message": "Registered"}

@router.post("/login")
def login(request: UserLogin, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == request.email).first()

    if not user or not verify_password(request.password, user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_token({"sub": user.email})

    return {"access_token": token}

from app.core.security import get_current_user

@router.get("/me")
def get_current_user_data(current_user: dict = Depends(get_current_user)):
    return {
        "message": "Current user fetched successfully",
        "user": current_user
    }