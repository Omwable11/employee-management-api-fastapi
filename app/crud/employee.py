from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.employee import Employee
from app.schemas.employee import EmployeeCreate, EmployeeUpdate
from app.core.security import hash_password

from app.core.security import verify_password
from app.core.auth import create_access_token
from sqlalchemy import asc, desc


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


def get_all_employees(
    db: Session,
    skip: int = 0,
    limit: int = 10
):
    return (
        db.query(Employee)
        .offset(skip)
        .limit(limit)
        .all()
    )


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

def login_employee(db: Session, login_data):

    employees = db.query(Employee).all()

    print("===== Employees in Database =====")
    for e in employees:
        print(e.id, e.email)
    print("=================================")

    employee = (
        db.query(Employee)
        .filter(Employee.email == login_data.username)
        .first()
    )

    print("Username entered:", login_data.username)
    print("Employee found:", employee)

    if employee is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    password_ok = verify_password(
        login_data.password,
        employee.password
    )

    print("Password match:", password_ok)

    if not password_ok:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    access_token = create_access_token(
        {"sub": employee.email}
    )

    print("Token created successfully")

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }
def search_employees(
    db: Session,
    name: str = None,
    email: str = None
):
    query = db.query(Employee)

    if name:
        query = query.filter(Employee.full_name.ilike(f"%{name}%"))

    if email:
        query = query.filter(Employee.email.ilike(f"%{email}%"))

    return query.all()

from sqlalchemy.orm import Session
from app.models.employee import Employee

def filter_employees(
    db: Session,
    department_id: int = None,
    role: str = None
):
    query = db.query(Employee)

    if department_id is not None:
        query = query.filter(Employee.department_id == department_id)

    if role is not None:
        query = query.filter(Employee.role == role)

    return query.all()

from sqlalchemy.orm import Session
from sqlalchemy import asc, desc
from app.models.employee import Employee


def sort_employees(
    db: Session,
    sort_by: str = "id",
    order: str = "asc"
):
    query = db.query(Employee)

    columns = {
        "id": Employee.id,
        "full_name": Employee.full_name,
        "email": Employee.email,
        "role": Employee.role,
    }

    if sort_by not in columns:
        sort_by = "id"

    column = columns[sort_by]

    if order.lower() == "desc":
        query = query.order_by(desc(column))
    else:
        query = query.order_by(asc(column))

    return query.all()