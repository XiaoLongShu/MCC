# MCC — Minecraft Command Center

MCC is a community management and operations platform for the 摸鱼小分队 Minecraft community.

> **Governance boundary:** MCC records, assists, and audits the community's existing committee process. It does not replace the committee or make decisions on its behalf.

**Status:** Foundation / v0.1 · **Architecture baseline:** v0.3

## Core domains
- **Governance:** proposals, reviews, votes, decisions, execution records, versioned rules.
- **Construction:** worlds, districts, buildings, projects, DSDC archive metadata.
- **Operations:** multi-server inventory, status, player identity links, connector tasks, backups.
- **Identity & Access:** MCC accounts, community profiles, linked Minecraft UUIDs, scoped permissions.
- **Audit:** append-oriented records for sensitive actions and governance events.

## Technology baseline
Python + FastAPI · Pydantic v2 · SQLAlchemy 2.x · PostgreSQL · Alembic · Docker Compose. SQLite may be used for isolated local tests. The frontend remains an independently evolving responsive web app.

## Documentation
- [Architecture](docs/architecture.md)
- [Permissions](docs/permissions.md)
- [Database](docs/database.md)
- [Governance](docs/governance.md)
- [API](docs/api.md)
- [Deployment](docs/deployment.md)
- [Roadmap](docs/roadmap.md)

## Initial non-goals
- No automated policy decisions or committee vote substitution.
- No public RCON exposure.
- No unrestricted remote shell execution.
- No destructive server actions until authorization, confirmation, and audit controls are implemented.

Build the cloud control plane and its contracts first. Connect real Minecraft servers only after identity, authorization, task execution, and audit boundaries are testable.
