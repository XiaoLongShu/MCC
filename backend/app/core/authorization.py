from uuid import UUID

from fastapi import Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.auth import get_current_user
from app.core.permissions import (
    Permission,
    Role,
    ScopeType,
    get_role_permissions,
)
from app.db.database import get_db
from app.models.role_assignment import UserRoleAssignment
from app.models.user import User


def has_scope(
    assignment: UserRoleAssignment,
    scope_type: ScopeType,
    scope_id: UUID | None,
) -> bool:
    # Global assignments apply to every scope.
    if assignment.scope_type == ScopeType.GLOBAL.value:
        return assignment.scope_id is None

    # Non-global scopes require an exact resource match.
    return (
        assignment.scope_type == scope_type.value
        and assignment.scope_id is not None
        and assignment.scope_id == scope_id
    )


def has_permission(
    assignments: list[UserRoleAssignment],
    permission: Permission,
    scope_type: ScopeType,
    scope_id: UUID | None,
) -> bool:
    for assignment in assignments:
        try:
            role = Role(assignment.role)
        except ValueError:
            continue

        if permission not in get_role_permissions(role):
            continue

        if has_scope(assignment, scope_type, scope_id):
            return True

    return False


def require_permission(
    permission: Permission,
    scope_type: ScopeType = ScopeType.GLOBAL,
    scope_id: UUID | None = None,
):
    def dependency(
        current_user: User = Depends(get_current_user),
        db: Session = Depends(get_db),
    ) -> User:
        assignments = db.scalars(
            select(UserRoleAssignment).where(
                UserRoleAssignment.user_id == current_user.id,
                UserRoleAssignment.revoked_at.is_(None),
            )
        ).all()

        if not has_permission(
            assignments,
            permission,
            scope_type,
            scope_id,
        ):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Insufficient permissions",
            )

        return current_user

    return dependency
