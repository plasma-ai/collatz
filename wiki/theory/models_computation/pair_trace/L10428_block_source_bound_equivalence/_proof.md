---
name: theory/models_computation/pair_trace/L10428_block_source_bound_equivalence/_proof
desc: "The complete block forcing, source current and positive source sum have equivalent boundedness; fresh mass is summable."
tags: []
sources: []
created: 2026-10-28T15:30:00Z
updated: 2026-10-28T15:30:00Z
---

# theory/models_computation/pair_trace/L10428_block_source_bound_equivalence/_proof

***

The positive primitive N has kernel K=-L', with L(1)=0 and
0<=L(t)<=1/t. For positive measures alpha,beta,
N(alpha-beta)<=integral L d alpha. Apply this to
alpha=J_p^2 mu_n=mu_(n+2), beta=J^2 mu_n, where mu_n=sigma_n^p.
The exact phase t=theta/(3*2^n) and
kappa^n mu_n(m)=lambda_n(m)^(1/4)/2^n imply B_n<=3S_(n+2).
The two-step recurrence and summable error in L10422 show that
bounded B bounds Q on both parity subsequences. Its comparison
0<=3S-Q->0 gives the remaining equivalences. Each B is a term of
its nonnegative discounted convolution, and bounded B gives the
geometric upper bound sup B/(1-kappa^2).

Each source at depth n has precisely one unchanged source child
and one fresh source m+3*2^n. The fresh sources have theta>=m>=3*2^n.
The exact total weight sum_{M_(n+1)}lambda^(1/4)=(2*kappa)^(n+1)
gives Fr_(n+1)<=(2/3)kappa^(n+1). Summing the old-source increments
for each source from its own birth proves the telescope. Its source
domain is M_n, never all integers without a birth cutoff.

One further exact bit relation clarifies a failed repair. If
m=r+2^n u, 0<=r<2^n, affine composition gives
x_n(m)=T^n(r)+3^o u, hence its next parity is that of T^n(r)
XOR the parity of u. The sources with u>=1 have total h-mass at
most kappa^n, since theta>=m>=2^n. A bounded alteration of the drift
only on this class has a summable cost; this does not supply a sign
for the remaining old-source drift.

These are equivalences of unpaid estimates, not proofs of their
truth. Bounded S gives a uniform polynomial excursion bound through
L10427. Its converse from L529 and any strict strength comparison
are unknown. No converse to the different marked variation L7799
follows from this result.

## Verification

Author-recorded; no independent verification. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/evidence/_index|The exact evidence record]] gives the checked clauses and finite domains. Computation does not prove the universal supplier.
