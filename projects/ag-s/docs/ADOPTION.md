# Decision record — shared-record contract v0.1.0

**Decision ID:** AGS-DEC-2026-001  
**Date:** 2026-11-22  
**Status:** approved by the project owner  
**Scope:** shared structured records and contract lifecycle

## Context

The project needed a stable, machine-readable way to describe project profiles, tasks, AI client capabilities, integration servers and tools, artifact manifests, and evidence. The goal is to support consistent context exchange without relying on private chat history or model memory.

## Decision

Adopt the shared-record contract as v0.1.0 using JSON Schema Draft 2020-12. The release defines six record types: `project`, `task`, `agent`, `server`, `artifact_manifest`, and `evidence`.

Decisions and handoffs remain human-readable Markdown artifacts in this version. The contract is an immutable baseline; any change requires a separately versioned release, validation, documented review, and human approval.

## Boundaries

This adoption decision did not deploy a database, API, hosted MCP service, or production client integration. It did not grant new credentials or write permissions. Examples remain synthetic and are not production project records.

## Validation evidence

The recorded validation summary is included in [validation-report.json](../contracts/v0.1.0/validation-report.json), with details in the [contract README](../contracts/v0.1.0/README.md).
