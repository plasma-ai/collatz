---
name: manual
desc: |
  The optional Fractal reference manual: campaign operation, commissioning,
  runtime boundaries, template design, and step-specific guidance.
tags: []
sources: []
created: 2026-09-04T23:20:50Z
updated: 2026-09-05T00:43:44Z
---

# manual

[[canon_friction|canon_friction]]: Known operating failure classes, diagnostic
limits, and reusable workarounds for template deployment, delivery, finishing,
attribution, and infrastructure outages.

[[commissioning|commissioning]]: Preparing a campaign or individual node:
authority, inputs, tool provenance, resource envelopes, deployment checks,
verification economy, and the operating policies a commission must satisfy.

[[doctrine|doctrine]]: The captain's doctrine: what kind of problem this is, how
the ship fights it, the sponsor's texts of record (the masthead letter and the
Kafka clause), and the disciplines that keep the corpus and the voyage honest.
Reusable across campaigns; no active mission or authorization is recorded here.

[[nodes/_index|nodes/]]: The node canon: the authoring rules every future
NODE.md inherits (node_authoring), the commissioning taxonomy (node_types), the
step doctrine (steps), the verifier charter (verify), the per-role charters and
step canons (area_manager, crew, scout, steward), the scout fan-out skill
(workflow), and the codex agent instructions (codex_math_instructions); the
deployable files are the templates under nodes/.

[[runbook|runbook]]: Operating at the fleet boundary: reading the population,
pausing and resuming, draining, monitoring, integrating durable work, and
closing a run without leaving operational state in the public corpus.

[[runtime|runtime]]: The boundary between reusable public work and private
campaign records: local branches, scratch, evidence, integration, publication,
and continuing research from a clean clone.

***

This manual describes the reusable Fractal integration. Begin with
[[commissioning]] to prepare a task and [[runbook]] to operate it. The
[[runtime]] guide separates private run records from durable contributions;
[[doctrine]] explains the method and its nautical vocabulary.

The [[nodes/_index|node reference]] covers role selection, authoring,
verification operation, and the individual steps. [[canon_friction]] records
reusable diagnostic lessons and known failure classes. The source of deployed
behavior is `fractal/nodes/`, not a copied prompt in this wiki.

The mathematical corpus and its neutral rules stand independently of this
manual: read the repository [guidance](../../wiki/_index.md) and
[mathematics](../../collatz/_index.md). No page here is a live commission,
order, assignment, budget, or run log.
