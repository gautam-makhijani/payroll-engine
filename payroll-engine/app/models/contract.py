from sqlalchemy import Column, Integer, String, Date, ForeignKey

from app.database import Base


class Contract(Base):
    __tablename__ = "contracts"

    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, ForeignKey("employees.id"))
    contract_type = Column(String)
    joining_date = Column(Date)
    basic_salary = Column(Integer)
    tax_percentage = Column(Integer)