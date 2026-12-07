from fastapi import FastAPI

from src.app.api.router import api_router
from src.app.core.config import get_settings


settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    debug=settings.debug,
)

app.include_router(api_router)