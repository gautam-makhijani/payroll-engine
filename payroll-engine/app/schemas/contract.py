from pydantic import BaseModel
from datetime import date


class ContractCreate(BaseModel):
    employee_id: int
    contract_type: str
    joining_date: date
    basic_salary: int
    tax_percentage: int


class ContractResponse(ContractCreate):
    id: int

    class Config:
        from_attributes = True