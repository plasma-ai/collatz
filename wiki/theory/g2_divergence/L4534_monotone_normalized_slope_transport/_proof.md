---
name: theory/g2_divergence/L4534_monotone_normalized_slope_transport/_proof
title: "Monotone normalized slopes — argument"
desc: "Pathwise interval feasibility, finite branching, and a nonpositive reset identity give the conditional transport."
tags: []
sources: []
created: 2026-10-27T15:55:00Z
updated: 2026-10-27T15:55:00Z
---

# Monotone normalized slopes — argument

***

Use the [statement's](_index.md) notation. All orbit values are literal
ordinary positive integers. Define at an anchor

\[
 a_j=C_j\frac{P_y(s_j)}{P_x(t_j)},\quad
 b_j=y_{s_j}-a_jx_{t_j},\quad
 \delta_j=b_j+1-a_j.
\]

Solving $-M\le\delta_j\le-\epsilon$ for $C_j$ gives exactly
the closed interval in the statement. Its lower endpoint is positive.
Under $z=x+1$, an odd branch is $z\mapsto3z/2$ and an even
branch is $z\mapsto z/2+1/2$. Consequently $H_x$ is constant
on an odd step and increases by $1/P_x(t)$ on an even step.

## Finite and infinite selection

For constant $C$, a specified clock path is feasible precisely when
the intersection of all its anchor intervals is nonempty. At a clock
state take the union over incoming paths, intersect it with the current
interval, and merge overlapping closed intervals. Each stage has only
finitely many predecessors and intervals. This computes exactly the
set of feasible constants; pairwise overlaps alone would not suffice.
Backtracking a final constant through predecessor sets containing that
same value gives a certificate on one path.

For nondecreasing $C$, let $q$ be the least reachable value at a
predecessor state. Any larger value at that state is dominated by $q$:
a future reset may increase $q$ to whatever larger value is needed.
Thus at a new state, first minimize $q$ over the predecessor states,
then take $\max(q,I_{\rm lower})$. The state is reachable exactly
when this is at most $\min(C_{\max},I_{\rm upper})$. At time
zero use the lower endpoint, provided it is at most $C_{\max}$.
Induction proves both attainability of the retained minimum and the
absence of any lost feasible path. No ordinary offset bound is needed.

The tree of feasible clock prefixes is finitely branching because
each $E_j$ is finite. Arbitrarily long feasible prefixes give an
infinite branch. In the constant case its interval intersections are
nonempty nested closed subsets of the compact time-zero interval,
and hence have a common constant. In the monotone case the greedy
values along that branch stay feasible at every finite prefix and
are bounded by $C_{\max}$. Equivalently, compactness of the
coordinate constraints produces the same infinite certificate.
This argument never changes $n$ or $m$ between horizons.

## The reset identity and the consumer

Propagate the affine relation through the actual input and output
edge while holding $C_j$ fixed. At its terminal anchor the exact
slope is $a^*=C_jP_y(s_{j+1})/P_x(t_{j+1})$. Change it to
$a_{j+1}$ and change the offset by
$-(a_{j+1}-a^*)x_{t_{j+1}}$. This preserves the actual output
value and changes the pole gap by

\[
 g_j=-(C_{j+1}-C_j)P_y(s_{j+1})H_x(t_{j+1})\le0.
\]

Thus the sum of positive reset contributions inside every output
odd run is zero. The normalized slopes are bounded, so
$\log^+ C_j=o(s_j)$. Also $s_j\ge j$, so the stated
$\log(t_j+1)=o(j)$ implies the clock condition of
[[theory/g2_divergence/L4512_negative_pole_strip_transport/_index|L4512]].
Its negative-strip theorem now gives output divergence and eventual
bounded odd runs. Alternatively its finite-completion hypothesis
removes the additional input-clock condition.

For clarity, the cycle exclusion uses ordinary integrality. A
nondivergent positive integer output is eventually periodic, with
cycle multiplier less than one. A divergent ordinary input has
distinct values and
$x_t/P_x(t)\le n\exp(H_t/3)=O_n((t+1)^{1/3})$.
The exact identity

\[
 y_{s_j}+1=C_jP_y(s_j)H_x(t_j)+\delta_j
\]

would then contradict positivity if the output cycled. Bounded odd
runs follow from the nonnegative shifted input deposits and $g_j\le0$.
This is the positive ternary part of the argument. On the signed
cycle $5,7,10$ the multiplier is $9/8$, and both signed ternary
and positive quinary odd branches have shifted deposit $-1$.
The consumer does not establish their exclusion.
