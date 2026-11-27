---
name: theory/g2_divergence/native_remainder/L9146_concave_budget_facets/_proof
title: Proof of the finite concave-budget formula
desc: Subtract the lower slope and take the least nondecreasing concave majorant; its three supporting-piece types yield the exact constraints.
tags: []
sources: []
created: 2026-10-28T10:30:00Z
updated: 2026-10-28T10:30:00Z
---

# Proof of the finite concave-budget formula

Put $g(t)=f(t)-at$ and $w_i=V_i-aU_i$. Then $g$ must be concave,
nondecreasing, start at zero, and have secant slopes at most $b-a$.
Its interval constraints are

$$
w_i-B\le g(U_i)\le w_i+B.
$$

Every such $g$ is at least zero. The endpoint terms of the formula
are precisely the requirements $w_i+B\ge0$ and
$w_i-B\le(b-a)U_i$.

Take the least concave nondecreasing majorant of the origin and the lower
constraints $w_i-B$. Equivalently, replace each lower value by its
maximum with zero, raise the last lower value to the maximum of all
lower values, take the upper concave polygonal hull, and extend it
constantly after $U_m$. This function exists and is nondecreasing.
Its positive supporting pieces have one of three forms: a chord from
the origin to a later constrained point, a chord between two constrained
points, or a horizontal extension of an earlier constrained value.
Replacing a negative lower value by zero adds only the already imposed
zero constraints.

At a middle abscissa $U_i$, a chord from the origin to $U_j$, $i<j$,
lies below $w_i+B$ exactly when

$$
B\ge\frac{U_iV_j-U_jV_i}{U_i+U_j}.
$$

A horizontal extension of the constraint at $U_i$ to $U_j$, $i<j$,
lies below the upper bound exactly when

$$
B\ge\frac{V_i-aU_i-V_j+aU_j}{2}.
$$

A chord from $U_i$ to $U_k$ at the intermediate $U_j$ requires

$$
B\ge
\frac{(U_k-U_j)V_i+(U_j-U_i)V_k-(U_k-U_i)V_j}{2(U_k-U_i)}.
$$

These conditions are necessary for every feasible $g$, by concavity and
monotonicity. They are also sufficient: they bound every supporting
piece of the least majorant by every upper constraint it meets.
The majorant's initial slope is at most $b-a$, because every lower point
lies below the line $(b-a)t$; all later slopes decrease and remain
nonnegative. Adding back $at$ gives a feasible $f$ on the whole
half-line. Taking the maximum of the necessary bounds, including zero,
therefore gives the attained least budget claimed.
