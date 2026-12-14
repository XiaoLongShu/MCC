from enum import StrEnum


class Role(StrEnum):
    SUPERADMIN = "superadmin"
    ADMIN = "admin"
    OPERATOR = "operator"
    VIEWER = "viewer"


class ScopeType(StrEnum):
    GLOBAL = "global"
    SERVER = "server"
    WORLD = "world"
    PROJECT = "project"


class Permission(StrEnum):
    # Identity
    IDENTITY_READ = "identity.read"
    IDENTITY_MANAGE = "identity.manage"

    # Access control
    ROLES_READ = "access.roles.read"
    ROLES_ASSIGN = "access.roles.assign"

    # Governance
    PROPOSALS_READ = "governance.proposals.read"
    PROPOSALS_SUBMIT = "governance.proposals.submit"
    GOVERNANCE_REVIEW = "governance.review"
    VOTES_CAST = "governance.votes.cast"
    DECISIONS_RECORD = "governance.decisions.record"

    # Construction
    WORLDS_READ = "construction.worlds.read"
    PROJECTS_MANAGE = "construction.projects.manage"
    ARCHIVE_MANAGE = "construction.archive.manage"

    # Server operations
    SERVERS_READ = "operations.servers.read"
    SERVERS_MANAGE = "operations.servers.manage"
    COMMANDS_EXECUTE = "operations.commands.execute"
    BACKUPS_CREATE = "operations.backups.create"
    BACKUPS_RESTORE = "operations.backups.restore"

    # Audit
    AUDIT_READ = "audit.read"
    AUDIT_INTEGRITY_VERIFY = "audit.integrity.verify"


PERMISSION_CATALOG = frozenset(Permission)
ROLE_PERMISSIONS: dict[Role, frozenset[Permission]] = {
    Role.SUPERADMIN: frozenset(Permission),

    Role.ADMIN: frozenset({
        Permission.IDENTITY_READ,
        Permission.ROLES_READ,
        Permission.PROPOSALS_READ,
        Permission.PROPOSALS_SUBMIT,
        Permission.WORLDS_READ,
        Permission.PROJECTS_MANAGE,
    }),

    Role.OPERATOR: frozenset({
        Permission.SERVERS_READ,
        Permission.SERVERS_MANAGE,
        Permission.COMMANDS_EXECUTE,
        Permission.BACKUPS_CREATE,
    }),

    Role.VIEWER: frozenset({
        Permission.IDENTITY_READ,
        Permission.PROPOSALS_READ,
        Permission.WORLDS_READ,
        Permission.SERVERS_READ,
    }),
}


def get_role_permissions(role: Role) -> frozenset[Permission]:
    return ROLE_PERMISSIONS.get(role, frozenset())
