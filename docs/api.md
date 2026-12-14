# API Contract

**Base path:** `/api/v1` · **Transport:** JSON over HTTPS · **Status:** initial resource map

## Resource map
| Domain | Routes |
|---|---|
| Auth | `/auth/register`, `/auth/login`, `/auth/refresh`, `/auth/logout` |
| Identity | `/users`, `/members`, `/minecraft-accounts` |
| Access | `/roles`, `/permissions`, `/access-assignments` |
| Operations | `/hosts`, `/connectors`, `/servers`, `/players`, `/operations`, `/backups` |
| Construction | `/worlds`, `/locations`, `/buildings`, `/projects`, `/archives` |
| Governance | `/governance/rule-sets`, `/proposals`, `/votes`, `/decisions` |
| Audit | `/audit-events`, `/audit-events/{id}/verify` |

## Connector endpoints
- `POST /connectors/register` — enroll with a one-time enrollment credential.
- `POST /connectors/heartbeat` — report connector health/version.
- `GET /connectors/tasks` — fetch tasks authorized for this connector.
- `POST /connectors/tasks/{task_id}/result` — submit task result.
- `POST /connectors/servers/{server_id}/status` — report observed status.

Connector authentication is separate from user authentication. Each connector is bound to one host and receives only that host's capabilities.

## Conventions
UUID resource IDs; UTC ISO-8601 timestamps; paginated collections; stable machine-readable error codes; idempotency keys for retry-sensitive mutations; correlation IDs in audit events; optimistic concurrency for mutable configuration. Never expose secrets.

## Safety
Read access does not imply execute permission. Destructive actions use explicit action endpoints, not unrestricted PATCH. Server commands use allowlisted operation types and validated parameters; arbitrary shell execution is out of scope. Decision recording and technical execution are separate. Every mutation emits an audit event.
