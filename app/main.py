from fastapi import FastAPI

from app.database import Base, engine

# Import all models here
from app.models.employee import Employee

app = FastAPI()


# Create database tables
Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {
        "message": "Welcome to Employee Management API"
    }