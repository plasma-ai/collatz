---
name: theory/models_computation/moving_height_blocks/L12661_native_isotropic_fourth_moment/_refutation
desc: |
  L12661: Author argument at its exact native and conditional scope.
tags: []
sources: []
created: 2026-10-29T13:10:00Z
updated: 2026-12-04T04:12:38Z
---

# theory/models_computation/moving_height_blocks/L12661_native_isotropic_fourth_moment/_refutation

***

At h16,k'=12,N=455 the exact coefficient is tau=86659/21181824.
The complete actual fields satisfy

    ||K^2 f_p||^2/[tau||f_p||^2]>1.31958,
    ||K^2 f_Y||^2/[tau||f_Y||^2]>1.33514.

The native counterexample and the outward norm argument below
include every admitted source and zero on all other words.
The checker reconstructs this full finite domain. If E is the L1
capacity enclosure error, each centered norm changes by at most E
because centering and K are L2 contractions. Exact integer square-root
bounds and this error yield the strict inequalities above.

The exact checker forms upper capacities g_bar with an L1 error E.
Orthogonal centering and K are L2 contractions, so each centered norm
changes by at most E. If S_0=N sum g_bar^2-(sum g_bar)^2 and
S_2=N sum(D^2 g_bar)^2-(sum D^2 g_bar)^2, integer root bounds give a
lower ratio from

    lower=max(0,floor(sqrt(S_2))/d^2-E ceil(sqrt(N))),
    upper=ceil(sqrt(S_0))+E ceil(sqrt(N)),
    lower^2/(tau upper^2).

The implementation uses a possibly one-unit looser upper root bound.
The resulting exact fractions exceed the displayed numbers. No
floating-point comparison warrants the refutation.

The coefficient tau is the mean of eigenvalue fourth powers on the
mean-zero space, not its maximum. No premise permits substituting it
for the actual weighted native spectrum. This refutation does not
apply to a conjecture restricted to h>=71, a larger coefficient, or
the paid norm expression of L12657.

**Verification record.** Author-recorded argument and exact finite checks; no independent review. This page holds the complete argument. [[research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/spectral_limits|The spectral limits page]] keeps the benchmark (ISO), the definition of the unnormalized adjacency D, and the qualifications.
