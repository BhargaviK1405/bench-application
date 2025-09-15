from fastapi import APIRouter

router = APIRouter(prefix="/vendor", tags=["vendor"])


@router.get("/me")
async def me():
    return {"status": "ok", "vendor": {"name": "Demo Vendor"}}


