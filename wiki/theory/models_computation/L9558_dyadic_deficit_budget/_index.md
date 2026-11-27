---
name: theory/models_computation/L9558_dyadic_deficit_budget
desc: "Open bounded-average hypothesis for signed dyadic rank deficits of the complete native escaping forests."
tags: []
sources: []
id: L9558
statement: |
  For the positive 3x+1 shortcut map let E_m(Y) be the maximal escaping
  images and N_m(Y)=|E_m(Y)|, extending each profile by zero after extinction.
  There exist integers b>=1,q0>=1 and real constants B,K>=0 such that,
  with delta_b(q)=max_{m>=0}(N_(m+b)(2^q)-N_m(2^(q-1)))_+,
  sum_{r=q0+1}^q delta_b(r)<=B(q-q0)+K for every integer q>=q0.
status: open
depends_on: []
created: 2026-10-28T11:10:00Z
updated: 2026-10-28T11:27:10Z
---

# theory/models_computation/L9558_dyadic_deficit_budget

[[theory/models_computation/_index|..]]

***

Open assertion. No uniform bound is proved. The [[research/record_depth_duality/escaping_images/evidence/_index|shared executable evidence]] checks its finite interfaces and witnesses; it is not independent review or an asymptotic proof.


The [[theory/models_computation/L9553_dyadic_deficit_depth/_index|conditional
depth theorem]] proves that this hypothesis would give logarithmic record
depth with coefficient $b+B$. A separate density-matched FAST supplier is
still needed to prove boundedness. No equivalence or strict weakness is claimed.

The fit $b=32$, $B=1$, $q_0=1$, $K=0$ holds at every tested
$q\le24$. It is an observation, not a uniform estimate or a committed
choice of constants. Loss-free comparison with $b=16$ already fails at
$N_{44}(4096)=33>N_{28}(2048)=28$.

The [[theory/models_computation/L9557_separable_deficit_cost/_index|linear
cost of separate component maxima]] refutes a stronger local budget. It
does not refute this signed whole-forest hypothesis.


## Roadmap


Prove or refute a uniform bound on the signed sum before taking its positive
part and time maximum. The [[research/record_depth_duality/escaping_images/dyadic_comparison|research account]]
states the exact remaining cancellation problem and its finite tests.
