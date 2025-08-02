from jose import jwt, JWTError
from datetime import datetime, timedelta
from passlib.context import CryptContext
import os

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")
TOKEN_EXPIRE_MIN = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES"))

pwd_ctx = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_pwd(pwd: str) -> str:
    return pwd_ctx.hash(pwd)

def verify_pwd(plain_pwd: str, hashed_pwd: str) -> bool:
    return pwd_ctx.verify(plain_pwd, hashed_pwd)

def create_token(data: dict) -> str:
    data = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=TOKEN_EXPIRE_MIN)
    data.update({"exp": expire})
    return jwt.encode(data, SECRET_KEY, algorithm=ALGORITHM)

def decode_token(token: str):
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except JWTError:
        return None
