from fastapi import FastAPI

from app.api.v1.router import api_router
from app.core.config import settings


def create_application() -> FastAPI:
    application = FastAPI(
        title=settings.APP_NAME,
        debug=settings.DEBUG,
        version="0.1.0",
        description="Modular healthcare AI backend API",
    )
    application.include_router(api_router, prefix=settings.API_V1_PREFIX)
    return application


app = create_application()
