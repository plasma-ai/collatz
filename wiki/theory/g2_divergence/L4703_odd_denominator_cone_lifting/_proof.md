---
name: theory/g2_divergence/L4703_odd_denominator_cone_lifting/_proof
title: Exact image preservation on odd rational grids
desc: Approximation only in the integral image nullspace preserves the target pair; relative interior permits odd denominator clearing without a binary precision loss.
tags: []
sources: []
created: 2026-10-27T11:58:05Z
updated: 2026-10-27T11:58:05Z
---

# Exact image preservation on odd rational grids

***

Use the data of
[[theory/g2_divergence/L4703_odd_denominator_cone_lifting/_index|L4703]].
The arithmetic hypothesis supplies q_0 in K_F tensor Z_(2) with
Phi(q_0)=w. The difference q_*-q_0 is in the real nullspace of Phi.

In any lattice basis, Phi has an integer matrix. Rational row
reduction gives a rational basis of its nullspace; clearing
denominators gives integer nullspace vectors v_1,...,v_s spanning
that real nullspace. Thus

$$q_*-q_0=\sum_{j=1}^s\theta_j v_j,\qquad\theta_j\in\mathbb R.$$

Fix any odd prime l. Choose integers m_(j,k) by nearest-integer
rounding of l^k theta_j and set

$$q_k=q_0+\sum_{j=1}^s\frac{m_{j,k}}{l^k}v_j.$$

Then Phi(q_k)=w exactly, q_k has only odd denominators in the lattice
basis, and q_k tends to q_* in span_R(F). Relative interior is open
in that span, and h(q_*)>0 is an open condition. For all sufficiently
large k, q_k therefore lies in relint(F) and h(q_k)>0.

Clear its coordinates by a positive odd common denominator d.
Because F is a cone, q=d q_k lies in K_F intersect relint(F),
h(q)>0, and Phi(q)=d w. If the nullspace has dimension zero,
q_0=q_* and this last clearing step applies directly.

If w is primitive, the content of d w is exactly d. At the fixed
integer n, division of the form d(A n+B) by this odd content loses
no binary valuation. This proves the precision assertion.

If only a preimage with a factor 2^e in its denominator is available,
the theorem can instead be applied to 2^e w after multiplying the
real preimage by 2^e. Removing primitive content then loses e bits.
This is a visible cost, not an allowable omission.

The grid prime l is unrelated to the multiplier in an orbit map.
The construction works with a 3-power grid on five-map data as well
as with a 5-power grid. A ternary separation cannot follow merely
from choosing l=3.
