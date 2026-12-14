# Database Design

## Conventions
- PostgreSQL is the hosted system of record; SQLite is for isolated local development/tests.
- UUID primary keys for durable entities; human-readable IDs (e.g. MC-0001, BLD-0001, GOV-0001) are labels only.
- Store timestamps in UTC. Use foreign keys, uniqueness constraints, indexes, and Alembic migrations.

## Identity and access
| Table | Purpose |
|---|---|
| users | MCC login accounts and account state |
| members | Community member profile |
| minecraft_accounts | Linked Minecraft UUIDs and name snapshots |
| identity_verifications | Verification method and result |
| roles / permissions | Platform roles and capabilities |
| user_roles / role_permissions | Scoped role assignments and grants |
| access_scopes | Resource scope definitions |

Enforce normalized email uniqueness and unique active Minecraft UUID links. Record grantor and scope for role assignments.

## Governance
| Table | Purpose |
|---|---|
| governance_rule_sets | Immutable/versioned rule snapshots |
| proposals | Proposal metadata and lifecycle state |
| proposal_reviews | Review history |
| votes | Eligible-member vote records or protected ballot references |
| decisions | Formal decision register |
| execution_records | Implementation result linked to a decision |

Each proposal binds to the exact rule-set version used. Historical outcomes must not be silently recalculated using current rules. If ballots are confidential, separate voter identity from published aggregates.

## Construction
worlds, locations, buildings, projects, archive_objects, archive_versions. A building is persistent; a project represents a phase of work. A world may migrate between servers without changing logical identity. Large DSDC files belong in object storage, not relational rows. Store checksum (SHA-256), size, media type, version, creator, timestamps, storage key, and access policy.

## Operations
hosts, connectors, servers, server_worlds, players, connector_tasks, backups. Server status: Online, Offline, Starting, Stopping, Maintenance, Unknown. A stale heartbeat must result in Unknown.

## Audit
`audit_events` is append-oriented: actor, action, target, timestamp, outcome, correlation ID, structured metadata. Ordinary application roles should not have UPDATE/DELETE privileges. Hash chaining plus periodic external digest anchoring can provide tamper evidence, but does not by itself prove authorship or prevent a privileged operator rewriting the entire chain.

## Privacy and retention
Define retention before production. Minimize personal data; restrict identity evidence; do not collect chat contents or unrelated telemetry by default. Corrections to historical records should be represented as new events, not silent overwrites.
