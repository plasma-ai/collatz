---
name: theory/models_computation/annular_gluing/L9298_burst_carry_packing
title: "One-original carry packing for expanding bursts"
desc: "Disjoint actual coefficient intervals bound carry for any finite number of expanding bursts; elapsed time remains unpaid."
tags: []
sources: []
id: L9298
statement: "For any finite initial sequence of complete expanding bursts 1^(ell-1),b on a positive odd integer p>1, with ell>=2, b>=2 and 2^(ell-1+b)<3^ell, its normalized carry E=C/3^T satisfies E<=(74+gamma*p)/(1-gamma), where gamma=480/2^51+2^18*257^14/2^257<2^-40. In particular E<75 for p<=2^31; if 2^20<=p<=2^31 and the body is followed only by valuations >=2 until first descent, the endpoint carry is less than 77."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T08:40:00Z
updated: 2026-10-28T08:54:25Z
---

# One-original carry packing for expanding bursts

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9298_burst_carry_packing/_proof|_proof]]: A polynomial center bound and disjoint coefficient intervals yield a horizon-independent affine carry estimate.

[[theory/models_computation/annular_gluing/L9298_burst_carry_packing/evidence/_index|evidence/]]: Exact retained checks for the stated claim, with finite coverage separated from its mathematical reduction.

***

The bound holds for arbitrary changes of burst and arbitrary finite horizon
T, all on one actual original p. It uses
[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's published all-height logarithm lower bound]]
with exponent 133/10 and H>=2, consumed at its recorded
claims-checked, proof-not-verified source standing. The [proof](_proof.md)
gives the precise specialization and coefficient-cleared constants.

At a complete burst boundary, x(n+1)<=p+(74+gamma*p)/(1-gamma)+1;
at an internal prefix an additional unit suffices. This controls affine
liability on the stated domain. It does not bound duration, height, or
reuse of coefficient intervals after a falling segment.

The burst parameter c=(3^ell-2^ell)/(3^ell-2^(ell-1+b)) is a rational
affine coefficient, not a selected comparison center or an integer orbit
source. Every actual source remains the positive odd integer transported
from p. Integral comparison centers require the separate funded-reserve
construction in L9283.


## Standing and verification

Author-recorded proof and exact executable checks, tier 0. No independent review or Lean verification is claimed.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L9298_burst_carry_packing/evidence/main.py
```

The [[research/models_computation/annular_gluing/coupled_payment/evidence/_index|evidence specification]] states the exact domains, arithmetic, dependencies and limitations.

## Roadmap

The stated restricted result is complete at author standing. The [[research/models_computation/annular_gluing/coupled_payment/structured_payment|structured-payment sketch]] identifies the open extensions; they are not conclusions of this claim.
