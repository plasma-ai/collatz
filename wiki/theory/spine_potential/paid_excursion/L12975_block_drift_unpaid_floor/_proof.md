---
name: theory/spine_potential/paid_excursion/L12975_block_drift_unpaid_floor/_proof
title: "L12975: Exact block drift and its unpaid source floor"
desc: "Exact block drift and its unpaid source floor."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# L12975: Exact block drift and its unpaid source floor

***

The
[[theory/spine_potential/paid_excursion/L12971_locked_block_coordinates/_index|locked block recurrence]]
gives W_(j+1)=(3^k_j*V_j+1)/2 and n_(j+1)-n_j=k_j+1.
Substitution proves the exact drift. Since k_j>=4 and V_j>=1, its
exponential is at most82/243.

The homogeneous real orbit y=W+t has multiplier3^k_j/2^(k_j+1)
on each block. As n_j=sum_(i<j)(k_i+1),

    W_j+t_(s_j)=y_0*(3/2)^n_j/3^j.

Taking logarithms proves the endpoint identity. Positivity, W_j>=1
and0<t_(s_j)<1/4 place its final correction in(-log_2(5/4),0).
Consequently Phi_j differs from log_2(y_0)-beta*j by a uniformly bounded
quantity, proving the exact lower-floor equivalence.

Keep the initial block fixed from the original prefix. The original tube
bounds Gamma between m+1 and m+5/2, so y_0=Gamma*lambda_(s_0) is bounded
above and below in terms of that same original and prefix. No later source
reset is used in the lower-floor comparison.

An infinite forced word has infinitely many zeros: an eventual all-odd
tail would multiply a positive offset by3/2 indefinitely. A source-only
floor would thus exclude it. No such floor is proved by the true local
drift. The source y_0 and the terminal correction cannot be removed
as an unpaid boundary constant.

For an odd native multiplier a, the correct lattice is W=(a-2)x+1,
which maps to aW/2 on odd steps and(W+1)/2 on even steps. Its analogous
drift is -log_2 a+log_2(1+1/(a^k V)). The native-five version therefore
uses W=3x+1 and log_2(5/2), not the native-three quantities. The local
drift provides no native-three-only arithmetic exclusion.
