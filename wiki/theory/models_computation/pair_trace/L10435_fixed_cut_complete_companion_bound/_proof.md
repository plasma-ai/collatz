---
name: theory/models_computation/pair_trace/L10435_fixed_cut_complete_companion_bound/_proof
desc: "The fixed original cut 47 has an explicit all-horizon signed-debt bound with the entire growing companion law."
tags: []
sources: []
created: 2026-10-28T15:30:00Z
updated: 2026-10-28T15:30:00Z
---

# theory/models_computation/pair_trace/L10435_fixed_cut_complete_companion_bound/_proof

***

Put a=(3/2)^(1/4). For any positive theta,eta,
max(theta,eta)^(-2)<=theta^(-3/4)eta^(-5/4).
Every companion satisfies theta_n(l)>=l and w_n(l)<=a^n. Since
sum_(l>=1)l^(-5/4)<=1+integral_1^infinity t^(-5/4)dt=5,
the exact mixed pair identity, with its nonpositive terminal term, gives

    E_n^[M] <= (45/2)a^n sum_(m<=M, m=2 mod3)lambda_n(m)/x_n(m)^(3/4).

Including first-copy sources not yet born can only increase this bound.
The companion multiplicities are counted by their distinct original
integers; coincident phases do not reduce the sum.

The exact finite trajectories of 2,5,...,47 all reach {1,2} by time 68.
Their (source, x_68, o_68) data are

    (2,2,34), (5,1,33), (8,2,33), (11,1,33),
    (14,1,33), (17,2,33), (20,1,32), (23,2,33),
    (26,1,32), (29,2,33), (32,2,32), (35,1,32),
    (38,2,33), (41,2,40), (44,1,32), (47,1,39).

The evidence recomputes all sixteen ordinary trajectories and both
phases of their two-cycle. For n>=68, x_(n+2)=x_n and
lambda_(n+2)=(3/4)lambda_n. Define the rational envelope

    C_n=(45/2)(9/8)^n sum_(m=2,5,...,47)lambda_n(m).

Since a<9/8 and x_n>=1, E_n^[47]<=C_n for all n. The tail obeys
C_(n+2)=(243/256)C_n. Also the fair packet energy and the input
absorption payment are nonnegative, so
(R_n^[47])_+<=E_(n+2)^[47]+L_n^[47]. Thus

    sum_(n>=0)(R_n^[47])_+
      <=sum_(j=2)^67 C_j+(C_68+C_69)/(1-243/256)
        +(15/2)rho^4/(1-rho^2) <4730649,
    rho=487/500>kappa.

The strict final rational comparison is recomputed by the evidence.
For an elementary radical bound, 2^(-1/4)<841/1000 and
3^(1/4)<13161/10000 imply kappa<487/500 by multiplication;
both root comparisons follow by fourth powers.

Only the sixteen specified first-copy orbits are followed beyond
terminal depth 16. The displayed analytic kernel estimate handles
every companion at every later horizon. This proves an all-horizon
consistency case, not convergence of arbitrary positive sources.

## Verification

Author-recorded; no independent verification. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/evidence/_index|The exact evidence record]] gives the checked clauses and finite domains. Computation does not prove the universal supplier.
