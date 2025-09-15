from fastapi import APIRouter

router = APIRouter(prefix="/freelancer", tags=["freelancer"])


@router.get("/projects")
async def projects():
    return {"projects": []}


