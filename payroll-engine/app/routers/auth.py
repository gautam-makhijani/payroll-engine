from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

class LoginRequest(BaseModel):
    email: str
    password: str


@router.post("/login")
def login(data: LoginRequest):
    # Demo login
    if data.email == "admin@company.com" and data.password == "admin123":
        return {
            "message": "Login successful",
            "user": "Admin"
        }

    raise HTTPException(status_code=401, detail="Invalid email or password")