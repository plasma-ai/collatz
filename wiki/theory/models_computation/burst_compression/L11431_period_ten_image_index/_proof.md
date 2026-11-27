---
name: theory/models_computation/burst_compression/L11431_period_ten_image_index/_proof
title: "The period-ten differentiated congruence"
desc: "An exact left null vector modulo eleven gives the permanent restriction; integral polynomial certificates attain it."
tags: []
sources: []
created: 2026-10-29T07:40:00Z
updated: 2026-10-29T07:40:00Z
---

# The period-ten differentiated congruence

***

Use the fixed word and coordinates of [the statement](_index.md).
Modulo eleven, $q=8/9=7$. Direct evaluation gives

$$\ell=(10,8,3,1,0,10,8,3,1),\qquad
\ell A(7)=0,\qquad \ell A'(7)=f.$$

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evaluated_images/evidence/_index|exact checker]] reconstructs every exponent
from that fixed word and verifies these two finite identities.
Differentiating $A(Y)R(Y)=0$ gives
$A'R+AR'=0$. Evaluation at seven and left multiplication by $\ell$
therefore gives $fR(7)=0$. Multiplication by $9^L$ is invertible modulo
eleven. Hence every member of every $J_L$ obeys $f r=0$.

The checker verifies a basis of the full rational kernel with four
integer rows. Each row satisfies the original equations, its maximal-minor
gcd is one, and the original matrix has rank nine. Thus the row lattice
is the full primitive kernel $\Lambda$. On the displayed residue basis,
$f$ has values $(8,2,2,0)$, so it maps $\Lambda$ onto $\mathbb F_{11}$.

The retained file unit_p10_9_120_6_witness.json contains four integral
polynomial preimages of degree at most 120. Every coefficient of $AR$
vanishes, and their evaluations with the full factor $9^{120}$ are
the retained image vectors. The gcd of all four-by-four minors of
these images is eleven. For a full-rank row lattice, Smith normal form
identifies that gcd with its index in the primitive saturation. Their
rational span is the kernel of $A(q)$, and their index in $\Lambda$
is therefore eleven. Their lattice lies in $J_{120}$, which lies in the
index-eleven kernel of $f$. The two inclusions must be equalities.

[[theory/models_computation/burst_compression/L11430_eventual_odd_image/_index|The nested-image result]] applies:
$\epsilon_{156}=0$ and $\epsilon_{157}=1$, so the required strict
curvature holds at this terminal start. It now gives equality at
every degree at least 120.

The certificate does not claim a shortest odd vector. The retained odd
image supplies an upper bound only, and the obstruction is to integral
surjectivity, not to paid parity. This finite formal window supplies no
ordinary divergent orbit and discriminates neither affine sign.
