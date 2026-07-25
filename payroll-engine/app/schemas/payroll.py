from pydantic import BaseModel


class PayrollCreate(BaseModel):
    employee_id: int
    basic_salary: int
    bonus: int
    deduction: int


class PayrollResponse(PayrollCreate):
    id: int
    net_salary: int

    class Config:
        from_attributes = True