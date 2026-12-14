# MCC Architecture

**Baseline:** v0.3 · **Status:** initial technical specification

## Product boundary
MCC is a system of record and operational assistant. The existing community committee and its rules remain authoritative. Eligibility, quorum, thresholds, appeals, and office responsibilities must be confirmed against community rules before activation.

## Deployment topology
```text
Browser / Mobile
      | HTTPS
      v
MCC Web Portal
      |
MCC Cloud API
  | Identity & Access
  | Governance
  | Construction
  | Operations
  | Audit
      |                 PostgreSQL
      +---------------- Object Storage
      ^
      | authenticated outbound channel
Host Connector(s) ---- Local JavaServer(s)
       |                    |
       +---- optional server plugin adapter
```

The cloud control plane is separate from game hosts. Host connectors initiate outbound authenticated communication. Do not expose RCON directly to the public internet; use a private network/VPN or a mutually authenticated channel.

## Logical modules
- **Identity:** MCC users, community member profiles, Minecraft UUID links, verification evidence.
- **Access Control:** role assignments, permissions, resource scopes, policy checks.
- **Governance:** proposal workflow, voting records, decision register, versioned rule sets.
- **Construction:** worlds, locations/districts, buildings, projects, archive metadata.
- **Operations:** host/server registry, player observations, connector tasks, backups and status.
- **Audit:** actor-attributed event history and integrity verification.

Modules share identity and audit contracts but keep business rules isolated.

## Identity
An MCC user may link multiple Minecraft UUIDs. UUID is the stable game identity; usernames are display snapshots only. Initial verification may use an in-game challenge code. OAuth/provider verification can be added later. Never store Microsoft passwords or session secrets.

## Authorization
Use RBAC plus resource scopes (Global, Server, World, Project). Every mutation evaluates actor, permission, target scope, resource state, and required approvals/confirmation. Community office and MCC role are separate; a committee title does not automatically grant Minecraft operator privileges.

## Connector
Default: one connector per Minecraft host, managing multiple JavaServer instances. Optional server plugins provide richer events and in-game identity challenges. Tasks must be allowlisted, time-bounded, attributable, and audited. Arbitrary remote shell execution is out of scope.

## Security and reliability
- TLS everywhere; secrets never committed.
- Short-lived user tokens and revocable host-bound connector credentials.
- Rate limits and replay protection on connector endpoints.
- Stale heartbeat becomes **Unknown**, not an assumed Offline state.
- Versioned database migrations and tested backups/restores.
- Audit actor, action, target, timestamp, result, and correlation ID.

## Architecture decisions
| Concern | Baseline |
|---|---|
| Scope | Hybrid community + multi-server |
| Roles | superadmin, admin, operator, viewer |
| Identity | One MCC user to many Minecraft UUIDs |
| Deployment | Cloud control plane |
| Governance | Versioned configurable rules |
| Connector | One per host |
| Login | Email/password first; OAuth reserved |
| Audit | Append-oriented for sensitive records |
| Backend | FastAPI |
| Database | PostgreSQL hosted; SQLite local tests |
