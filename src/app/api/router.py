from fastapi import APIRouter

from src.app.api.routes import health, items, users


api_router = APIRouter()
api_router.include_router(health.router)
api_router.include_router(items.router, prefix="/items", tags=["items"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
