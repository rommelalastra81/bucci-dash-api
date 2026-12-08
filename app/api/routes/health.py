from fastapi import APIRouter


router = APIRouter()


@router.get("/", tags=["health"])
async def root() -> dict[str, str]:
    return {"message": "Hello World"}
