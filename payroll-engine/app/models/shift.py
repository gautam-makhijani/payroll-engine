from sqlalchemy import Column, Integer, Time, ForeignKey

from app.database import Base


class Shift(Base):
    __tablename__ = "shifts"

    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, ForeignKey("employees.id"))
    shift_start = Column(Time)
    shift_end = Column(Time)