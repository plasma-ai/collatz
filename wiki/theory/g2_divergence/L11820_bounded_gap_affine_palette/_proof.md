---
name: theory/g2_divergence/L11820_bounded_gap_affine_palette/_proof
title: "Bounded affine gaps force eventual identities \u2014 proof"
desc: "A divergent ordinary input leaves every exceptional root of a finite bounded-gap affine palette; the particular two-map palette has no divergent tracking with both gaps at most five."
tags: []
sources: []
created: 2026-10-29T15:10:00Z
updated: 2026-10-29T15:10:00Z
---

# Bounded affine gaps force eventual identities — proof

***

Let $x_t=T^t(n)\to\infty$, $y_s=T^s(m)$, and suppose there are successive
hits $y_{s_j}=f_{i_j}(x_{t_j})$ from a fixed finite rational affine palette,
with both clock increments in $\{1,\ldots,B\}$. Write
$f_i(x)=a_i x+b_i$ and $F_u(x)=A_u x+B_u$ for literal words between hits.
Every edge satisfies
$$
(A_v a_i-a_k A_u)x_{t_j}
 +(A_v b_i+B_v-a_k B_u-b_k)=0. \tag{1}
$$
Only finitely many equations occur. Each nonidentity has at most one
root. The divergent input eventually exceeds all positive roots, so all
sufficiently late edges are affine identities. Their slopes obey
$$a_k/a_i=3^{|v|_1-|u|_1}2^{|u|-|v|}.$$
This restriction is eventual under BOTH gap bounds; it does not apply to
every pointwise hit without those hypotheses.

For the palette $f(x)=(x-1)/2$, $g(x)=(2x+3)/5$ and $B=5$, enumerate
the 62 binary words of lengths one through five. For each of the
$4\cdot62^2=15376$ labelled pairs evaluate (1) in exact rational
arithmetic. When it is an identity retain the edge. Otherwise solve its
unique root, require positive integral input and output starts, and replay
every literal parity. This exhaustive reduction has no search horizon
beyond the declared finite domain.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/costed_selection/whole_source_selection/affine_returns/evidence/_index|executable enumeration]] gives exactly
twenty literal positive exceptional transitions, thirteen crossing the
two slope cosets, with largest input 46. Its complete identity list is

* $f\to f$: $u=v=1^k$, $1\le k\le5$.
* $g\to g$: $u=v=10$ or $1010$.

There are no other identities. Once exceptional inputs are passed, the
palette label is constant. In the first case the whole source tail is
odd. Its initial value plus one would be divisible by $2^L$ for every
$L$, impossible for a positive integer. In the second case the source
tail is $(10)^\infty$, whose block map $(3x+1)/4$ is contracting and
cannot diverge. Thus the specified palette cannot support the hypothesized
bounded-gap divergent tracking.

The finite exception $x=7,y=3=f(7)$ followed by
$T(x)=11,T(y)=5=g(11)$ has slope ratio $4/5$, outside the multiplicative
$2,3$ group. It refutes applying identity slope rigidity to arbitrary
pointwise edges. Longer blocks and unbounded gaps remain outside the
specific obstruction; [[theory/g2_divergence/L11818_complete_affine_return_languages/_index|the complete mixed-return constructions]]
use longer words. This result is not a general finite-palette no-go theorem.
