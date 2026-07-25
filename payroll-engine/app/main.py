from fastapi import FastAPI

from app.database import Base, engine

# Models
from app.models.employee import Employee
from app.models.attendance import Attendance
from app.models.leave import Leave
from app.models.payroll import Payroll
from app.models.contract import Contract
from app.models.shift import Shift

# Routers
from app.routers import (
    employee,
    attendance,
    leave,
    payroll,
    contract,
    shift,
    auth
)

app = FastAPI(title="HR & Payroll Management System")

# Create all database tables
Base.metadata.create_all(bind=engine)

# Register all routers
app.include_router(employee.router)
app.include_router(attendance.router)
app.include_router(leave.router)
app.include_router(payroll.router)
app.include_router(contract.router)
app.include_router(shift.router)
app.include_router(auth.router)


@app.get("/")
def root():
    return {
        "message": "HR & Payroll Management System API is running successfully!"
    }