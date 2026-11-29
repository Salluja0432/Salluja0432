# AntiGravity System (AG-S)

**A local-first project exploring coordinated work across multiple AI assistants, agents, and development tools, with human governance and traceable context.**

AG-S began during the development of an earlier software project, from a practical question:

> Could I use all these AI chatbots in one place, let them share the same relevant context, folders, and files, and stop constantly switching between them?

That question started an exploration, not an assumption that a universal interface or shared memory already existed. The work involved discovering what different clients and tools actually allow, how context and artifacts could be exchanged, which integrations were feasible, and what boundaries were needed to keep projects and consequential actions under human control.

As the exploration progressed, the idea evolved beyond simply bringing tools together. It developed into a proposed federated coordination and governance system: one that can organize context, tasks, handoffs, permissions, decisions, and evidence while each project retains authority over its own code, data, and canonical records.

## 1. What AG-S explores

AG-S investigates how multiple independent AI assistants and development tools might work together without pretending they automatically share memory, permissions, or reliable state.

Its design principles include:

- **Project sovereignty:** each project retains its own canonical repository, data, and rules.
- **Human governance:** consequential actions remain subject to explicit human approval.
- **Least privilege:** tools and agents receive only the context and capabilities required for a defined task.
- **Evidence-led completion:** status claims should be checked against acceptance criteria and traceable evidence.
- **Interoperability:** versioned records describe projects, tasks, agents, tools, artifacts, and evidence.
- **Auditable coordination:** decisions, provenance, handoffs, and limitations remain understandable to a human reviewer.

The original ambition of reducing context fragmentation remains relevant, but AG-S does not claim that every chatbot can already be controlled through one unified interface or that all clients support unrestricted shared access to local folders and files. Those capabilities depend on each host, connector, permission model, and integration.

## 2. How it is intended to work

At a high level, a human defines a task and its boundaries. AG-S identifies the authoritative project context, prepares a scoped handoff to a suitable tool or agent, and collects the resulting artifacts and evidence. A reviewer checks the result against acceptance criteria. Any consequential write, integration, deployment, or publication remains subject to the required human approval.

The architecture is federated: AG-S coordinates work; it does not replace project repositories or silently inherit credentials and permissions from connected tools.

See the [architecture and governance model](docs/ARCHITECTURE.md) for the conceptual boundaries.

## 3. Planned execution path

The project is being developed incrementally. The sequence below is a roadmap, not a claim that every stage is already implemented or deployed.

```mermaid
flowchart TD
    A["1 · Define the original use case and system boundaries"] --> B["2 · Establish governance, permissions and approval rules"]
    B --> C["3 · Define shared records and evidence contracts"]
    C --> D["4 · Build scoped adapters and coordination workflows"]
    D --> E["5 · Test integrations in an isolated environment"]
    E --> F["6 · Review evidence, risks and failure modes"]
    F --> G["7 · Human-approved, limited pilot"]
    G --> H["8 · Iterate and assess reusable public components"]
    F -. "Findings require changes" .-> B
    E -. "Integration fails" .-> D
```

Current work is strongest in architecture, governance documentation, and the shared-record contract. Adapter integration, clean-environment reproduction, broader client compatibility, and any external pilot must be treated as separate milestones with their own evidence and approvals.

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

AG-S is an early-stage research and engineering project. It originated as a personal development workflow exploration, and the integrated workflow has so far been exercised only in the author's local desktop environment. This public edition is documentation- and contract-focused. It is not a hosted platform, generally available coordination service, or production agent runtime.

The Figma pages are conceptual. A design mockup must not be interpreted as proof of a working feature. The public snapshot does not establish general compatibility across AI clients, clean-machine installation, or multi-user deployment.

There are no verified third-party adopters, downstream dependency counts, or package-download metrics claimed in this snapshot. Recorded contract tests validate the included schemas and examples only; they do not prove production security, end-to-end integrations, or real-world adoption.

This is a curated public snapshot, not a mirror of the complete working repository. Private operational logs, machine-specific configuration, credentials, internal project data, and private chat-derived notes have been excluded. See [snapshot provenance](docs/SOURCE_SNAPSHOT.md).

## 7. License

The contents of this public AG-S directory are licensed under the **Apache License 2.0**. See [LICENSE](LICENSE) and [license scope](LICENSE_STATUS.md).

This license applies to the material in this directory only. It does not license the parent profile repository, excluded private materials, external assets linked from the documentation, or third-party dependencies and trademarks.

## Navigation

- [Execution roadmap](docs/EXECUTION_ROADMAP.md)
- [Figma design concepts](docs/DESIGN_CONCEPTS.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Governance and security](docs/GOVERNANCE.md)
- [Current status](docs/STATUS.md)
- [Shared-record contract v0.1.0](contracts/v0.1.0/README.md)
- [Validation evidence](docs/VALIDATION.md)
- [Contribution guide](CONTRIBUTING.md)
