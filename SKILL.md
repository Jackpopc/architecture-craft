---
name: architecture-craft
description: Create, review, or refine software architecture diagrams with purpose-specific C4 views, evidence-backed elements and relationships, editable sources, and rendered quality checks.
license: MIT
---

# Architecture Craft

Make architecture understandable to its intended reader. Match the user's language and preserve the chosen format where feasible. Evaluate expression quality separately from architecture suitability.

Read [references/standards.md](references/standards.md) when selecting a method and [references/quality.md](references/quality.md) when reviewing. Load relevant sections rather than every standard.

## Establish purpose

Identify audience, the question the diagram should answer, system boundary, current versus proposed state, and source materials. Inspect supplied documents/code before asking about facts.

Choose the smallest useful view set:
- Context for actors, the system in focus, and external systems.
- Container for applications/services/data stores and communication.
- Component for responsibilities inside a selected container.
- Runtime/sequence for an important scenario.
- Deployment for instances, infrastructure, and environment mapping.

C4 container does not mean Docker container. Context and container views are often enough. A container view may include external actors/systems. Intentional cross-level or mapping views are acceptable when their meaning and boundaries are explicit.

Use UML when precise behavior/deployment notation is needed. Use ArchiMate when enterprise scope warrants it. ISO 42010 is an architecture-description standard, not a visual theme.

## Establish an evidence-backed model

Extract stable IDs, names, kinds, responsibilities, containment, and relationships. Track verified, inferred, proposed, or unknown assertions with source locators.

Do not infer deployed topology, trust boundaries, queue guarantees, availability objectives, protocols, or technology merely because they are common. A dependency file does not establish production deployment.

Keep identities consistent across views. Visual grouping is distinct from containment, deployment, and trust.

Use [assets/model.schema.json](assets/model.schema.json) for a structured model if useful. The optional helper checks selected graph invariants:
```sh
python3 scripts/lint_model.py examples/model.json
```
This does not check architecture fitness, diagram syntax, visual layout, or standards conformance.

## Select notation and render

Use the existing format when practical. Structurizr DSL can separate one model from multiple views; Mermaid suits documentation; PlantUML supports UML/C4; editable drawing formats can suit manual layout.

Check actual renderer support. Do not silently install large toolchains or replace the user's editing workflow.

Give views titles, scope, and understandable notation/legends. Label elements with purpose and applicable technology. Label relationships with intent and direction; specify relevant protocols when known.

Use semantic colors, readable typography, alignment, spacing, and restrained grouping. Reduce crossings and ambiguous endpoints. Split crowded diagrams by question before shrinking text.

Actually render and inspect when tooling is available. Check clipping, overlaps, labels, crossings, contrast, and intended display/export size. Otherwise deliver editable source and mark visual verification pending.

## Review or refine

Distinguish confirmed semantic errors, missing information, readability issues, and architecture risks needing additional constraints/evidence.

Explain why splitting, renaming, or changing an arrow improves the stated purpose. Preserve essential content. Do not redesign a system while presenting the work as diagram cleanup.

For requested design, mark proposals and summarize tradeoffs rather than describing them as extracted facts.

## Deliver and stop

Provide useful views, editable sources, rendered previews when available, a change explanation, evidence/assumptions, and actual validation. Public artifacts must omit private hosts, local paths, credentials, and identifying details.

Finish when views answer the agreed questions, inconsistencies are resolved or explicit, and available checks pass. Missing evidence or rendering remains a limitation, not invented detail.
