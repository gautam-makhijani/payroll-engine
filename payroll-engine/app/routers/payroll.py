from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.payroll import Payroll
from app.models.employee import Employee
from app.schemas.payroll import PayrollCreate

router = APIRouter(
    prefix="/payroll",
    tags=["Payroll"]
)


@router.post("/")
def create_payroll(payroll: PayrollCreate, db: Session = Depends(get_db)):
    net_salary = payroll.basic_salary + payroll.bonus - payroll.deduction

    new_payroll = Payroll(
        employee_id=payroll.employee_id,
        basic_salary=payroll.basic_salary,
        bonus=payroll.bonus,
        deduction=payroll.deduction,
        net_salary=net_salary
    )

    db.add(new_payroll)
    db.commit()
    db.refresh(new_payroll)

    return {
        "message": "Payroll generated successfully",
        "payroll": new_payroll
    }


@router.get("/")
def get_payroll(db: Session = Depends(get_db)):
    return db.query(Payroll).all()


@router.get("/payslip/{employee_id}")
def generate_payslip(employee_id: int, db: Session = Depends(get_db)):
    employee = db.query(Employee).filter(Employee.id == employee_id).first()

    if employee is None:
        raise HTTPException(status_code=404, detail="Employee not found")

    payroll = db.query(Payroll).filter(Payroll.employee_id == employee_id).first()

    if payroll is None:
        raise HTTPException(status_code=404, detail="Payroll not found")

    return {
        "Employee Code": employee.employee_code,
        "Employee Name": employee.name,
        "Department": employee.department,
        "Designation": employee.designation,
        "Basic Salary": payroll.basic_salary,
        "Bonus": payroll.bonus,
        "Deduction": payroll.deduction,
        "Net Salary": payroll.net_salary
    }