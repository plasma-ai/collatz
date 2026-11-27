---
name: theory/g1_tower/L3493_fiber_correction_area_law/_proof
title: Exact coefficient-fiber correction and cumulative area accounting — proof
desc: |
  Complete author-recorded argument with explicit hypotheses and scope.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# Exact coefficient-fiber correction and cumulative area accounting — proof

All spaces are rational, so $\ell|_F\ne0$ supplies a rational $h\in F$ with $\ell(h)=1$ by scaling any nonzero value. Then $P_h$ stays in $K$, has zero new residual, and preserves the image. If $\ell|_F=0$, it descends to a functional on the two-dimensional image. A nonzero descended functional has a one-dimensional kernel, proving the rank-one alternative. If $\ell=0$ on $K$, the equation is redundant.

In weighted coordinates the extension matrix is $I-hu^\mathsf T$. Its induced $\ell^1$ norm is the maximum absolute column sum, exactly

$$
\max_j\left(|1-u_jh_j|+|u_j|\sum_{i\ne j}|h_i|\right)
\le1+\|u\|_\infty\|h\|_1.
$$

Restriction to $K$ cannot increase the norm. Applying the projection to any unit lift gives the asserted body inclusion. Clearing a rational corrected lift multiplies both its image and norm and must be charged with its full image content as in [[theory/g1_tower/L3491_quotient_body_certificate/_index|L3491]].

For the quadratic kernel, a pure degree release from $L$ to $L+1$ embeds the same $A_1,C,B$. Both evaluation and norm are multiplied by $3$, so its normalized image is unchanged. This gives $B_{L,M}\subset B_{L+1,M}$, but the actual lattice, certified order and $F_L$ must still be tracked.

Now retain actual coefficient lifts at vertices of a constructed image hull. At each update first apply the exact correction (or degree embedding), obtaining area $T_j>0$, and then optionally add fresh actual lifts, obtaining area $I_j\ge T_j$. Hull compression keeps specified coefficient preimages. It does not assert that every discarded preimage would be equally useful under a later correction.

Taking logarithms of the stated $S_j^2$ and summing gives

$$
\log_2\frac{S_m}{S_0}=\Delta\kappa-\frac12\Delta h
 +\frac12\sum_j\log_2\frac{I_j}{I_{j-1}}
 -2\log_2\frac{1+F_m}{1+F_0}.
$$

Insert $T_j$ in each ratio. The claimed identity follows exactly. The loss can be negative; renewal is nonnegative. Degree embedding alone has $T_j=I_{j-1}$. The root barrier remains a separate condition, checked using a valid outer body and the constructed inner area.

This law supplies no uniform bound on the cumulative loss. In the explicit block-8 construction, multiplying all 53 ambient operator bounds costs more than 135 bits, against half an order gain of $37.5$ bits. The actual action on frozen lifts nevertheless gains more than 28 bits, and renewal gains more than 33. The failed worst-case bound is not an impossibility theorem for the correction product.
