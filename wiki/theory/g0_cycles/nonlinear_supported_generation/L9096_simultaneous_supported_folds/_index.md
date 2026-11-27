---
name: theory/g0_cycles/nonlinear_supported_generation/L9096_simultaneous_supported_folds
desc: "A fixed positive 42-row source pays two simultaneous folds outside all original quadratic classes, but their next state leaves support."
tags: []
sources: []
id: L9096
statement: |
  Fix the 42-row positive accelerated 3x+1 path starting at 156793,
  ending at 233, and let S be {2,3} together with all primes of its 43 states.
  Its first four exponents (2,1,2,1) admit the ordinary target path
  (111995,167993,125995,188993,141745) with exponents (1,2,1,2), all
  S-supported and coprime to 3. The four literal rho(t)=(t+1)/t rows,
  with t=3 times each nonterminal state, have the same full valuation sum
  as the source's first four rows, with dyadic charge 6 and ternary charge -4.
  Each target quadratic class lies outside the F2-span of all 42 source row
  classes. The rational rank of the augmented valuation dictionary is 44,
  while the source rank is 42. The target's next native state is 106309,
  with prime 15187 outside S and outside the source's full 71-row path to 1.
  Consequently this target path is not contained in an ordinary cycle on S.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T05:20:00Z
updated: 2026-10-28T05:28:46Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9096_simultaneous_supported_folds

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9096_simultaneous_supported_folds/_proof|_proof]]: Proof and exact scope of L9096.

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
