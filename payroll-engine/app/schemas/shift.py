from pydantic import BaseModel
from datetime import time


class ShiftCreate(BaseModel):
    employee_id: int
    shift_start: time
    shift_end: time


class ShiftResponse(ShiftCreate):
    id: int

    class Config:
        from_attributes = True