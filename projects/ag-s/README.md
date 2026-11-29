# AntiGravity System (AG-S)

**A human-governed, evidence-first coordination framework for AI-assisted work across independent projects and tools.**

AG-S explores how people can coordinate multiple AI assistants and development tools without treating their private chat histories, permissions, or capabilities as a shared source of truth.

## The problem

AI-assisted work is often split across clients, repositories, local workspaces, and conversations. This makes it difficult to keep task scope, decisions, provenance, acceptance criteria, and permissions consistent. AG-S proposes a common coordination layer while leaving each project's own repository and instructions authoritative.

## Design

- **Project sovereignty:** each project keeps ownership of its code, data, instructions, and acceptance criteria.
- **Explicit human authority:** agents may prepare and inspect work; consequential writes and external actions require scoped human approval.
- **Read-only by default:** access is granted only for a named task and purpose.
- **Evidence before completion:** completion claims point to evidence and are reviewed against explicit criteria.
- **Host-specific adapters:** different AI clients receive only the integrations and capabilities they actually support.
- **Versioned shared records:** stable schemas describe projects, tasks, agent capabilities, tools, artifacts, and evidence.

## What is available in this snapshot

- A documented federated architecture and governance model.
- An adopted shared-record contract, v0.1.0, based on JSON Schema Draft 2020-12.
- Seven JSON Schema documents covering a common envelope and six record types.
- Seven synthetic example records, a reproducible Python validator, and a validation report.
- Explicit versioning, provenance, security, and change-control boundaries.

Start with [Architecture](docs/ARCHITECTURE.md), [Governance](docs/GOVERNANCE.md), [Current status](docs/STATUS.md), and the [contract package](contracts/v0.1.0/README.md).

## Maturity and limitations

AG-S is an early-stage, documentation-and-contract-focused engineering project. This snapshot is not a hosted platform, autonomous agent runtime, or production coordination service. It does not include a hosted database, distributed lock, or deployed AG-S MCP gateway. The project has no verified external adoption or downstream-dependency metrics at the time of this publication.

The validation figures in the contract report describe a recorded validation run; they are not a claim that every integration or deployment scenario has been independently tested.

## License status

**No license has been selected yet.** Public visibility alone does not grant permission to reuse, modify, or redistribute this material. See [LICENSE_STATUS.md](LICENSE_STATUS.md). This preview must not be described as OSI-licensed until the rights holder selects and adds an approved license.

## Scope of this public edition

This is a curated public snapshot, not a mirror of the complete working repository. Private operational records, machine-specific setup data, credential-handling details, project-specific private material, and chat-derived notes have been excluded. See [source snapshot notes](docs/SOURCE_SNAPSHOT.md).
