from pydantic import BaseModel


class EmployeeCreate(BaseModel):
    employee_code: str
    name: str
    email: str
    phone: str
    department: str
    designation: str
    salary: int


class EmployeeResponse(EmployeeCreate):
    id: int

    class Config:
        from_attributes = True