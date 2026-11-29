# Architecture

## Purpose

AG-S is a coordination and governance layer across multiple projects. It is not a universal code repository and not a single autonomous agent.

## Separation of responsibilities

- **AG-S core:** reusable architecture, governance principles, record contracts, workflows, and cross-project coordination.
- **Project repositories:** authoritative code, data, project-specific instructions, decisions, and acceptance criteria.
- **AI clients and tools:** independent hosts with their own capabilities, permissions, credentials, and integration surfaces.
- **Adapters:** host-specific, least-privilege routes for retrieving approved context or proposing work.

No client automatically inherits another client's memory, tools, credentials, or permissions.

## Coordination lifecycle

1. A human selects the project and defines the task.
2. The coordinator records objective, scope, constraints, and acceptance criteria.
3. An executor receives only the required context and permitted capabilities.
4. Evidence is collected and checked against each criterion.
5. A reviewer examines the result and its provenance.
6. The responsible human approves any consequential change or publication.
7. The canonical record is updated without rewriting historical evidence.

## Shared record model

The v0.1.0 contract defines six record types:

| Record | Purpose |
|---|---|
| `project` | Project identity and authoritative source boundaries |
| `task` | Scope, ownership, lifecycle, approvals, and acceptance criteria |
| `agent` | Verified client or agent capabilities and limits |
| `server` | Integration/server metadata and per-tool risk classification |
| `artifact_manifest` | Artifact provenance and integrity metadata |
| `evidence` | Observation source, verification method, result, and limitations |

Each record uses a common envelope, stable identifiers, schema versioning, and timezone-aware timestamps.

## Provenance and boundaries

A read should identify the repository, revision, and path from which the content came. A status statement should distinguish direct observation, tool output, automated test, and agent self-report. An agent's own statement is not independent verification.

The architecture deliberately avoids assuming a common database, shared chat history, distributed filesystem lock, or unrestricted cross-client access.
