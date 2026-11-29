# AG-S shared-record contract v0.1.0

**Status:** adopted canonical baseline  
**Schema dialect:** JSON Schema Draft 2020-12  
**Scope:** initial structured-record contract for AG-S

## Record types

- `project` — project identity and source-of-truth boundaries
- `task` — task scope, ownership, status, approval, and acceptance criteria
- `agent` — verified AI client or agent capabilities and limitations
- `server` — integration server metadata and per-tool risk classification
- `artifact_manifest` — artifact provenance and integrity metadata
- `evidence` — observation source, verification method, result, and limitations

The seven schema documents include a shared record envelope plus one schema for each record type. Records require a schema version, stable identifier, and timezone-aware timestamps. Undeclared properties are rejected.

## Evidence and task completion

Each acceptance criterion has a stable identifier, status, and its own evidence references. A criterion may be marked `MET` only when it cites evidence. A task may be `COMPLETED` only when all its criteria are met; required approval must be approved. Task-level evidence references aggregate the criterion-level references.

## Examples and validator

All example records are synthetic. They are provided to demonstrate the contract and must not be treated as live project state.

The package includes seven examples, a pinned Python dependency, and an offline validator that checks schemas, examples, selected semantic rules, artifact fixture integrity, and negative cases.

Run from `projects/ag-s/`:

```bash
python -m pip install -r contracts/v0.1.0/requirements.txt
python contracts/v0.1.0/validate_contracts.py
```

The recorded validation results and known limitations are summarized in [docs/VALIDATION.md](../../docs/VALIDATION.md).

## Transport registry

MCP server records distinguish `STDIO`, `STREAMABLE_HTTP`, `SSE_LEGACY`, and `CUSTOM`. A custom transport requires an explicit name. A server record describes only the protocol revisions actually verified; it does not certify that a host is configured or operating correctly.

Reference: [MCP transport specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

## Known limitations

The validator checks that criterion-level evidence references are included in the task-level aggregate, but it does not prove that the evidence is sufficient or resolve every reference to a canonical record. It does not download and hash external URIs. Human review remains essential, and an agent's self-report is not independent verification.

## Version control

This is an immutable v0.1.0 contract snapshot. Any change to accepted record structure or lifecycle semantics must be proposed in a new versioned directory, validated, documented, and approved. See [CHANGELOG.md](CHANGELOG.md) and [ADOPTION.md](../../docs/ADOPTION.md).
