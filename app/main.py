from fastapi import FastAPI
from fastapi import Depends
from sqlalchemy.orm import Session

from database import engine, Base
from database import SessionLocal
import models
from pydantic import BaseModel

app = FastAPI(
    title="Docker User Management System",
    description="A User Management API built with FastAPI and Docker",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)

class UserCreate(BaseModel):
    name: str
    email: str

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Temporary user storage
users = []

class UserCreate(BaseModel):
    name: str
    email: str

@app.get("/")
def home():
    return {
        "message": "Welcome to Docker User Management System",
        "status": "Running Successfully"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "User Management System"
    }

@app.post("/users")
def create_user(user: UserCreate, db: Session = Depends(get_db)):

    new_user = models.User(
        name=user.name,
        email=user.email
 .delete("/users/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):

    existing_user = db.query(models.User).filter(
        models.User.id == user_id
    ).first()

    if existing_user is None:
        return {"message": "User not found"}

    db.delete(existing_user)
    db.commit()

    return {
        "message": "User deleted successfully"
    }   )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "message": "User created successfully",
        "user": {
            "id": new_user.id,
            "name": new_user.name,
            "email": new_user.email
        }
    }

@app.get("/users")
def get_users(db: Session = Depends(get_db)):

    all_users = db.query(models.User).all()

    return {
        "users": all_users
    }

@app.get("/users/{user_id}")
def get_user(user_id: int, db: Session = Depends(get_db)):

    user = db.query(models.User).filter(
        models.User.id == user_id
    ).first()

    if user is None:
        return {"message": "User not found"}

    return {
        "id": user.id,
        "name": user.name,
        "email": user.email
    }

@app.put("/users/{user_id}")
def update_user(
    user_id: int,
    user: UserCreate,
    db: Session = Depends(get_db)
):
    existing_user = db.query(models.User).filter(
        models.User.id == user_id
    ).first()

    if existing_user is None:
        return {"message": "User not found"}

    existing_user.name = user.name
    existing_user.email = user.email

    db.commit()
    db.refresh(existing_user)

    return {
        "message": "User updated successfully",
        "user": {
            "id": existing_user.id,
            "name": existing_user.name,
            "email": existing_user.email
        }
    }

@app
