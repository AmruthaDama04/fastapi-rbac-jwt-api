from pydantic import BaseModel
from typing import Optional
from app.models import RoleType

class UserRegister(BaseModel):
    username: str
    password: str
    role: RoleType

class UserLogin(BaseModel):
    username: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

class ProjectCreate(BaseModel):
    name: str
    description: str

class ProjectOut(ProjectCreate):
    id: int
