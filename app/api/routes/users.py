from fastapi import APIRouter

router = APIRouter()


@router.get("/{user_id}")
async def read_user(user_id: int) -> dict[str, int] | set[str]:
    if user_id == 1:
        return {"rommel"}
    return {"user_id": user_id}
