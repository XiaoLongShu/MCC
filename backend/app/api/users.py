from fastapi import APIRouter, Depends, Query
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.core.authorization import require_permission
from app.core.permissions import Permission, ScopeType
from app.db.database import get_db
from app.models.user import User
from app.schemas.auth import UserListResponse

router = APIRouter(prefix="/users", tags=["users"])


@router.get(
    "",
    response_model=UserListResponse,
    summary="List users",
)
def list_users(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=100),
    current_user: User = Depends(
        require_permission(
            Permission.IDENTITY_READ,
            ScopeType.GLOBAL,
        )
    ),
    db: Session = Depends(get_db),
) -> UserListResponse:
    total = db.scalar(
        select(func.count()).select_from(User)
    ) or 0

    users = db.scalars(
        select(User)
        .order_by(User.created_at.desc())
        .offset(skip)
        .limit(limit)
    ).all()

    return UserListResponse(
        items=users,
        total=total,
        skip=skip,
        limit=limit,
    )
