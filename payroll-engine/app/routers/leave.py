from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.leave import Leave
from app.schemas.leave import LeaveCreate

router = APIRouter(
    prefix="/leaves",
    tags=["Leaves"]
)


@router.post("/")
def apply_leave(leave: LeaveCreate, db: Session = Depends(get_db)):
    new_leave = Leave(
        employee_id=leave.employee_id,
        leave_type=leave.leave_type,
        start_date=leave.start_date,
        end_date=leave.end_date,
        status=leave.status
    )

    db.add(new_leave)
    db.commit()
    db.refresh(new_leave)

    return {
        "message": "Leave applied successfully",
        "leave": new_leave
    }


@router.get("/")
def get_leaves(db: Session = Depends(get_db)):
    return db.query(Leave).all()