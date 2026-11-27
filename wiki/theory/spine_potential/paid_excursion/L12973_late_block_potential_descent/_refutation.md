---
name: theory/spine_potential/paid_excursion/L12973_late_block_potential_descent/_refutation
title: "L12973: A fixed block potential cannot descend uniformly late"
desc: "A fixed block potential cannot descend uniformly late."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# L12973: A fixed block potential cannot descend uniformly late

***

Use the native finite construction of
[[theory/spine_potential/paid_excursion/L12972_late_finite_offset_tails/_index|L12972, which places the prescribed tail after the true source-bit cutoff]],
with at least b following five blocks. Its real tail can be chosen
periodic-five after the long block, so a=64/179 at the long block and
every following five block. In the
[[theory/spine_potential/paid_excursion/L12971_locked_block_coordinates/_index|locked coordinates]],
D increases by6b over the b forward transitions. Positive affine
corrections give

    V_(j+b)/V_j > 3^(L+5(b-1))/2^(6b).

Consequently

    Psi_(j+b)-Psi_j
      > [L+5(b-1)]log_2 3-6b+6b*kappa.

For every fixed b and kappa this tends to infinity as L=h+7 grows.
Thus every proposed pair b,kappa fails. A bounded choice among forward
spans is also defeated by retaining enough following five blocks.

The complete explicit b=1,kappa=-1 witness is

    m=(2^1073-211)/179,
    word=(1^5 0)^178 (1^8 0) (1^5 0).

Its bit length is1066 and its long block starts at1068. The exponential
of the potential increase exceeds6561/4096. With t*=32/179, its actual
real witness is

    t_long=256/4833,
    t_initial=t*+(64/243)^178*(t_long-t*),
    Gamma=m+1+t_initial.

All1083 steps and the terminal offset are reconstructed exactly by the
evidence, with distinct positive states and live coefficients.

This refutation concerns a universal finite estimate with fixed constants.
It does not refute a source-dependent coefficient, an unbounded adaptive
history window, or an eventual estimate restricted to an infinite survivor.
The fixed source can satisfy V_0<2^D_j here; the different current-quotient
condition V_j<2^D_j is not assumed.
