from sqlalchemy import Column, Integer, Date, DateTime, ForeignKey
from app.database import Base


class Attendance(Base):
    __tablename__ = "attendance"

    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, ForeignKey("employees.id"))
    date = Column(Date)
    punch_in = Column(DateTime)
    punch_out = Column(DateTime)