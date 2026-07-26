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

class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str

class EmployeeSimple(BaseModel):
    id: int
    name: str
    email: str
    role: str

    class Config:
        from_attributes = True