---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/spine_contours/coverage/comparison
title: "The exact five/thirty contour price"
desc: "An explicit joined family has peak core (81U+1)/2 along its supplied path, with its original ternary guard still required."
tags: []
sources: []
created: 2026-10-28T04:07:56Z
updated: 2026-10-28T04:07:56Z
---

# The exact five/thirty contour price

***

Consider the literal family

$$n=26379591+1377495072k,\qquad m=20562591+1073741824k,\qquad k\geq0.$$

It has $T^{30}m=T^5n$, $m<n$, and original core
$U=(n+1)/8=3297449+4\cdot3^{16}k$. The exact peak core on these two
supplied paths is

$$K=(81U+1)/2,$$

attained at $T^{29}m=(81U-1)/2$. The centered value there is prime to
two and three for every $k$, so its full core is exactly $K$.

For all other path positions, write the literal value as $x_0+sk$.
The coefficient $s$ is even before each required step, preserving that
step's parity for all $k$. Divide $x_0+1$ and $s$ by their common powers
of two and three; their resulting affine function bounds the actual core
from above. At all 37 positions, its constant and slope are at most
133546685 and 6973568802 respectively, equal to the displayed peak's
coefficients. The retained exact coefficient calculation proves this
uniformly in $k$, without assuming intermediate normalizations are
constant in $k$.

The threshold $81U/2$ omits a half-unit and is not the maximum. This
comparison is one guarded upper path, not an optimum or coverage result.
The full original congruence remains necessary; occurrence at an arbitrary
H2 minimum is not supplied. The native signed and quinary maps have
different literal words and are not covered by the asserted join.
