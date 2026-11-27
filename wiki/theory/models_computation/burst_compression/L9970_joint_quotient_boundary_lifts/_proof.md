---
name: theory/models_computation/burst_compression/L9970_joint_quotient_boundary_lifts/_proof
title: "Joint quotient equations and boundary directions admit charged integral lifts: proof"
desc: "Exact argument, controls, and scope of the stated proposition."
tags: []
sources: []
created: 2026-10-29T01:00:00Z
updated: 2026-10-29T01:00:00Z
---

# Joint quotient equations and boundary directions admit charged integral lifts: proof

***

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/boundary_lifts/conventions|the fixed-word conventions and complete original prices]]. The specified equations are retained literally; they may
be arbitrary integer linear functionals on the coefficient vectors.
Let $J$ be the joint response matrix and $B_*$ the chosen $m$-column
submatrix, with determinant $\delta$. Its two adjugate columns
corresponding to the last two rows give integer weights on the same
supplied $v_j$. Since $B_*\operatorname{adj}B_*=\delta I$,
the resulting rows $R_1,R_2$ have zero response to every one of the
$c$ equations and boundary constants $(\delta,0),(0,\delta)$.
Their determinant has odd constant term $\delta^2$.
[[theory/models_computation/burst_compression/L9966_integral_boundary_germ_certificate/_index|The exact boundary certificate then gives independent original pairs]].

Each cofactor is bounded by $(m-1)!B^{m-1}$. Summing the $m$ selected
input representatives gives

$$H(R_i)\le m!B^{m-1}H.$$

The sharper available bound is the actual sum of cofactor magnitudes
times the individual input heights. In either form it pays the lifts,
not only their quotient coordinates. A sufficient complete surplus is

$$
V-E\log_2 3-\log_2 5-D\log_2 9-\log_2(D+1)
-\log_2(m!)-(m-1)\log_2 B-\log_2 H.
$$

## Exact selected-module application

[[theory/models_computation/burst_compression/L9964_same_space_integral_height_repair/_index|L9964 specifies the primitive dimension-66 coefficient body V and all six equations C selecting dimension 60]].
In that fixed basis, choose the zero-based row indices

```
(3, 4, 5, 56, 57, 59, 60, 62).
```

The joint eight-by-eight minor has determinant $-1$ and maximum entry
one. Its eight input rows have coefficient height at most six.
The two adjugate combinations simplify to

$$R_1=V_5,\qquad R_2=V_3+V_4-V_5.$$

Both have degree 33; their coefficient heights are four and seven.
Their six quotient responses vanish, and their constant boundary values
are $(-1,0)$ and $(0,-1)$. For their actual degree-33 homogenizations,

$$2^{349}\,5\max_i\|r_i\|_\infty\,3^{2724}<2^{4777}.$$

Even the bound $8!\cdot6=241920$ gives surplus greater than 329,
verified by the same strict integer comparison with
$(D+1)9^D\cdot241920$ replacing the evaluated height. No basis vector
outside the selected module is substituted for either output.

Integral HNF on the boundary constants shows that both the full body and
the selected body have boundary image $\mathbb Z^2$, although their
full constant-vector ranks are seven and five. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/boundary_lifts/evidence/_index|the exact executable witnesses]] recomputes the
HNF images, all six constraints, the explicit combinations and prices.

## Expensive lifts remain expensive

For $\mathbb Z(2K,1,0)+\mathbb Z(K,0,1)$, use the last two coordinates
as boundary coordinates. Their determinant is one. A row whose last
coordinate is odd has first coordinate $K(2u+v)$, a nonzero odd multiple
of $K$, so its norm is at least $K$. The present bound correctly pays
$4K$ since the supplied representatives have height $2K$.
A unit quotient minor alone has not supplied uniformly short rows.
