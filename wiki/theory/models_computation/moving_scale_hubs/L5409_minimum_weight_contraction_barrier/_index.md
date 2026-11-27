---
name: theory/models_computation/moving_scale_hubs/L5409_minimum_weight_contraction_barrier
title: "A minimum power weight does not give all-scale contraction"
desc: "A minimum power weight does not give all-scale contraction."
id: L5409
statement: "For shortcut 3x+1, define F_q(A)=sum_b q^floor(log_2(mu_A(b))) Phi_A(b)^2, and O_q(A) as the energy of the transported old masses at height 2A, weighted by the minima of the whole output components. At A=183, for every 1<=q<=5/4, O_q(A)>(5/2)F_q(A)>2^(41/32)F_q(A). Moreover for each fixed q>=1, F_q(A)>=c_q A^(1+log_2 q) for all sufficiently large integer A and some c_q>0."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T17:05:24Z
updated: 2026-10-26T17:05:24Z
---

# A minimum power weight does not give all-scale contraction

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5409_minimum_weight_contraction_barrier/_proof|_proof]]: Exact argument and scope for the claim.

***

These are full-integer cohorts, not the odd-cohort weights of (P_o).
The finite obstruction applies to an all-integer-scale contraction from
its initial range. It does not refute an eventual estimate, a dyadic-only
estimate, a cumulative signed bound or a residue-dependent correction.


**Standing.** Author-recorded, tier 0. No independent whole-statement review or formal verification is claimed.

## How to verify

Read [_proof.md](_proof.md). The [[research/models_computation/moving_scale_hubs/evidence/_index|shared finite evidence]] recomputes the stated witnesses and tests; it does not prove an asymptotic estimate. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py
~~~

## Roadmap

The stated result has no remaining author-proof gap. The [[research/models_computation/moving_scale_hubs/_index|whole-target sketch]] identifies the upper estimates still needed for boundedness.
