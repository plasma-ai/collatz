---
name: theory/models_computation/annular_gluing/L9309_mixed_real_window_reduction
title: "Positive-real windows forced by an infinite mixed orbit"
desc: "An infinite native 12/1122 path forces one positive real power orbit into explicit closed windows; the unrestricted positive-digit formulation is false."
tags: []
sources: []
id: L9309
statement: "Suppose a positive odd integer p>1 has an infinite native odd 3n+1 valuation word in {f=(1,2),g=(1,1,2,2)}. Encode f as 0 and g as 10 in an infinite digit sequence epsilon with no adjacent ones, and put z_0=27(p+5)/4, q=8/9, xi=z_0-sum_(j>=0) epsilon_j*q^j. Then xi>0. For every integer t>=0, the fractional part of (xi/512)(9/8)^t lies in S3={0} union [2/17,10/81] union [15/17,8/9] union [152/153,1], with 0 and 1 identified on the circle. Consequently absence of a positive-real survivor in S3 excludes every such infinite native mixed orbit."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T14:00:00Z
updated: 2026-10-28T14:27:56Z
---

# Positive-real windows forced by an infinite mixed orbit

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9309_mixed_real_window_reduction/_proof|_proof]]: Complete author-recorded argument at the exact scope of the owning statement.

[[theory/models_computation/annular_gluing/L9309_mixed_real_window_reduction/evidence/_index|evidence/]]: Deterministic exact checks with their finite domain and limitations stated by the shared evidence owner.

***

The [proof](_proof.md) derives the digit recursion and all three windows
from the same native original. The positive-real exclusion itself is
[[theory/models_computation/annular_gluing/L9310_mixed_positive_survivor_exclusion/_index|open]]. Its proof
would give qualitative mixed termination, not the quantitative MC2 bound
without a further rate estimate.

The [[research/models_computation/annular_gluing/coupled_payment/real_windows|window analysis]] gives an exact finite-period
recurrence, its source-minimum formulation and failed boundary inductions.
No independently selected real projection is multiplied into a source count.

## Roadmap

The conditional reduction is complete. Prove positive-real exclusion or
a quantitative source-sensitive escape estimate; a finite survivor family
or the zero configuration does not decide that question.


## Standing and verification

Author-recorded, tier 0. No independent review or Lean warrant. From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L9309_mixed_real_window_reduction/evidence/main.py
```

The [[research/models_computation/annular_gluing/coupled_payment/evidence/_index|evidence specification]] states the exact
finite coverage. Tests of a supplier do not prove its uniform version.
