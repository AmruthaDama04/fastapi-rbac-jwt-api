from fastapi import FastAPI
from app.database import setup_db
from app.routers import user_routes, project_routes  # <- This must exist

app = FastAPI()

@app.on_event("startup")
def startup():
    setup_db()

app.include_router(user_routes)  # <- This is required
app.include_router(project_routes)
