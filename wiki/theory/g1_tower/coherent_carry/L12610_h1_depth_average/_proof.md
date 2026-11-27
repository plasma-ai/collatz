---
name: theory/g1_tower/coherent_carry/L12610_h1_depth_average/_proof
desc: Complete pd runs supply quadratic depth reward while their entire intervening gaps have linear total length.
tags: []
sources: []
created: 2026-10-29T19:37:44Z
updated: 2026-10-29T19:37:44Z
---

# theory/g1_tower/coherent_carry/L12610_h1_depth_average/_proof

***

Write $T$ for the shortcut map. Positivity and integrality give
$d_n\le\log_2(x_n+1)$, while
$T(x)+1\le(3/2)(x+1)$. Since $3\log_2(3/2)<2$, every future envelope
is finite and attained. It obeys
$E_n=\max(3d_n,E_{n+1}-2)$, and every future maximizing position is pd.
Thus there are arbitrarily late pd times. Under $E_n\to\infty$, all
late pd times have positive depth tending to infinity.

If a pd position has an odd predecessor in the same odd run, that
predecessor is pd too: its depth is one greater, and the recurrence
gives its envelope equal to three times that greater depth. Hence the
heads of runs containing positive-depth pd times are themselves pd.
There are infinitely many such heads. Denote successive heads by
$t_j$, their depths by $d_j$, and the length of the complete intervening
word after the first run by
$a_j=t_{j+1}-t_j-d_j$.

Discard a finite prefix so the envelope at each first zero is positive.
The first future pd time after that zero is the next pd run head.
Before it, each position is non-pd, so the envelope increases by two
per step. Therefore

$$
E_{t_j+d_j}=3d_{j+1}-2a_j>0,\qquad 2a_j<3d_{j+1}.
$$

This argument would fail without the positive-envelope guard: a zero
can itself be pd when its envelope is zero.

Fix any integer $R\ge1$ and discard a further finite prefix so all
retained head depths are at least $R$. At the end of run $J$ the elapsed
time from the first retained head is at most

$$
\sum_{j=0}^Jd_j+\sum_{j=0}^{J-1}a_j
\le\frac52\sum_{j=0}^Jd_j.
$$

Run $j$ contributes exactly $d_j(d_j+1)/2$ to the depth sum. Every
intervening contribution is nonnegative. Apart from the fixed discarded
prefix, the ratio of depth sum to elapsed time is consequently at least
$(R+1)/5$. The retained elapsed time tends to infinity, so the fixed
prefix does not change the limiting lower bound. As $R$ is arbitrary,
the claimed subsequence average tends to infinity.
