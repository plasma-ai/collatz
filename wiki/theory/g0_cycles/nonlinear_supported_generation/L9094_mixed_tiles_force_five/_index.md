---
name: theory/g0_cycles/nonlinear_supported_generation/L9094_mixed_tiles_force_five
desc: "Cyclic residue arithmetic forces prime 5 in an ordinary positive unit-3 source tiled by the two fold families."
tags: []
sources: []
id: L9094
statement: |
  Every nontrivial positive ordinary unit-3 cycle whose cyclic word is
  tiled by (2,b), b>=1, and (3,1,1,2,b), b>=2, has a state divisible by 5.
  Consequently, if its tile boundaries are divisible by 7, multiplication
  of every boundary by 5/7 introduces no prime outside the original source
  support. No claim about the support of target intermediate states follows.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T05:20:00Z
updated: 2026-10-28T05:28:46Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9094_mixed_tiles_force_five

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9094_mixed_tiles_force_five/_proof|_proof]]: Proof and exact scope of L9094.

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
