---
name: theory/spine_potential/L8937_strict_comparison_cycle_threshold
desc: "A strict half-factor comparison at depth 16 also excludes nontrivial positive cycles."
tags: []
sources: []
id: L8937
statement: |
  For the size renewal R and exterior transfer D of L8933, if D^16 h<=q h for a function h strictly positive and finite on every exterior integer, and a positive shortcut Collatz cycle disjoint from {1,2} exists, then q>=(6/7)^4=1296/2401>1/2. In particular the strict half-factor comparison for v excludes every nontrivial positive cycle.
status: proved
tier: 0
depends_on: [L8933]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T02:55:28Z
---

# theory/spine_potential/L8937_strict_comparison_cycle_threshold

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8937_strict_comparison_cycle_threshold/_proof|_proof]]: Proof of L8937: A strict half-factor comparison at depth 16 also excludes nontrivial positive cycles.

***

For the size renewal R and exterior transfer D of L8933, if D^16 h<=q h for a function h strictly positive and finite on every exterior integer, and a positive shortcut Collatz cycle disjoint from {1,2} exists, then q>=(6/7)^4=1296/2401>1/2. In particular the strict half-factor comparison for v excludes every nontrivial positive cycle.

The [complete argument](_proof.md) is author-recorded, tier 0. No independent
verification or Lean warrant is asserted.

## Verification

Read the complete argument and the
[[research/spine_potential/late_source_green/evidence/_index|evidence contract, which distinguishes exact certificates from finite probes]].
From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/evidence/main.py
```

The finite tests support the specified calculations; the analytic argument
carries every universal quantifier.

## Roadmap

No mathematical obligation remains for the stated scoped result. Its role and
limits in the unresolved no-divergence argument are recorded in the
[[research/spine_potential/late_source_green/_index|source-paid Green sketch]].
