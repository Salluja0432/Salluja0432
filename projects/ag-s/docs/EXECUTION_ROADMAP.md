# AG-S execution roadmap

This roadmap describes the intended development sequence. It distinguishes documented foundations from planned implementation and does not imply that a future stage has been completed.

```mermaid
flowchart TD
    A["1 · Recover the original use case and define boundaries"] --> B["2 · Governance, permissions and approvals"]
    B --> C["3 · Shared records and evidence contracts"]
    C --> D["4 · Scoped adapters and coordination workflows"]
    D --> E["5 · Isolated integration and portability tests"]
    E --> F["6 · Evidence review and hardening"]
    F --> G["7 · Human-approved limited pilot"]
    G --> H["8 · Iterate and assess reusable public components"]
    F -. "Governance issue" .-> B
    E -. "Integration issue" .-> D
```

## Stage 1 — Origin question and system boundaries

**Origin:** AG-S began while developing an earlier software project. The initial question was whether multiple AI chatbots and development tools could be used from a more unified environment, sharing relevant context, folders, and files while reducing the need to switch constantly between applications.

The project then became an exploration of what was actually possible across different clients, connectors, local workspaces, and tool interfaces. The design evolved as capabilities and constraints became clearer; it did not begin with an assumption that all chatbots could share one unrestricted memory or filesystem.

**Purpose:** define what AG-S should coordinate and what must remain under the authority of the human and each individual project.

Work:
- Record the original workflow and its context-sharing needs.
- Identify what each AI client or development tool can expose and under which permissions.
- Establish project sovereignty and canonical-source boundaries.
- Identify human approval points and actions that must remain outside autonomous authority.

**Public maturity:** the origin, design question, and conceptual boundaries are documented. The integrated workflow has so far been exercised only in the author's local desktop environment.

## Stage 2 — Governance and security model

**Purpose:** make authority, permissions, and accountability explicit before expanding automation.

Work:
- Define human ownership and approval requirements.
- Default to read-only access and least privilege.
- Separate client capabilities, credentials, and scopes.
- Define evidence requirements for completion claims and change control.

**Public maturity:** principles and operating constraints are documented. Enforcement by every future adapter has not been demonstrated.

## Stage 3 — Shared records and contracts

**Purpose:** establish stable structures for exchanging coordination data.

Work:
- Define records for projects, tasks, agents, servers/tools, artifact manifests, and evidence.
- Version schemas and preserve released baselines.
- Provide synthetic examples and repeatable validation.

**Public maturity:** contract v0.1.0 is adopted and included in this snapshot. Its recorded validation results are summarized in [VALIDATION.md](VALIDATION.md).

## Stage 4 — Scoped adapters and workflows

**Purpose:** connect individual AI clients and development tools without assuming they share memory or permissions.

Planned work:
- Define narrow, host-specific adapter interfaces.
- Resolve the authoritative repository and project context for each task.
- Provide scoped, auditable handoffs.
- Keep write operations separate from read and proposal operations.

**Public maturity:** architectural direction only. A generally available cross-client adapter layer is not included in this public snapshot.

## Stage 5 — Isolated integration and portability tests

**Purpose:** test the proposed workflows outside the original desktop environment, without exposing production projects or credentials.

Planned work:
- Use synthetic or disposable project data.
- Reproduce setup in a clean environment.
- Verify permission boundaries and failure behavior in each supported host.
- Test provenance, artifact references, cancellation, retries, and incomplete evidence.
- Record test results and unresolved risks.

**Public maturity:** broader portability and clean-environment validation remain planned. Local testing does not establish general compatibility.

## Stage 6 — Review and hardening

**Purpose:** examine whether the evidence supports the claimed behavior.

Planned work:
- Review test coverage, failure modes, and security assumptions.
- Resolve defects before widening scope.
- Obtain human review of changes to contracts and workflows.
- Publish limitations alongside results.

**Public maturity:** governance requirement; future integration-specific results remain to be established.

## Stage 7 — Human-approved limited pilot

**Purpose:** test a narrow, real workflow under explicit human supervision.

Planned work:
- Select a bounded project and task.
- Approve exact repositories, paths, tools, and permitted actions.
- Require evidence and human acceptance before consequential writes.
- Stop or roll back when the agreed boundaries are exceeded.

**Public maturity:** future milestone, not a current deployment claim.

## Stage 8 — Iteration and possible broader use

**Purpose:** use independently reviewed feedback to decide whether parts of AG-S should be made easier for others to reuse.

Planned work:
- Improve interoperability based on observed use.
- Document reproducible installation and operation.
- Invite external review and contributions after release boundaries are settled.
- Identify which components are genuinely reusable outside the original workflow.
- Measure adoption only from verifiable external evidence.

**Public maturity:** long-term direction. No third-party adoption is claimed.

## Feedback loops

A failed integration should return to adapter design. A governance or permission failure should reopen the security model. A contract defect should result in a reviewed, versioned contract change rather than silently changing an adopted baseline.
