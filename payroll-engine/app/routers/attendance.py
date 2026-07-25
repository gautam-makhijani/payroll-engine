from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.attendance import Attendance
from app.schemas.attendance import AttendanceCreate

router = APIRouter(
    prefix="/attendance",
    tags=["Attendance"]
)


@router.post("/")
def create_attendance(attendance: AttendanceCreate, db: Session = Depends(get_db)):
    new_attendance = Attendance(
        employee_id=attendance.employee_id,
        date=attendance.date,
        punch_in=attendance.punch_in,
        punch_out=attendance.punch_out
    )

    db.add(new_attendance)
    db.commit()
    db.refresh(new_attendance)

    return {
        "message": "Attendance recorded successfully",
        "attendance": new_attendance
    }


@router.get("/")
def get_attendance(db: Session = Depends(get_db)):
    return db.query(Attendance).all()