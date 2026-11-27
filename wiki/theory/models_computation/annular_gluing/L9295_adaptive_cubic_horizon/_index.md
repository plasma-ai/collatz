---
name: theory/models_computation/annular_gluing/L9295_adaptive_cubic_horizon
title: "Original-dependent cubic horizons"
desc: "Exact upward-closed coefficient tests give a finite original-dependent horizon; they leave native crossing beyond that horizon open."
tags: []
sources: []
id: L9295
statement: "For the odd 3n+1 map and odd integer p>1, let h(p) be the exact pre-crossing/crossing threshold horizon defined below, sigma the first descent below p and tau the first coefficient 2^A_t/3^t>1. Then CCP holds at every 1<=t<=min(sigma,h(p)); if tau<=h(p), sigma=tau and the whole first excursion satisfies CCP. The finite h(p) tends to infinity with p and obeys the stated continued-fraction lower bounds."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T08:40:00Z
updated: 2026-10-28T08:54:25Z
---

# Original-dependent cubic horizons

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9295_adaptive_cubic_horizon/_proof|_proof]]: Monotonic thresholds, rational-constant comparisons, continued fractions and the surviving integer-source gap.

[[theory/models_computation/annular_gluing/L9295_adaptive_cubic_horizon/evidence/_index|evidence/]]: Exact retained checks for the stated claim, with finite coverage separated from its mathematical reduction.

***

Put K_t=floor(log2(3^t)), beta_0=0 and
beta_t=3 beta_(t-1)+2^K_(t-1). Define P*(t) as the least integer p>=3 satisfying both

    p^2(3^t-2^K_t) >= t3^t,
    2^(2K_t+2)3^t(p^3-pt) >= (3^t p+beta_t)^3.

Let M(T)=max_(1<=t<=T) P*(t), M(0)=0, and
h(p)=max{T>=0:M(T)<=p}. For the actual orbit, write
2^A_t n_t=3^t p+C_t and x_t=2^A_t/3^t. CCP means

    p^3-x_t min(p,n_t)^3 >= pt.

The first descent sigma or first crossing tau may be infinite. Every fixed
p has h(p)<4p, whereas h(p) tends to infinity as p tends to infinity.
For strictly increasing consecutive continued-fraction denominators Q_k,Q_(k+1)
of log2(3),

    p>=3Q_(k+1)(Q_k+Q_(k+1)) implies h(p)>=Q_(k+1)-1.

The repeated initial pair 1,1 gives only the trivial conclusion h>=0.
Exact evidence also proves h(p)>=p^(363/1000) on 2^30<=p<2^731;
this is a bounded-range statement, not an asymptotic exponent.

The [proof](_proof.md) includes the rational counterexample to replacing
native integer separation by positivity alone. The missing implication
is tau(p)<=h(p) for arbitrary large positive odd integers; it is not
asserted here. The [[theory/models_computation/annular_gluing/L9289_censored_cubic_price/_index|global censored price]] remains open.


## Standing and verification

Author-recorded proof and exact executable checks, tier 0. No independent review or Lean verification is claimed.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L9295_adaptive_cubic_horizon/evidence/main.py
```

The [[research/models_computation/annular_gluing/coupled_payment/evidence/_index|evidence specification]] states the exact domains, arithmetic, dependencies and limitations.

## Roadmap

The stated restricted result is complete at author standing. The [[research/models_computation/annular_gluing/coupled_payment/structured_payment|structured-payment sketch]] identifies the open extensions; they are not conclusions of this claim.
