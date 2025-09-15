from fastapi import APIRouter

router = APIRouter(prefix="/subscriptions", tags=["subscriptions"])


@router.get("/plans")
async def list_plans():
    return {"plans": [
        {"name": "Basic", "seats": 5},
        {"name": "Professional", "seats": 25},
        {"name": "Enterprise", "seats": 100},
    ]}


