from sqlmodel import SQLModel, create_engine, Session
from dotenv import load_dotenv
import os

load_dotenv()

DB_URL = os.getenv("DATABASE_URL")
engine = create_engine(DB_URL, echo=True)

def get_db():
    with Session(engine) as session:
        yield session

def setup_db():
    from app.models import User, Project
    SQLModel.metadata.create_all(engine)
