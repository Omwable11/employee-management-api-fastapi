from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.dependencies import get_db, get_current_user, require_role
from app.models.employee import Employee
from app.schemas.employee import (
    EmployeeCreate,
    EmployeeResponse,
    EmployeeUpdate,
    Token,
)
from app.crud import employee as employee_crud
from app.logger import logger


router = APIRouter(
    prefix="/employees",
    tags=["Employees"]
)


@router.post("/", response_model=EmployeeResponse)
def create_employee(
    employee: EmployeeCreate,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(require_role(["Admin"]))
):
    logger.info(f"Creating employee: {employee.email}")

    result = employee_crud.create_employee(db, employee)

    logger.info(f"Employee created successfully: {result.email}")

    return result

@router.get("/", response_model=list[EmployeeResponse])
def get_all_employees(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(require_role(["Admin", "HR"]))
):
    return employee_crud.get_all_employees(db, skip, limit)

@router.get("/search", response_model=list[EmployeeResponse])
def search_employee(
    name: str = None,
    email: str = None,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(require_role(["Admin", "HR"]))
):
    return employee_crud.search_employees(db, name, email)

@router.get("/filter", response_model=list[EmployeeResponse])
def filter_employee(
    department_id: int = None,
    role: str = None,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(require_role(["Admin", "HR"]))
):
    return employee_crud.filter_employees(
        db,
        department_id,
        role
    )

@router.get("/sort", response_model=list[EmployeeResponse])
def sort_employee(
    sort_by: str = "id",
    order: str = "asc",
    db: Session = Depends(get_db),
    current_user: Employee = Depends(require_role(["Admin", "HR"]))
):
    return employee_crud.sort_employees(
        db,
        sort_by,
        order
    )

@router.get("/{employee_id}", response_model=EmployeeResponse)
def get_employee(
    employee_id: int,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_user)
):
    return employee_crud.get_employee(db, employee_id)


@router.put("/{employee_id}", response_model=EmployeeResponse)
def update_employee(
    employee_id: int,
    employee: EmployeeUpdate,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(require_role(["Admin", "HR"]))
):
    return employee_crud.update_employee(
        db,
        employee_id,
        employee
    )


@router.delete("/{employee_id}")
def delete_employee(
    employee_id: int,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(require_role(["Admin"]))
):
    logger.info(f"Deleting employee ID: {employee_id}")

    result = employee_crud.delete_employee(db, employee_id)

    logger.info(f"Employee deleted successfully: {employee_id}")

    return result


from app.logger import logger

@router.post("/login", response_model=Token)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    logger.info(f"Login attempt: {form_data.username}")

    try:
        result = employee_crud.login_employee(
            db,
            form_data
        )

        logger.info(f"Login successful: {form_data.username}")

        return result

    except Exception as e:
        logger.warning(f"Login failed: {form_data.username}")
        raise e