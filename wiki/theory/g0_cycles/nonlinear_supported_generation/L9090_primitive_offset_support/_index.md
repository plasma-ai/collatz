---
name: theory/g0_cycles/nonlinear_supported_generation/L9090_primitive_offset_support
desc: "Support containment after primitive offset clearing forbids a strict decrease of a dividing reduced denominator."
tags: []
sources: []
id: L9090
statement: |
  Let two positive rational unit-offset m cycles, for the same odd
  prime m, have common reduced denominators d and d', with d' dividing d.
  Clear the first cycle to integer states z_i=d x_i and clear the second
  at the same offset d to states t_j=d y_j. If every prime dividing a
  target state lies in {2,m} or divides a source state, then d'=d.
  This necessary condition does not assert support containment when d'=d.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T05:20:00Z
updated: 2026-10-28T05:28:46Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9090_primitive_offset_support

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9090_primitive_offset_support/_proof|_proof]]: Proof and exact scope of L9090.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
the stated proposition at author standing. No independent verification or
solution of L526 is asserted.

The [[research/g0_cycles/nonlinear_supported_generation/_index|source-conditioned descent sketch]]
states this result's role and the missing cyclic selection hypotheses.

## How to verify

Read the proof. From the repository root, replay the finite witnesses and
controls with:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/evidence/main.py

The [[research/g0_cycles/nonlinear_supported_generation/evidence/_index|evidence account]]
states the checked domains. Finite replay does not replace the universal
argument or confer an independent tier.

## Roadmap

The proposition is closed at author standing. Its role toward L526 remains
limited by the coverage, support and ordinary closure gaps in the linked
research sketch.
