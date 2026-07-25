from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.employee import Employee
from app.schemas.employee import EmployeeCreate, EmployeeUpdate
from app.core.security import hash_password

from app.core.security import verify_password
from app.core.auth import create_access_token


def create_employee(db: Session, employee: EmployeeCreate):

    existing_employee = (
        db.query(Employee)
        .filter(Employee.email == employee.email)
        .first()
    )

    if existing_employee:
        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )

    db_employee = Employee(
        full_name=employee.full_name,
        email=employee.email,
        password=hash_password(employee.password),
        role=employee.role
    )

    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)

    return db_employee


def get_all_employees(db: Session):
    return db.query(Employee).all()


def get_employee(db: Session, employee_id: int):

    employee = (
        db.query(Employee)
        .filter(Employee.id == employee_id)
        .first()
    )

    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return employee


def update_employee(
    db: Session,
    employee_id: int,
    employee: EmployeeUpdate
):

    db_employee = get_employee(db, employee_id)

    existing_email = (
        db.query(Employee)
        .filter(
            Employee.email == employee.email,
            Employee.id != employee_id
        )
        .first()
    )

    if existing_email:
        raise HTTPException(
            status_code=409,
            detail="Email already exists"
        )

    db_employee.full_name = employee.full_name
    db_employee.email = employee.email
    db_employee.role = employee.role
    db_employee.is_active = employee.is_active

    db.commit()
    db.refresh(db_employee)

    return db_employee


def delete_employee(db: Session, employee_id: int):

    employee = get_employee(db, employee_id)

    db.delete(employee)
    db.commit()

    return {
        "message": "Employee deleted successfully"
    }

def login_employee(
    db: Session,
    login_data
):
    employee = (
        db.query(Employee)
        .filter(Employee.email == login_data.username)
        .first()
    )

    if employee is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    if not verify_password(
        login_data.password,
        employee.password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    token = create_access_token(
        {"sub": employee.email}
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }