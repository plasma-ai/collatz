---
name: research/g0_cycles/integer_cycle_divisibility/residual_reduction
title: "Residual stripping and the missing integer-cycle transport"
desc: "Exact block stripping, a restricted three-block exclusion, and failures of fixed-conductor paired and adaptive residual descents."
tags: []
sources: []
created: "2026-10-24T00:00:00Z"
updated: 2026-10-24T13:00:36Z
---

# Residual stripping and the missing integer-cycle transport

***

The desired operation must preserve positive integrality of the original
unit-offset point and yield either a smaller actual cycle word or an iterable
nonzero integer residual. A first decrease is insufficient.

## Held arithmetic links

[[theory/g0_cycles/L1100_fixed_conductor_residual_transport/_index|L1100 gives the exact block and prefix residual identities]].
For a leading constant block a^L, c=2^a, original integer closure at n>1
gives the smaller nonzero integer

    R_c(V)/Delta_W = ((c-3)n-1)/c^L.

At the next different block d^L the correction is

    R_c(d^L V)=d^L R_c(V)+(c-d)3^K_V(d^L-3^L)/(d-3),

where d^L denotes L repetitions of the valuation with denominator d.
It cannot be omitted. The unit pivot c=4 recovers original divisibility;
the c=8 pivot alone may lose a factor five.

[[theory/g0_cycles/L1099_three_valuation_block_exclusion/_index|L1099 excludes the entire family 3^p 1^q 2^r]], using
integer block growth, the qualified published Rhin bound, and a complete
152,683-word remainder. This moves a restricted base case, not the uniform
reduction. Here m=p+r is unbounded; three constant-valuation blocks do
not mean m=3 or three level arcs.

## Exact failure of the attempted closure repair

Carry a target t modulo the original D through every strip. L1100 proves
that the resulting gcd obstruction is exactly the original numerator gcd,
with unit pivot 4. The relation R_8-5R_4=4 Delta makes the paired pivot
congruence dependent. Exact proportional rational lifts divide the initial
quotients by 2^A_P, but both cannot stay integral after A_P>=3 for odd
offset. Integral target lifts instead retain the missing arithmetic in t.

[[theory/g0_cycles/L1101_paired_target_strict_descent/_index|L1101 is refuted by primitive positive rational-lattice controls]]
with normalized minimum greater than 3: both canonical lifts permit
premature zero, and least nonnegative lifts also permit an increase and
a positive plateau. Their offsets exceed one, so they do not refute an
additional original-integer-only inference. The conditional final-letter
calculation makes the same normalization vanish for a hypothetical
unit-offset cycle with D>12.

[[theory/g0_cycles/L1102_adaptive_dyadic_residual_ceiling/_index|L1102 proves the exact ceiling for every adaptive dyadic pivot]].
Dropping the dyadic-pivot condition gives a smaller integer via
kn-2^M z=1, but the canonical z values form the periodic modular orbit
-2^(-M) modulo n, not a decreasing order. The supporting argument shows
that a nonidentity global affine conjugacy cannot retain two original
unit-offset branches. This obstruction concerns equality of branch maps;
it does not rule out a piecewise or genuinely new word construction.

## Post-mortem and precise replacement needed

The fixed-conductor affine stripping scheme has no constructed uniform
supplier after these tests. Refining a representative alone does not repair
the missing closure. Modulus exchange via kn-2^M z=1 is a concrete
arithmetic starting identity, but its required word transport is absent:
one must produce an actual new word or conductor, with source one and
positive integer closure, and prove a decreasing order. Naming a new
modulus or showing z<n does not establish that step.

No concrete repair within the tested scheme is in hand. The separate
far-cell complexity bound is also necessary only. A replacement should
first exhibit its exact branch/source transport on the retained controls,
including negative cycles and 5x+1 cycles, before asserting termination.
No global basin identity is constructed or assumed. The uniform near and
far exclusions, and therefore L526, remain open.
