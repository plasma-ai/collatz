---
name: theory/g0_cycles/nonlinear_supported_generation/L9091_fixed_root_word_rigidity
desc: "Equal-clock word conjugacy fixing -1/m with a {2,m}-unit slope is the identity."
tags: []
sources: []
id: L9091
statement: |
  Let m be an odd prime, and let v,v' be nonempty words of positive
  exponents with the same length K and exponent sum A. Define their unit-offset
  word maps F_v(x)=(m^K x+C(v))/2^A. If H(x)=lambda x+(lambda-1)/m,
  where lambda=2^r m^s>0 for integers r,s, satisfies H F_v=F_v' H,
  then v'=v and lambda=1.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T05:20:00Z
updated: 2026-10-28T05:28:46Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9091_fixed_root_word_rigidity

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9091_fixed_root_word_rigidity/_proof|_proof]]: Proof and exact scope of L9091.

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
