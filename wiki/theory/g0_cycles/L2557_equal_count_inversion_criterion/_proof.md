---
name: theory/g0_cycles/L2557_equal_count_inversion_criterion/_proof
desc: "Equal-count inversions are mixed-sign arc-count fibres and require an interior count ratio."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2557_equal_count_inversion_criterion/_proof

***

Write S_i(d)=a_i+...+a_(i+d-1), indices modulo K, and
Delta_i(d)=x_(i+d)-x_i. A primitive source has nonzero Delta_i(d) for
0<d<K. Define an equal-count inversion as two length-k arcs of equal
exponent sum whose source and endpoint orders are opposite.

### Fibre criterion: proved

There are no equal-count inversions at any proper length if and only if,
for every lag d, the sign of Delta_i(d) is constant on each nonempty
fibre of S_i(d).

Proof. Compare roots i and i+d and endpoints i+k and i+d+k. The two
length-k arcs have equal sum precisely when

    S_i(d) = S_(i+k)(d),

by subtraction of the four cumulative prefix sums. Their orders reverse
precisely when Delta_i(d) and Delta_(i+k)(d) have opposite signs.
Varying i,k gives both directions. This reduces the exact test from
cubic to quadratic work in K; it is an algorithmic characterization,
not an integer-cycle exclusion.

### Interior-count restriction: proved

For a positive mx+b cycle with b>0, put R=2^A/m^K>1. For a proper
arc of length d and exponent sum s,

    x_(i+d)/x_i = (m^d/2^s)*P_i,
    P_i = product over the arc of (1+b/(m*x_t)),
    1 < P_i < R.

Every factor is greater than one; the proper complementary arc is
nonempty, which proves the strict upper bound. If a count fibre has
both displacement signs, then necessarily

    1 < 2^s/m^d < R.                              (IC)

Otherwise every arc in the fibre increases, or every one decreases.
This proves (IC) without estimates or floating-point logarithms.

For m=3, call (K,A) an upper record pair when R is at most every
ratio 2^s/3^d>1 with 0<d<K. Then (IC) has no solution. **Every positive
word with those counts has no equal-count inversion.** The property
places no restriction whatsoever on the arrangements of its exponents.
Exact upper record pairs with 2<=K<=60 are

    (3,5), (5,8), (17,27), (29,46), (41,65).

This includes the difficult close-approximation regime, rather than
reducing it to balanced or rotation words. The held period-seventeen
offset-five nonrotation cycles are examples in one such unrestricted
cell. For b<0 and positive phases, or the negative conjugate with b>0,
the analogous factor interval is R<P_i<1; the native minus and negative
controls are not excluded by this argument. The multiplier-five controls
likewise survive their own count condition.
