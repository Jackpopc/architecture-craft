# Architecture Craft

> Turn system knowledge into clear, evidence-backed architecture views.

**English** · [简体中文](README.zh-CN.md) · [Skill instructions](SKILL.md) · [MIT](LICENSE)

Architecture Craft combines purpose-specific C4 views, explicit evidence status, consistent model identities, and rendered readability checks. It supports new diagrams, existing-diagram review, and focused redraws without presenting proposals as observed facts.

## When to use

- A sketch mixes system boundaries, components, and infrastructure.
- A codebase needs understandable context and container views.
- A diagram must be reviewed for semantics, consistency, and actual readability.

## Install

```sh
npx skills add Jackpopc/architecture-craft
```

Alternatively, clone this repository into a skills directory supported by your agent. The repository root is the skill folder. Discovery and invocation depend on the host; no hooks, background services, telemetry, or bundled model access are installed.

## Quick start

In a host supporting explicit skill invocation:

```text
$architecture-craft
Turn this mixed architecture sketch into clear context, container, and key runtime views.
```

Provide the minimum relevant artifacts, using synthetic or redacted data where possible. The workflow follows the user's language and the capabilities actually available in the host. Use the host's equivalent invocation if dollar-prefixed skills are unsupported.

## How it works

| Stage | Action |
|---|---|
| Frame | Define reader, question, scope, and current/proposed state. |
| Model | Extract stable elements, relationships, evidence, and unknowns. |
| View | Select the smallest useful context/container/runtime/deployment set. |
| Render | Generate editable sources, inspect actual layout, and refine. |

## Example outcome

A mixed sketch becomes linked context and container views. Internal module detail moves to the appropriate view. Missing production deployment evidence remains unknown instead of becoming an invented cluster.

```text
Purpose and scope
Stable model → selected views → editable sources
Assertions: verified / inferred / proposed / unknown
Checks: semantics + consistency + syntax + rendered readability
```

This is an illustrative synthetic outcome, not an observed customer result or a model-performance claim.

## Deliverables

| Artifact | Contents |
|---|---|
| Architecture views | Purpose-specific diagrams with titles, boundaries, and understandable notation. |
| Editable model/source | Stable identities and consistent relationships across views. |
| Review record | Evidence/assumptions, changes, and checks actually performed. |

## Method foundation

| Method | Role |
|---|---|
| C4 | Select software architecture abstraction and view depth |
| ISO/IEC/IEEE 42010 | Inform architecture-description purpose and concerns |
| arc42 | Identify relevant structure, runtime, deployment, and decision content |
| UML / ArchiMate | Use precise behavior or enterprise notation when relevant |

Layout conventions are distinguished from standards requirements. No full standard is redistributed, and no certification is claimed. See the [source guide](references/standards.md).

## Requirements and boundaries

Uses the host's available diagram tools. Rendering needs a compatible renderer; unavailable visual verification is disclosed. The optional graph helper requires Python 3 and no third-party packages; JSON Schema validation is separate.

A clear diagram does not prove a sound architecture. Deployment, trust, capacity, and availability claims require their own evidence.

C4 is notation independent; its container concept is not Docker. External actors can appear in a container view. A dependency manifest does not establish production topology. Clear diagram expression and sound architecture are evaluated separately.

## Verification and evaluation

```sh
python3 scripts/lint_model.py examples/model.json
python3 -m unittest discover -s tests -v
```

These commands check the bundled helper or synthetic fixture. They do not establish end-to-end model behavior.

[evals/cases.json](evals/cases.json) provides six synthetic trigger and behavior cases with observable acceptance criteria. Evaluate them in fresh sessions against a no-skill baseline using the same model and tools. Record actual outcomes separately from expected checks. Cross-model behavioral evaluation has not been claimed.

[Standards and attribution](references/standards.md) · [Quality rubric](references/quality.md) · [Model schema](assets/model.schema.json) · [Synthetic review](examples/review.md)

## Privacy and authorization

Share only what the task requires. Redact credentials, personal identifiers, private hosts, local absolute paths, and sensitive screenshots or logs. Keep raw traces and generated reports out of public version control. Existing task authorization is preserved; the skill does not grant permission for unrelated external actions.

All examples in this repository are synthetic. Optional Python helpers use the standard library and do not make network requests.

## Contributing

Include a minimal redacted reproduction, expected versus observed behavior, and relevant host/tool versions. For instruction changes, update both READMEs and the affected evaluation cases. Avoid adding universal rules from a single unexplained failure.

Related: [evidence-audit](https://github.com/Jackpopc/evidence-audit) · [unhappy-path](https://github.com/Jackpopc/unhappy-path).

## License and attribution

Original instructions, examples, and helper code by [Jackpopc](https://github.com/Jackpopc), licensed under [MIT](LICENSE). Referenced methods, standards, tools, and trademarks retain their respective rights. No affiliation, endorsement, or certification is implied.
