from pydantic import BaseModel
from datetime import date, datetime


class AttendanceCreate(BaseModel):
    employee_id: int
    date: date
    punch_in: datetime
    punch_out: datetime


class AttendanceResponse(AttendanceCreate):
    id: int

    class Config:
        from_attributes = True