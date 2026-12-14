# MCC Roadmap

## Milestone 0 — Specification baseline
- [x] Product boundary and governance principle
- [x] Cloud control-plane topology
- [x] Identity linking and role/scope model
- [x] Governance, construction, operations, audit domains
- [x] API and deployment contracts

## Milestone 1 — Runnable foundation
- [ ] Python package and FastAPI application
- [ ] Settings management and health endpoint
- [ ] SQLAlchemy models and Alembic setup
- [ ] PostgreSQL Docker Compose environment
- [ ] Automated tests and lint/type checks
- [ ] Safe development instructions

**Exit criteria:** a developer can clone, configure, start API and database, run migrations, and pass tests.

## Milestone 2 — Identity and access
- [ ] Email/password login and secure password hashing
- [ ] User/member separation
- [ ] Minecraft UUID linking with verification challenge
- [ ] RBAC and scoped authorization
- [ ] Audit identity and permission changes

## Milestone 3 — Read-only operations
- [ ] Host, connector, server registry
- [ ] Connector enrollment, heartbeat, revocation
- [ ] Server status reporting and player UUID observations
- [ ] Read-only operations dashboard

## Milestone 4 — Governance and construction records
- [ ] Versioned rule sets
- [ ] Proposal/review/decision register
- [ ] Configurable voting after community rules are confirmed
- [ ] World/building/project records
- [ ] DSDC archive metadata and version history

## Milestone 5 — Controlled execution
- [ ] Connector task queue and allowlisted operations
- [ ] Confirmation and optional dual approval for high-risk tasks
- [ ] Backup creation and verified restore
- [ ] Tamper-evident audit verification

## Milestone 6 — Production hardening
- [ ] OAuth if desired
- [ ] Monitoring, alerting, rate limits
- [ ] Security review and recovery drills
- [ ] Retention/privacy policy and user acceptance testing

## Immediate next task
Implement Milestone 1 only. Keep server command execution and live voting disabled until policy and safety requirements are implemented and reviewed.
