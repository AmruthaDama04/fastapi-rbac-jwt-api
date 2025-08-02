from sqlmodel import Session, select
from app.models import User, Project
from app.auth import hash_pwd, verify_pwd

def find_user(session: Session, username: str):
    return session.exec(select(User).where(User.username == username)).first()

def register_user(session: Session, username: str, password: str, role: str):
    new_user = User(username=username, password=hash_pwd(password), role=role)
    session.add(new_user)
    session.commit()
    session.refresh(new_user)
    return new_user

def check_user(session: Session, username: str, password: str):
    user = find_user(session, username)
    if user and verify_pwd(password, user.password):
        return user
    return None

def create_project(session: Session, name: str, description: str):
    new_project = Project(name=name, description=description)
    session.add(new_project)
    session.commit()
    session.refresh(new_project)
    return new_project

def fetch_projects(session: Session):
    return session.exec(select(Project)).all()
