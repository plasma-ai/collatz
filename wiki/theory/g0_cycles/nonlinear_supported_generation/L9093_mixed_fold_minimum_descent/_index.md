---
name: theory/g0_cycles/nonlinear_supported_generation/L9093_mixed_fold_minimum_descent
desc: "A common 5/7 fold of two explicit block families lowers the minimum of an ordinary cycle at the exact seven gate."
tags: []
sources: []
id: L9093
statement: |
  Let a nontrivial positive ordinary unit-3 cycle have a cyclic exponent
  word tiled by A_b=(2,b), b>=1, and B_b=(3,1,1,2,b), b>=2. Replace these
  by A_b'=(1,b+1) and B_b'=(1,1,2,4,b-1). If one tile boundary is divisible
  by 7, the replacement is a nontrivial positive ordinary cycle with strictly
  smaller minimum and strictly larger maximum. All tile boundaries then are
  divisible by 7. For the full word carry C and conductor D=2^A-3^K, the
  boundary condition is v_7(C)>=v_7(D)+1. It is automatic if 7 does not divide D,
  in particular if K is odd. For even K, 7 divides D exactly when
  A=K/2 modulo 3. Prime support containment is an additional condition.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T05:20:00Z
updated: 2026-10-28T05:28:46Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9093_mixed_fold_minimum_descent

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9093_mixed_fold_minimum_descent/_proof|_proof]]: Proof and exact scope of L9093.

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
