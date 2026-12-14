# Deployment Guide

## Environments
- Local: API with SQLite or local PostgreSQL.
- Integration: Docker Compose with PostgreSQL and API.
- Hosted: cloud API, managed PostgreSQL, private object storage, TLS reverse proxy, monitoring, backups.
- Minecraft hosts: host-level Connector deployed independently from the cloud app.

## Initial stack
Python, FastAPI, Pydantic v2, SQLAlchemy 2.x, Alembic, PostgreSQL, Docker Compose; Caddy or Nginx as TLS reverse proxy. Pin exact dependency versions in implementation and upgrade deliberately.

## Configuration and secrets
Use environment variables or a secret manager. Commit only a sanitized `.env.example`. Never commit production credentials, private keys, database dumps, or live connector tokens.

## Network boundaries
- Public ingress: HTTPS to reverse proxy only.
- Database: private network only.
- Connector: outbound authenticated connection to MCC.
- RCON: private host network only; never public.
- Object storage: private by default; short-lived signed URLs when required.

## Backups
Back up PostgreSQL and object storage independently. Encrypt backups, restrict restore permissions, and conduct periodic restore tests. A backup is not reliable until restore is verified.

## Readiness checklist
- [ ] TLS and secure headers
- [ ] Secrets outside Git
- [ ] Migrations tested
- [ ] Admin bootstrap documented
- [ ] Authentication rate limits
- [ ] Sensitive mutations audited
- [ ] Monitoring and alerting
- [ ] Database and object restore tested
- [ ] Connector enrollment and revocation tested
- [ ] No public RCON exposure
