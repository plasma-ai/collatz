---
name: theory/g0_cycles/nonlinear_supported_generation/L9092_full_reciprocal_obstruction
desc: "No complete reciprocal state set of a primitive unit-offset cycle of period at least three can form another unit-offset cycle."
tags: []
sources: []
id: L9092
statement: |
  Let n_0,...,n_(k-1) be the distinct positive odd states of a primitive
  ordinary cycle mn+c=2^a n_next, where m>=3 is odd and c in {-1,1},
  and k>=3. There is no P>0 such that all P/n_i are integers and a
  permutation of these k integers is an ordinary unit-offset cycle for
  any odd multiplier m'>=3 and either sign c' in {-1,1}.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T05:20:00Z
updated: 2026-10-28T05:28:46Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9092_full_reciprocal_obstruction

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9092_full_reciprocal_obstruction/_proof|_proof]]: Proof and exact scope of L9092.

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
