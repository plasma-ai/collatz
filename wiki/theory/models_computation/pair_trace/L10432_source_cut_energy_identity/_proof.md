---
name: theory/models_computation/pair_trace/L10432_source_cut_energy_identity/_proof
desc: "A fixed original-source cut has an exact quadratic recurrence, with positive fresh-child leakage and a summable fair upper bound."
tags: []
sources: []
created: 2026-10-28T15:30:00Z
updated: 2026-10-28T15:30:00Z
---

# theory/models_computation/pair_trace/L10432_source_cut_energy_identity/_proof

***

The canonical parent of a depth-(n+2) source m' is

    parent_n(m')=2+3*(((m'-2)/3) mod 2^n) <= m'.

Its four child sources are parent_n(m')+j*3*2^n, j=0,1,2,3,
with their actual suffixes and biased weights. Thus every child
m'<=M has its parent in the cut. The difference nu is positive and
consists exactly of the children with parent<=M<m'. It is not zero.
The full biased packet's cross energy equals E_(n+2)^[M]+L_n^[M].
Subtract the corresponding fair packet energy, which equals
kappa^4 E_n^[M]+g_n^[M]. By L10430's row definition the difference
is R_n^[M]+(1-kappa^4)E_n^[M]. Rearrangement proves the exact identity.

Positive carry and stochastic domination by Bcal^2 work for a
subprobability as well as a probability. Below 1/4 both ideal CDFs
equal their input CDFs at 4t divided by 4, so their cross energy is
preserved. Above 1/4 their product is at most mu_n^[M]((0,1))<=1.
This gives g<=(15/2)kappa^(2n+4). The actual g may be negative.

A leaked child has j>=1; hence m'>=3*2^n, theta>=m', and its
depth-(n+2) phase is at least 1/4. Since its mass and the full mass
are at most one, the same upper-strip integral proves
0<=L<=(15/2)kappa^(2n+4) at every depth, not merely eventually.

All pair kernels P(t,u) are nonnegative. Keeping just the diagonal
for m gives (9/2)h_n(m)^2-(kappa^n mu_n(m))^2/2, which is at least
the stated lower bound. This explicitly retains the terminal mass.
Source restriction is only in the first copy; the second copy and
all four-suffix negative companions in R are complete.

## Verification

Author-recorded; no independent verification. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/evidence/_index|The exact evidence record]] gives the checked clauses and finite domains. Computation does not prove the universal supplier.
