---
name: theory/models_computation/burst_compression/L12766_weighted_polynomial_native_certificate/_proof
title: "Weighted polynomial native-unit certificate price — proof"
desc: "Complete author-recorded argument at the stated scope."
tags: []
sources: []
created: "2026-10-30T11:40:00Z"
updated: 2026-10-30T11:58:25Z
---

# Weighted polynomial native-unit certificate price — proof

***

Use [the statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/conventions|the full conventions]].


The exponents of B are nonnegative and at most n(n+1). Indeed, for
d=k-2a the cumulative difference lies between min(0,d) and max(0,d);
combine this with floor((d-1)^2/4) for -2n<=d<=2n.

The exact normalized-matrix factorization, with imposed rows reversed, is

    A=diag_i(8^(gamma_i-m_i)) B_imposed(h/8) diag_k(8^(-w_k)).

The same factorization holds for row zero. For a nonzero V_k, D+w_k is
at least degree V_k, hence is nonnegative and clears its complete
evaluation denominator. Thus Z_k=8^(D+w_k)V_k(h/8) is integral and solves
every imposed equation. Its row-zero value is

    u(Z)=8^(D+gamma_0-m_0) U(h/8).

Since h/8 is divisible by b in Z_(b), this is a native unit when U(0)
is a native unit. Every individual a_(0,k)Z_k is integral, so its minimum
native valuation is zero, and delta_b=0. This also proves that Z is nonzero.
Because h/8>1 and w_k>=0,

    |Z_k|/h^w_k
       =8^D (8/h)^w_k |V_k(h/8)|
       <=8^D M_V (h/8)^(degree V_k-w_k)
       <=M_V h^D.

These inequalities use exact rational powers when D<0. L12758 gives
the complete-original escape. Native five retains h=25 and the original
factor 5^E; the negative direct credit prevents transferring the ternary
exclusion argument to it.

The proposed uniform bound L12767 would give leading log2 F cost
4+3 log2 9=13.509775..., below 13.892475... . The strict
comparison is equivalently the integer inequality 2^229>3^144. This is a conditional
consequence, not a proof of that bound or of source admission.
