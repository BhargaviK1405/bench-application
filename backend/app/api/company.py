from fastapi import APIRouter

router = APIRouter(prefix="/company", tags=["company"])


@router.get("/search")
async def search():
    return {"results": [], "total": 0}


