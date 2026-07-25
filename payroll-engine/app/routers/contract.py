from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.contract import Contract
from app.schemas.contract import ContractCreate

router = APIRouter(
    prefix="/contracts",
    tags=["Contracts"]
)


@router.post("/")
def create_contract(contract: ContractCreate, db: Session = Depends(get_db)):
    new_contract = Contract(
        employee_id=contract.employee_id,
        contract_type=contract.contract_type,
        joining_date=contract.joining_date,
        basic_salary=contract.basic_salary,
        tax_percentage=contract.tax_percentage
    )

    db.add(new_contract)
    db.commit()
    db.refresh(new_contract)

    return {
        "message": "Contract created successfully",
        "contract": new_contract
    }


@router.get("/")
def get_contracts(db: Session = Depends(get_db)):
    return db.query(Contract).all()