# Permissions and Access Control

## Principles
1. Least privilege by default.
2. Both permission and resource scope are required.
3. Community offices are not software roles.
4. Governance authority, operational execution, and read access are distinct.
5. Sensitive actions require explicit confirmation and audit events.
6. A recorded decision does not itself grant technical execution permission.

## Baseline roles
| Role | Intended capability |
|---|---|
| superadmin | Platform configuration, account recovery, role administration, connector lifecycle |
| admin | Community administration within assigned scopes |
| operator | Approved server operations within assigned server scopes |
| viewer | Read-only access to permitted resources |

These are platform roles, not a hierarchy of community political authority. Do not assign superadmin broadly.

## Permission namespaces
- `identity.read`, `identity.manage`
- `access.roles.read`, `access.roles.assign`
- `governance.proposals.read`, `governance.proposals.submit`, `governance.review`, `governance.votes.cast`, `governance.decisions.record`
- `construction.worlds.read`, `construction.projects.manage`, `construction.archive.manage`
- `operations.servers.read`, `operations.servers.manage`, `operations.commands.execute`, `operations.backups.create`, `operations.backups.restore`
- `audit.read`, `audit.integrity.verify`

Actual grants must be explicitly configured; this document does not presume every role receives every permission.

## Scope model
Global, Server, World, and Project. A request must match both its permission and scope. Global grants should be rare.

## High-risk actions
Server commands/state changes, backup restore/deletion, role changes, identity relinking, decision correction/voiding, and archive deletion require dedicated policy, strong confirmation, and audit. Consider two-person approval for destructive operations; the community must approve the exact policy.

## Authorization sequence
Authenticate actor → resolve action/target → check permission → check scope → validate resource state/policy → check approval/confirmation → execute → record outcome. Deny by default. Never infer authority from display name, Minecraft username, or committee title.

## Audit fields
Actor ID, effective permission, scope, action, target, timestamp, correlation ID, decision rationale, and result. Never log passwords, access tokens, or secrets.
