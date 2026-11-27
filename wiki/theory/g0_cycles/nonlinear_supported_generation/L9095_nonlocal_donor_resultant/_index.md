---
name: theory/g0_cycles/nonlinear_supported_generation/L9095_nonlocal_donor_resultant
desc: "Exact source-prefix resultants characterize payment of folded intermediate primes and expose the local donor obstruction."
tags: []
sources: []
id: L9095
statement: |
  Let positive ordinary unit-3 source and target paths begin at 7z and
  5z for a positive integer z. Write their prefix data as (h,A_h,C_h)
  and (j,B_j,C'_j). Then
  5*3^j*2^A_h*n_h - 7*3^h*2^B_j*y_j
  = R_jh = 5*3^j*C_h - 7*3^h*C'_j.
  If gcd(y_j,15)=1, then gcd(y_j,n_h)=gcd(y_j,R_jh). Thus such a target
  state is supported on {2,3} and the primes of a fixed finite source path
  exactly when each of its primes divides some R_jh. For a folded pair
  (2,b)->(1,b+1) from boundary 7z, its middle y=(15z+1)/2 has a prime
  dividing none of 2, 3 or the three local source states. That prime must be
  paid at a nonlocal source state if the fold is source-supported.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T05:20:00Z
updated: 2026-10-28T05:28:46Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9095_nonlocal_donor_resultant

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9095_nonlocal_donor_resultant/_proof|_proof]]: Proof and exact scope of L9095.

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
