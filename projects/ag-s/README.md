# AntiGravity System (AG-S)

**A human-governed coordination framework for AI-assisted work across independent projects, agents, and development tools.**

AG-S is a research and engineering project exploring a practical question:

> How can multiple AI assistants collaborate on complex work while keeping humans in control, preserving each project's authority, and making every important action traceable?

Rather than treating several AI tools as one all-powerful agent, AG-S proposes a federated model: each project remains the source of truth for its own code, data, instructions, and decisions. A coordination layer helps route work, share only the context needed for a task, and check results against explicit evidence and approval requirements.

## 1. What problem does AG-S address?

AI-assisted development often spans different applications, conversations, repositories, local workspaces, and tools. Context becomes fragmented; an assistant may report that work is complete without independent evidence; and permissions can be difficult to reason about across systems.

AG-S aims to make this work more structured through:

- **Project sovereignty:** each project retains its own canonical repository and rules.
- **Human governance:** consequential actions remain subject to explicit human approval.
- **Least privilege:** agents receive only the context and capabilities required for a defined task.
- **Evidence-led completion:** status claims are checked against acceptance criteria and traceable evidence.
- **Interoperability:** versioned records describe projects, tasks, agents, tools, artifacts, and evidence.
- **Auditable coordination:** decisions, provenance, handoffs, and limitations remain understandable to a human reviewer.

## 2. How is it intended to work?

At a high level, a human defines the task and its boundaries. AG-S identifies the authoritative project context, prepares a scoped handoff to a suitable tool or agent, and collects the resulting artifacts and evidence. A reviewer checks the result against acceptance criteria. Any consequential write, integration, deployment, or publication remains subject to the required human approval.

The architecture is federated: AG-S coordinates work; it does not replace project repositories or silently inherit credentials and permissions from connected tools.

See the [architecture and governance model](docs/ARCHITECTURE.md) for the conceptual boundaries.

## 3. Planned execution path

The project is being developed incrementally. The sequence below is a roadmap, not a claim that every stage is already implemented or deployed.

```mermaid
flowchart TD
    A["1 · Define the problem and project boundaries"] --> B["2 · Establish governance, permissions and approval rules"]
    B --> C["3 · Define shared records and evidence contracts"]
    C --> D["4 · Build scoped adapters and coordination workflows"]
    D --> E["5 · Test integrations in an isolated sandbox"]
    E --> F["6 · Review evidence, risks and failure modes"]
    F --> G["7 · Human-approved, limited pilot"]
    G --> H["8 · Iterate, document and consider broader adoption"]
    F -. "Findings require changes" .-> B
    E -. "Integration fails" .-> D
```

Current work is strongest in the architecture, governance documentation, and shared-record contract. Adapter integration, sandbox validation, and any broader pilot must be treated as separate milestones with their own evidence and approvals.

See [Execution roadmap](docs/EXECUTION_ROADMAP.md) for stage descriptions and current maturity.

## 4. Interface concepts

The Figma atlas contains five conceptual 1440×900 views. They communicate the intended operating model and possible control-plane experience; they are **design proposals**, not screenshots of a deployed product and not proof that the represented controls are already implemented.

See [Figma design concepts](docs/DESIGN_CONCEPTS.md).

## 5. Current technical foundation

The public snapshot includes:

- A documented federated architecture and governance model.
- Shared-record contract v0.1.0 using JSON Schema Draft 2020-12.
- Seven schemas: a common envelope and six record types.
- Seven synthetic example records.
- A reproducible Python validator and a recorded validation report.
- Versioning, provenance, security, and change-control boundaries.

The contract describes project profiles, tasks, agent capabilities, MCP server metadata, artifact manifests, and evidence. It is an initial interoperability foundation, not a complete runtime.

Start with the [contract overview](contracts/v0.1.0/README.md) and [validation notes](docs/VALIDATION.md).

## 6. Maturity, limitations, and transparency

AG-S is an early-stage research and engineering project. This public edition is documentation- and contract-focused. It is not a hosted platform, production agent runtime, or generally available coordination service. The Figma pages are conceptual. A design mockup must not be interpreted as proof of a working feature.

There are no verified third-party adopters, downstream dependency counts, or package-download metrics claimed in this snapshot. Recorded contract tests validate the included schemas and examples only; they do not prove production security, end-to-end integrations, or real-world adoption.

This is a curated public snapshot, not a mirror of the complete working repository. Private operational logs, machine-specific configuration, credentials, internal project data, and private chat-derived notes have been excluded. See [snapshot provenance](docs/SOURCE_SNAPSHOT.md).

## 7. License status

**No license has been selected yet.** Public visibility does not itself grant permission to reuse, modify, or redistribute this material. See [license status](LICENSE_STATUS.md). Until a rights holder selects and adds an appropriate license, this preview must not be described as OSI-licensed open source.

## Navigation

- [Execution roadmap](docs/EXECUTION_ROADMAP.md)
- [Figma design concepts](docs/DESIGN_CONCEPTS.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Governance and security](docs/GOVERNANCE.md)
- [Current status](docs/STATUS.md)
- [Shared-record contract v0.1.0](contracts/v0.1.0/README.md)
- [Validation evidence](docs/VALIDATION.md)
- [Contribution guide](CONTRIBUTING.md)
