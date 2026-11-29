# Project status

**Snapshot date:** 2026-11-29  
**Maturity:** early-stage documentation and contract prototype

## Origin and current scope

AG-S originated during development of an earlier software project. Its starting question was whether multiple AI chatbots and development tools could be used from a more unified environment, sharing relevant context, folders, and files while reducing constant switching between applications.

The work evolved into an exploration of context exchange, tool capabilities, permissions, provenance, and human-governed coordination. The integrated workflow has so far been exercised only in the author's local desktop environment.

## Completed and recorded

- A federated architecture separating AG-S governance from each project's own source of truth.
- Human approval and least-privilege rules documented as default operating constraints.
- Shared-record contract v0.1.0 formally adopted on 2026-11-22.
- Seven JSON Schema documents covering the shared envelope and six record types.
- Seven synthetic examples and a reproducible Python validator.
- A recorded validation run: 7/7 schema meta-checks passed, 7/7 examples passed, and 18/18 negative cases were rejected.
- Immutable versioning and evidence/provenance rules documented for future changes.
- Apache License 2.0 adopted for the material contained in this public AG-S snapshot; see [license scope](../LICENSE_STATUS.md).

## In progress / next steps

- Re-run validation from this public snapshot and add a reproducible CI workflow.
- Expand synthetic interoperability and security tests.
- Document adapter interfaces without implying that a host-specific integration is a general AG-S runtime.
- Test setup and selected workflows in a clean environment beyond the original desktop.
- Evaluate which components are portable and useful enough to publish as a standalone project.
- Invite independent technical review and respond to real community feedback.

## Explicitly not claimed

- No verified third-party adopters, downstream dependents, package downloads, or external contributor metrics.
- No production deployment, hosted service, shared database, distributed lock, or generally available AG-S MCP gateway.
- No autonomous cross-client orchestration or unrestricted agent write access.
- No demonstrated general compatibility across chatbot clients, clean-machine installation, or multi-user deployment.

The project should be evaluated as an early-stage exploration and developer-tooling prototype, not as a mature hosted platform. The public snapshot is a curated subset of the wider working project; its Apache-2.0 license scope is documented separately.
