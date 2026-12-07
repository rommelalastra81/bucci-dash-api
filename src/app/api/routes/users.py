from fastapi import APIRouter

from src.app.controllers.user_controller import get_user

router = APIRouter()


@router.get("/{user_id}")
async def read_user(user_id: int) -> dict[str, int] | set[str]:
    return get_user(user_id)
