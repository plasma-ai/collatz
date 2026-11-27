---
name: research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/regime_split
title: Real deposits and the remaining H1 cases
desc: |
  Finite real normalization yields a regime split; critical and linear-envelope exclusions leave the general arithmetic return estimate open.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Real deposits and the remaining H1 cases

***

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/prefix_profiles/_index|paid prefix construction]]
does not require convergence of the infinite real word series. The
following split explains a separate sufficient condition and the limits
of a counting repair. All arguments are author-recorded.

At the starts of maximal odd runs, use the positive bank $N=x_0+1$,
$A_j=2^{S_j+E_j}/3^{S_j}$, $y_j=x_{S_j+E_j}+1$, and the real finite
partial sum $F_j$. If $g_{j-1}\ge1$ is the preceding even-run length,
put $\theta_j=1-2^{-g_{j-1}}\in[1/2,1)$. The finite identities give

$$
F_j-F_{j-1}=A_j\theta_j
 =\frac{\theta_j(N+F_j)}{y_j},\qquad
\frac{N+F_{j-1}}{N+F_j}=1-\frac{\theta_j}{y_j}.
$$

Since $y_j\ge2$, summing logarithms and using
$u\le-\log(1-u)\le2u$ for $0\le u\le1/2$ shows

$$
F_\infty<\infty\quad\Longleftrightarrow\quad\sum_j1/y_j<\infty.
$$

This equivalence is conditional on an actual positive integer realizer;
it does not identify the real and 2-adic infinite sums.

For a literal certificate write $V_b=\sum_kD_L(A_k)(b+F_L)^k$.
The [[theory/g1_tower/L3498_graded_source_ceiling/_index|graded ceiling]] yields

$$
(2^\kappa g/V_1)^{1/D}\le\frac{N+F_L}{1+F_L}
$$

at a nonzero bank value. If $F_L\to\infty$, a family with lower limit
of the left side strictly larger than one would contradict the fixed
bank. **[GAP]** No such family is supplied on every H1 word in this
regime. Alternatively one could force finite $F_\infty$ by an arithmetic
return estimate, but no such forcing theorem is proved here. In the
finite-real-sum regime one still needs cofinal paid bank exclusions.
The direct covering-family supplier applies to either regime.

The [[theory/g1_tower/L3499_critical_word_integer_exclusion/_index|critical depth-shift exclusion]]
settles a specified family whose single primitive truncation gains are
bounded. Its proof uses $1/4<A_j\le1$, $F_j\le j$, and distinct
positive multiples of 16, not a source-dependent value theorem.
The [[theory/g1_tower/L3500_h1_linear_anchor_envelope/_index|anchor-capacity count]]
more generally excludes an H1 realizer with a linear upper envelope
in anchor index, and therefore with balances bounded above and away
from zero. It does not cover arbitrary unbounded balance or mantissa.

Distinct deep integers alone do not give summable reciprocals. For each
$k\ge1$ list

$$
y=2^k(2j+1),\qquad 2^{2^k}\le j<2^{2^{k+1}}.
$$

All values are distinct and have exact depth $k$. The block contains
$2^k$ dyadic intervals in $j$. Each such interval contributes more
than $2^{-k-2}$ to the reciprocal sum, so each block contributes more
than $1/4$. This is a counterexample to the distinctness-and-depth
inference, not an orbit and not a refutation of a forcing theorem using
the full recurrence. The missing input is an arithmetic return or
value-growth estimate stronger than that census.

For the minus offset, positivity instead gives $N-F_j=A_jy_j>0$,
so the real partial sums are bounded by $N$ on a positive-bank orbit.
This is a separate identity, not the plus-sign logarithmic argument.
Finite multiplier-five seed-seven data establish finite costs and bank
ceilings only; no conclusion about its complete real sum or orbit
behavior is used.

The two formal calibrations in the linked construction do have finite
real sums. TM has quadratic support growth and only linear coefficient
valuation. At the shallow macroblock boundaries, with $a=\log_2(3/2)$,
the cumulative balance is
$aS-E=(7a-3)s^2/2+O(s^{3/2})$, where $7a-3>0$.
Within-block losses are $O(s)$ and there are $O(s)$ deposits per block,
so the real series converges. These formal tape facts impose no
convergence premise on an arbitrary H1 word.
