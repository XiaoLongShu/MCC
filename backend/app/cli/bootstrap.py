
import argparse
import sys

from sqlalchemy import select, text
from sqlalchemy.exc import SQLAlchemyError

from app.core.config import get_settings
from app.db.database import SessionLocal
from app.models import AuditLog, User, UserRoleAssignment

BOOTSTRAP_LOCK_ID = 728194625301


def acquire_bootstrap_lock(db) -> None:
    if db.bind.dialect.name != "postgresql":
        raise RuntimeError("Bootstrap requires PostgreSQL.")

    db.execute(
        text("SELECT pg_advisory_xact_lock(:lock_id)"),
        {"lock_id": BOOTSTRAP_LOCK_ID},
    )


def bootstrap_superadmin(email: str) -> bool:
    settings = get_settings()

    if not settings.bootstrap_enabled:
        print("Error: Bootstrap is disabled.")
        return False

    email = email.strip().lower()

    if not email:
        print("Error: Email cannot be empty.")
        return False

    with SessionLocal() as db:
        try:
            acquire_bootstrap_lock(db)

            existing_admin = db.scalar(
                select(UserRoleAssignment).where(
                    UserRoleAssignment.role == "superadmin",
                    UserRoleAssignment.scope_type == "global",
                    UserRoleAssignment.scope_id.is_(None),
                    UserRoleAssignment.revoked_at.is_(None),
                )
            )

            if existing_admin:
                print(
                    "Error: An active global superadmin already exists."
                )
                return False

            user = db.scalar(
                select(User).where(User.email == email)
            )

            if user is None:
                print(
                    "Error: User not found. Register the account first."
                )
                return False

            if not user.is_active:
                print("Error: This user account is inactive.")
                return False

            print(f"\nTarget account: {user.email}")
            print(f"Display name: {user.display_name}")
            print("Role: superadmin")
            print("Scope: global")

            confirmation = input(
                '\nType "BOOTSTRAP" to confirm: '
            )

            if confirmation != "BOOTSTRAP":
                print("Bootstrap cancelled.")
                return False

            assignment = UserRoleAssignment(
                user_id=user.id,
                role="superadmin",
                scope_type="global",
                scope_id=None,
                granted_by=None,
                grant_source="bootstrap",
            )

            audit_log = AuditLog(
                event_type="role.bootstrap",
                actor_type="system",
                actor_user_id=None,
                target_type="user",
                target_id=user.id,
                details={
                    "role": "superadmin",
                    "scope_type": "global",
                    "scope_id": None,
                    "grant_source": "bootstrap",
                },
            )

            db.add_all([assignment, audit_log])
            db.commit()

            print("\nBootstrap completed successfully.")
            print(f"Superadmin granted to: {user.email}")
            print("Audit event recorded: role.bootstrap")

            return True

        except Exception:
            db.rollback()
            raise


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Initialize the first MCC superadmin."
    )
    parser.add_argument(
        "--email",
        required=True,
        help="Email address of an existing MCC user.",
    )

    args = parser.parse_args()

    try:
        success = bootstrap_superadmin(args.email)
    except SQLAlchemyError as exc:
        print(
            f"Bootstrap failed: {exc}",
            file=sys.stderr,
        )
        sys.exit(1)
    except RuntimeError as exc:
        print(
            f"Bootstrap failed: {exc}",
            file=sys.stderr,
        )
        sys.exit(1)

    if not success:
        sys.exit(1)


if __name__ == "__main__":
    main()

