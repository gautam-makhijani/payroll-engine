from pydantic import BaseModel
from datetime import date


class LeaveCreate(BaseModel):
    employee_id: int
    leave_type: str
    start_date: date
    end_date: date
    status: str = "Pending"


class LeaveResponse(LeaveCreate):
    id: int

    class Config:
        from_attributes = True