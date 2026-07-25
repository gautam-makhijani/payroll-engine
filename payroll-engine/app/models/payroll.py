from sqlalchemy import Column, Integer, ForeignKey

from app.database import Base


class Payroll(Base):
    __tablename__ = "payroll"

    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, ForeignKey("employees.id"))
    basic_salary = Column(Integer)
    bonus = Column(Integer)
    deduction = Column(Integer)
    net_salary = Column(Integer)