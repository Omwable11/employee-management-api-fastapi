from pydantic import BaseModel
from app.schemas.employee import EmployeeSimple


class DepartmentCreate(BaseModel):
    name: str


class DepartmentResponse(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True


class DepartmentWithEmployees(BaseModel):
    id: int
    name: str
    employees: list[EmployeeSimple] = []

    class Config:
        from_attributes = True