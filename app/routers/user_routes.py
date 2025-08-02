from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from app.schemas import UserRegister, UserLogin, TokenResponse
from app.crud import register_user, check_user
from app.auth import create_token
from app.database import get_db

router = APIRouter()

@router.post("/signup")
def signup(payload: UserRegister, db: Session = Depends(get_db)):
    existing = register_user(db, payload.username, payload.password, payload.role)
    return {"message": "User created", "user": existing.username}

@router.post("/login", response_model=TokenResponse)
def login(payload: UserLogin, db: Session = Depends(get_db)):
    user = check_user(db, payload.username, payload.password)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_token({"sub": user.username, "role": user.role})
    return {"access_token": token}
