from fastapi import APIRouter, HTTPException
from sqlalchemy.exc import SQLAlchemyError

from app.core.config import get_settings
from app.db.session import check_database

router = APIRouter(tags=["health"])


@router.get("/health", summary="API and database health check")
def health_check() -> dict[str, str]:
    settings = get_settings()
    try:
        check_database()
    except SQLAlchemyError:
        raise HTTPException(
            status_code=503,
            detail={
                "status": "degraded",
                "app": settings.app_name,
                "environment": settings.environment,
                "database": "unavailable",
            },
        ) from None

    return {
        "status": "ok",
        "app": settings.app_name,
        "environment": settings.environment,
        "database": "ok",
    }
