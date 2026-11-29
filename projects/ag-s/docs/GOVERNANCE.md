# Governance and security principles

## Authority

The human project owner remains the final authority for decisions, permissions, external operations, costs, integration, and publication. AG-S organizes work; it does not grant itself authority.

## Default access model

- Read-only is the default.
- Write access requires an explicit, task-specific scope.
- An approval for one path or action does not authorize adjacent changes, commits, pushes, deployments, or publication.
- Tool permissions must be checked in the actual host; documentation or agent claims do not prove that a control is enforced.

## Least privilege

Each client or adapter receives only the capabilities needed for its task. Credentials are separated by client and scope. Secrets, authorization headers, cookies, private keys, and personal data must not be stored in shared records, prompts, examples, reports, or source control.

## Evidence and acceptance

- Every completion criterion should have its own evidence reference.
- A completed task must satisfy all acceptance criteria.
- Required human approval must be recorded as approved.
- Evidence should identify its source and verification method.
- Agent self-reports must not be presented as independent test results.

## Change control

Released contracts are immutable. Changes require a new version, validation, a documented proposal, and human approval. Historical evidence is preserved rather than silently rewritten.

## Operational caution

File permission controls are not a universal sandbox for terminals, external processes, or MCP tools. Integrations must be tested in disposable environments before exposure to real project material. No shared runtime, write adapter, or production deployment is implied by the existence of the documents in this snapshot.
