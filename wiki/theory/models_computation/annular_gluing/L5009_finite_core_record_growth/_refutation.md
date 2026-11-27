---
name: theory/models_computation/annular_gluing/L5009_finite_core_record_growth/_refutation
title: "Integer refutation of the rate-three growth assertion"
desc: "Complete horizons at two actual odd integers violate G3 while preserving the distinct endpoint rank drop."
tags: []
sources: []
created: 2026-10-26T13:15:00Z
updated: 2026-10-26T13:15:00Z
---

# Integer refutation of the rate-three growth assertion

The definitions in
[[theory/models_computation/L5142_finite_core_window_counterexample/_index|L5142's integer certificate]]
agree with L5009 at c=8: lambda=10 Lambda_8 and x=10X_8.
The condition x>0 is therefore exactly its positive-defect hypothesis.
The endpoint maximum in that certificate uses its entire own horizon,
including the valuation that exits it.

For m=16408062403, the certificate proves x=43, T=172 and
min_(0<=t<=T) S^t m=20132507>=33. It also proves

    mu_T-mu_0=526>516=3T.

Thus both hypotheses hold at one ordinary positive odd integer and
the asserted conclusion fails. A second retained start 10383226991
gives x=45, T=169 and gain 519>507=3T.

The complete trajectories, horizon exits and maxima are retained with
L5142, whose proof and exact inputs provide the warrant at author tier 0.
The local evidence entry point runs those certificates. No independent
review or stronger standing is inferred from this reconciliation.

Both examples still have a strict endpoint rank drop. Hence they
refute the rate-three supplier, not L5008's distinct rank-descent
assertion. The implication in conditional_bound.md remains a valid
conditional calculation with a false antecedent; it establishes no
unconditional logarithmic hitting-time or global cost bound.
