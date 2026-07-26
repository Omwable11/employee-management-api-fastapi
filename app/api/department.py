from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.department import DepartmentWithEmployees
from app.database import SessionLocal
from app.schemas.department import DepartmentCreate, DepartmentResponse
from app.crud.department import (
    create_department,
    get_departments,
    get_department,
    update_department,
    delete_department,
)

router = APIRouter(prefix="/departments", tags=["Departments"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=DepartmentResponse)
def create(department: DepartmentCreate, db: Session = Depends(get_db)):
    return create_department(db, department)


@router.get("/", response_model=list[DepartmentResponse])
def read_all(db: Session = Depends(get_db)):
    return get_departments(db)


@router.get("/{department_id}", response_model=DepartmentWithEmployees)
def read_one(department_id: int, db: Session = Depends(get_db)):
    department = get_department(db, department_id)

    if not department:
        raise HTTPException(status_code=404, detail="Department not found")

    return department


@router.put("/{department_id}", response_model=DepartmentResponse)
def update(
    department_id: int,
    department: DepartmentCreate,
    db: Session = Depends(get_db),
):
    updated = update_department(db, department_id, department)

    if not updated:
        raise HTTPException(status_code=404, detail="Department not found")

    return updated


@router.delete("/{department_id}")
def delete(department_id: int, db: Session = Depends(get_db)):
    deleted = delete_department(db, department_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Department not found")

    return {"message": "Department deleted successfully"}