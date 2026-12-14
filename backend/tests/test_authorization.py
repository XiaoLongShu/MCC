from types import SimpleNamespace
from uuid import uuid4

from app.core.authorization import has_permission, has_scope
from app.core.permissions import Permission, ScopeType


def make_assignment(role, scope_type="global", scope_id=None):
    return SimpleNamespace(
        role=role,
        scope_type=scope_type,
        scope_id=scope_id,
    )


def test_global_scope_matches_all_resources():
    assignment = make_assignment("viewer")

    assert has_scope(
        assignment,
        ScopeType.SERVER,
        uuid4(),
    )


def test_server_scope_matches_same_server():
    server_id = uuid4()
    assignment = make_assignment(
        "operator",
        "server",
        server_id,
    )

    assert has_scope(
        assignment,
        ScopeType.SERVER,
        server_id,
    )


def test_server_scope_rejects_other_server():
    assignment = make_assignment(
        "operator",
        "server",
        uuid4(),
    )

    assert not has_scope(
        assignment,
        ScopeType.SERVER,
        uuid4(),
    )


def test_operator_can_execute_server_commands():
    server_id = uuid4()
    assignments = [
        make_assignment("operator", "server", server_id)
    ]

    assert has_permission(
        assignments,
        Permission.COMMANDS_EXECUTE,
        ScopeType.SERVER,
        server_id,
    )


def test_admin_cannot_execute_server_commands():
    assignments = [
        make_assignment("admin")
    ]

    assert not has_permission(
        assignments,
        Permission.COMMANDS_EXECUTE,
        ScopeType.SERVER,
        uuid4(),
    )


def test_viewer_cannot_assign_roles():
    assignments = [
        make_assignment("viewer")
    ]

    assert not has_permission(
        assignments,
        Permission.ROLES_ASSIGN,
        ScopeType.GLOBAL,
        None,
    )


def test_invalid_role_is_rejected():
    assignments = [
        make_assignment("unknown_role")
    ]

    assert not has_permission(
        assignments,
        Permission.IDENTITY_READ,
        ScopeType.GLOBAL,
        None,
    )
