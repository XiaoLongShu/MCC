
from types import SimpleNamespace

from app.cli import bootstrap
from app.models import UserRoleAssignment


def test_bootstrap_rejected_when_disabled(monkeypatch):
    monkeypatch.setattr(
        bootstrap,
        "get_settings",
        lambda: SimpleNamespace(bootstrap_enabled=False),
    )

    result = bootstrap.bootstrap_superadmin("test@example.com")

    assert result is False


def test_bootstrap_rejected_when_superadmin_exists(
    monkeypatch,
    db_session,
    test_user,
):
    monkeypatch.setattr(
        bootstrap,
        "get_settings",
        lambda: SimpleNamespace(bootstrap_enabled=True),
    )

    monkeypatch.setattr(
        bootstrap,
        "SessionLocal",
        lambda: db_session,
    )

    # Mock the PostgreSQL advisory lock.
    monkeypatch.setattr(
        bootstrap,
        "acquire_bootstrap_lock",
        lambda db: None,
    )

    assignment = UserRoleAssignment(
        user_id=test_user.id,
        role="superadmin",
        scope_type="global",
        scope_id=None,
        granted_by=None,
        grant_source="bootstrap",
    )

    db_session.add(assignment)
    db_session.commit()

    result = bootstrap.bootstrap_superadmin("test@example.com")

    assert result is False

    audit_logs = db_session.query(bootstrap.AuditLog).all()
    assert len(audit_logs) == 0

def test_bootstrap_rejected_when_user_not_found(
    monkeypatch,
    db_session,
):
    monkeypatch.setattr(
        bootstrap,
        "get_settings",
        lambda: SimpleNamespace(bootstrap_enabled=True),
    )

    monkeypatch.setattr(
        bootstrap,
        "SessionLocal",
        lambda: db_session,
    )

    monkeypatch.setattr(
        bootstrap,
        "acquire_bootstrap_lock",
        lambda db: None,
    )

    result = bootstrap.bootstrap_superadmin(
        "missing@example.com"
    )

    assert result is False

    assignments = db_session.query(UserRoleAssignment).all()
    audit_logs = db_session.query(bootstrap.AuditLog).all()

    assert len(assignments) == 0
    assert len(audit_logs) == 0

def test_bootstrap_rejected_when_user_inactive(
    monkeypatch,
    db_session,
    test_user,
):
    monkeypatch.setattr(
        bootstrap,
        "get_settings",
        lambda: SimpleNamespace(bootstrap_enabled=True),
    )

    monkeypatch.setattr(
        bootstrap,
        "SessionLocal",
        lambda: db_session,
    )

    monkeypatch.setattr(
        bootstrap,
        "acquire_bootstrap_lock",
        lambda db: None,
    )

    test_user.is_active = False
    db_session.commit()

    result = bootstrap.bootstrap_superadmin(
        "test@example.com"
    )

    assert result is False

    assignments = db_session.query(UserRoleAssignment).all()
    audit_logs = db_session.query(bootstrap.AuditLog).all()

    assert len(assignments) == 0
    assert len(audit_logs) == 0

def test_bootstrap_cancelled(
    monkeypatch,
    db_session,
    test_user,
):
    monkeypatch.setattr(
        bootstrap,
        "get_settings",
        lambda: SimpleNamespace(bootstrap_enabled=True),
    )

    monkeypatch.setattr(
        bootstrap,
        "SessionLocal",
        lambda: db_session,
    )

    monkeypatch.setattr(
        bootstrap,
        "acquire_bootstrap_lock",
        lambda db: None,
    )

    monkeypatch.setattr(
        "builtins.input",
        lambda _: "CANCEL",
    )

    result = bootstrap.bootstrap_superadmin(
        "test@example.com"
    )

    assert result is False

    assignments = db_session.query(UserRoleAssignment).all()
    audit_logs = db_session.query(bootstrap.AuditLog).all()

    assert len(assignments) == 0
    assert len(audit_logs) == 0

def test_bootstrap_success(
    monkeypatch,
    db_session,
    test_user,
):
    monkeypatch.setattr(
        bootstrap,
        "get_settings",
        lambda: SimpleNamespace(bootstrap_enabled=True),
    )

    monkeypatch.setattr(
        bootstrap,
        "SessionLocal",
        lambda: db_session,
    )

    monkeypatch.setattr(
        bootstrap,
        "acquire_bootstrap_lock",
        lambda db: None,
    )

    monkeypatch.setattr(
        "builtins.input",
        lambda _: "BOOTSTRAP",
    )

    result = bootstrap.bootstrap_superadmin(
        "test@example.com"
    )

    assert result is True

    assignment = (
        db_session.query(UserRoleAssignment)
        .filter_by(
            user_id=test_user.id,
            role="superadmin",
            scope_type="global",
        )
        .one()
    )

    assert assignment.scope_id is None
    assert assignment.granted_by is None
    assert assignment.grant_source == "bootstrap"
    assert assignment.revoked_at is None

    audit_log = (
        db_session.query(bootstrap.AuditLog)
        .filter_by(event_type="role.bootstrap")
        .one()
    )

    assert audit_log.actor_type == "system"
    assert audit_log.actor_user_id is None
    assert audit_log.target_type == "user"
    assert audit_log.target_id == test_user.id

    assert audit_log.details == {
        "role": "superadmin",
        "scope_type": "global",
        "scope_id": None,
        "grant_source": "bootstrap",
    }

def test_bootstrap_rolls_back_on_commit_failure(
    monkeypatch,
    db_session,
    test_user,
):
    from sqlalchemy.exc import SQLAlchemyError

    monkeypatch.setattr(
        bootstrap,
        "get_settings",
        lambda: SimpleNamespace(bootstrap_enabled=True),
    )

    monkeypatch.setattr(
        bootstrap,
        "SessionLocal",
        lambda: db_session,
    )

    monkeypatch.setattr(
        bootstrap,
        "acquire_bootstrap_lock",
        lambda db: None,
    )

    monkeypatch.setattr(
        "builtins.input",
        lambda _: "BOOTSTRAP",
    )

    def fail_commit():
        raise SQLAlchemyError("Simulated database failure")

    monkeypatch.setattr(db_session, "commit", fail_commit)

    try:
        bootstrap.bootstrap_superadmin("test@example.com")
        assert False, "Expected SQLAlchemyError"
    except SQLAlchemyError:
        pass

    assignments = db_session.query(UserRoleAssignment).all()
    audit_logs = db_session.query(bootstrap.AuditLog).all()

    assert len(assignments) == 0
    assert len(audit_logs) == 0

