# Changelog — AG-S shared-record contract

## v0.1.0 — 2026-11-22

**Status:** Adopted initial canonical release.

- Establishes the common record envelope and six structured record types: project profile, task, agent/client profile, MCP server/tool registry, artifact manifest, and evidence.
- Uses JSON Schema Draft 2020-12 with strict object-property handling.
- Requires criterion-level evidence references for task acceptance criteria.
- Requires all criteria to be `MET` before a task can become `COMPLETED`.
- Requires `APPROVED` when task approval is required and `NOT_REQUIRED` otherwise.
- Aligns MCP server transport labels to the 2026-07-28 protocol baseline: `STDIO`, `STREAMABLE_HTTP`, `SSE_LEGACY`, and `CUSTOM`.
- Includes seven synthetic examples, a pinned Python validator, and validation report.
- Keeps decision narratives and agent handoffs in Markdown.

The earlier `contracts/draft-0.1.0/` directory is retained unchanged as historical draft/evidence. Canonical records must use the adopted `contracts/v0.1.0/` schemas.

## Versioning policy

- **Patch release:** documentation or validator corrections that do not change the contract's accepted record language or semantic meaning.
- **Minor release:** backwards-compatible additions, such as optional fields or a new independently versioned record type, after verifying old valid records remain valid.
- **Major release:** breaking changes, including required-field additions, renames/removals, type changes, stricter constraints that reject previously valid records, incompatible enum changes, identifier changes, or changed lifecycle semantics.

When uncertain whether a change is backwards-compatible, treat it as breaking and require a major version. Never change an existing version directory in place. Migrations must be explicit and preserve the original record and source revision.
