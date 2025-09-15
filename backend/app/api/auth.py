from fastapi import APIRouter
from pydantic import BaseModel, EmailStr

router = APIRouter(prefix="/auth", tags=["auth"])


class RegisterVendorRequest(BaseModel):
    email: EmailStr
    password: str
    legal_name: str


@router.post("/register-vendor")
async def register_vendor(payload: RegisterVendorRequest):
    return {"message": "vendor registered (stub)", "email": payload.email}


