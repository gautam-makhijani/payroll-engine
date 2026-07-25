from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.shift import Shift
from app.schemas.shift import ShiftCreate

router = APIRouter(
    prefix="/shifts",
    tags=["Shifts"]
)


@router.post("/")
def create_shift(shift: ShiftCreate, db: Session = Depends(get_db)):
    new_shift = Shift(
        employee_id=shift.employee_id,
        shift_start=shift.shift_start,
        shift_end=shift.shift_end
    )

    db.add(new_shift)
    db.commit()
    db.refresh(new_shift)

    return {
        "message": "Shift created successfully",
        "shift": new_shift
    }


@router.get("/")
def get_shifts(db: Session = Depends(get_db)):
    return db.query(Shift).all()