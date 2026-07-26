from fastapi import FastAPI

from app.database import Base, engine
from app.api.employee import router as employee_router
from app.api.department import router as department_router
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.exceptions import (
    http_exception_handler,
    validation_exception_handler
)

# Create database tables
Base.metadata.create_all(bind=engine)

# Create FastAPI app
app = FastAPI()

app.add_exception_handler(
    StarletteHTTPException,
    http_exception_handler
)

app.add_exception_handler(
    RequestValidationError,
    validation_exception_handler
)
# Register routers
app.include_router(employee_router)
app.include_router(department_router)


@app.get("/")
def home():
    return {"message": "Welcome to Employee Management API"}