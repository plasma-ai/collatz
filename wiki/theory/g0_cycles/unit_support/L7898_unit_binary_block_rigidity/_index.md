---
name: theory/g0_cycles/unit_support/L7898_unit_binary_block_rigidity
desc: |
  A repeated block forces a constant periodic boundary when the numerator spread is small; binary unit-offset families therefore only repeat or alternate.
tags: []
sources: []
id: L7898
statement: |
  In the equal-budget setting of L7897, put R=max C_u-min C_u and
  M=max(X,Y). If |q|R<M^2, any ordinary periodic concatenation containing
  two consecutive copies of one block repeats that block throughout.
  This spread inequality holds automatically when |q|=1. Hence every
  positive ordinary periodic concatenation from two distinct blocks at a
  unit offset either repeats one block or alternates the two; in the latter
  case its boundary period is two. For two blocks u,v, integral positive
  normalization of uv is equivalent to X-Y dividing q(C_u+C_v) and X+Y
  dividing q(C_u-C_v). In particular, inserting a single exponent 2 at
  either of two adjacent cuts of a positive unit-3 source cannot produce
  a nonconstant periodic concatenation of the resulting two blocks.
  Individually integral blocks are not excluded by this last assertion.
status: proved
tier: 0
depends_on: [L7897]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T03:34:50Z
---

# theory/g0_cycles/unit_support/L7898_unit_binary_block_rigidity

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7898_unit_binary_block_rigidity/_proof|_proof]]: Repeated-block defects force exact equality, with binary alternation and adjacent seed-cut consequences.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is complete
at the stated scope. No independent tier or exclusion of all block
families is claimed.

**Dependency roles.**
[[theory/g0_cycles/unit_support/L7897_equal_budget_block_graph/_index|L7897 supplies the convex interval and numerator bound]].

**How to verify.** Read the proof and run the shared evidence from the
repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7897_equal_budget_block_graph/evidence/main.py

## Roadmap

The proposition is complete at author standing. The ternary and nonunit
counterexamples in
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/block_normalization|the block-normalization analysis]]
explain why this does not exclude a global source-conditioned supplier.
