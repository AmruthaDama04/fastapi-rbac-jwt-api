# FastAPI JWT RBAC API

A simple API using FastAPI with JWT Authentication and Role-Based Access Control.

## Features
- User registration & login
- JWT authentication
- Admin/User roles
- CRUD for projects (admin only)
- PostgreSQL with SQLModel

## Setup

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
