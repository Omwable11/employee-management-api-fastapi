from pydantic import BaseModel, EmailStr


class EmployeeCreate(BaseModel):
    full_name: str
    email: EmailStr
    password: str
    role: str

class EmployeeResponse(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    role: str
    is_active: bool

    class Config:
        from_attributes = True

class EmployeeUpdate(BaseModel):
    full_name: str
    email: EmailStr
    role: str
    is_active: bool