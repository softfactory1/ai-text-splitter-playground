from fastapi import APIRouter


router = APIRouter(prefix="", tags=["common"])


@router.get("/health")
async def health():
    return {"status": "ok"}
