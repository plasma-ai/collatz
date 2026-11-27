---
name: theory/g1_tower/L3500_h1_linear_anchor_envelope/_proof
title: H1 excludes a linear anchor-value envelope — proof
desc: |
  A depth-capacity count excludes linear growth of all odd-run start values, but supplies no reciprocal summability theorem.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# H1 excludes a linear anchor-value envelope — proof

First prove the counting assertion. There are at most $\lfloor H/2^d\rfloor$
integers of exact depth $d$ below $H$; using this deliberately larger
count gives

$$
|I|\le H\sum_{d\ge D}(3d/2+1)2^{-d}
     =H(3D+5)2^{-D}.
$$

The statement concerns distinct target values; several indices may be
assigned to the same target up to the displayed capacity.

An integer orbit satisfying the hypotheses has no repeated state. A
repetition would make its tail periodic with bounded depths, while future
maximum attainers supply arbitrarily late present-dominated times. This
contradicts tending depths.

For an odd-run start $t_j$, select a future maximum attainer $s$.
An attainer is present-dominated: a strict future improvement at $s$ would
contradict its maximality for $t_j$. It is another odd-run start $t_k$.
Indeed, a later even-step point has negative discounted score relative to
$t_j$, whose depth is positive, and the score strictly decreases by five
inside any later odd run. Thus

$$
t_k-t_j\le\tfrac32 d_{t_k},\qquad k-j\le\tfrac32 d_{t_k}.
$$

Suppose eventually $y_{t_k}\le C(k+1)$; enlarge $C$ to cover all anchors.
Then $d_{t_k}\le\log_2(C(k+1))$. For $j\le J$ and large $J$, the last
inequality forces $k\le2J$: if $k>2J$, then $k-j>k/2$, exceeding
$\tfrac32\log_2(C(k+1))$ uniformly for large $k$.

Fix an integer $D\ge1$. All sufficiently late selected targets have depth
at least $D$, by H1. They are distinct positive values below $C(2J+1)$,
and each target receives at most $\lfloor3d/2\rfloor+1$ anchor indices.
The counting inequality gives

$$
J-O_D(1)\le C(2J+1)(3D+5)2^{-D}.
$$

Divide by $J$ and let $J\to\infty$. Choosing $D$ so that
$2C(3D+5)2^{-D}<1$ is a contradiction.

Finally, for run-start balances $0<a\le A_j\le b$, the nonnegative
real deposits satisfy $F_j-F_{j-1}\le b$. The finite orbit identity
$y_{t_j}=(N+F_j)/A_j$ therefore gives a linear upper envelope, which was
just excluded. This identity also follows directly by iterating
$y\mapsto3y/2$ at odd steps and $y\mapsto(y+1)/2$ at even steps.

No reciprocal summability follows from this census. Cycles fail the
hypothesis of tending present-dominated depths, and faster growing
multiplier-five values are not ruled out by a linear-envelope exclusion.
