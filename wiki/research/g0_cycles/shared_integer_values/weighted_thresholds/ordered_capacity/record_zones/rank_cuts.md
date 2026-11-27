---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/record_zones/rank_cuts
desc: Exact global rank cuts give a positive connected-cycle identity, but their monotone odd-gap bounds also admit explicit noninteger unit cycles.
tags: []
sources: []
created: 2026-10-28T06:45:00Z
updated: 2026-10-28T06:45:00Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/record_zones/rank_cuts

***

Let one connected directed cycle have distinct real values $y_i$ and ranks
$k_i\in\{0,\ldots,K-1\}$. Write the sorted values as $v_0<\cdots<v_{K-1}$.
For each proper rank cut define

$$
c_j=\sum_{i:k_i\le j}(k_{i-1}-k_i),\qquad
A=\sum_i k_i(y_i-y_{i+1}).
$$

The predecessors of the lowest $j+1$ vertices form a different set of
$j+1$ vertices: equality would make a nonempty proper subset invariant under
one connected cyclic permutation. The lowest $j+1$ ranks uniquely minimize
the sum among sets of that size. Therefore $c_j\ge1$. Summation by parts
in rank order gives the exact identity

$$
A=\sum_{j=0}^{K-2}c_j(v_{j+1}-v_j)>0.
$$

If the literal rows are $2^{e_i}y_{i+1}=my_i+c$, the unit-sensitive form is

$$
mA=\sum_i k_i(2^{e_i}-m)y_{i+1}-c\sum_i k_i.
$$

Both incidences of every actual value are retained. For odd integer vertices,
$v_{j+1}-v_j\ge2$, hence $A\ge2\sum_jc_j$. More generally replace each
rank by a nondecreasing function $w(k_i)$. The predecessor subset has weight
sum at least that of the lowest ranks, so every cut coefficient is
nonnegative. Consequently every rational source whose successive sorted
gaps are at least two satisfies every lower bound of this monotone-weight
family as well.

This is an exact limitation of the proposed strictness test. The retained
`pack4` and `pack5` rational unit words have minimum gaps greater than 99
and 120 respectively. The offset-five integer cycle through 187 has 17 odd
vertices and rank area 27192, against integer lower bound 370. Dividing its
values by five gives a noninteger literal-unit rational cycle with

$$
A={27192\over5}>370,\qquad
\min_j(v_{j+1}-v_j)={56\over5}>2.
$$

It therefore passes the entire monotone rank-gap family, not merely one
sampled rank vector. This does not classify weights with different sign or
order dependence, or nonlinear source-conditioned cut functionals.

The ten literal controls have area/lower-bound pairs
$(0,0)$ for trivial $+1$; $(2,2)$ and $(242,48)$ for $3x-1$ through 5
and 17; $(90,6)$ and $(42,6)$ for $5x+1$ through 13 and 17;
$(42,6),(22,6),(27192,370),(16716,294)$ for offset five through
19,23,187,347; and $(1742,60)$ for offset 59 through 217. The row identity
uses the actual multiplier and sign on each; it excludes none of them.

## Least-residue scalar projection

For a full-height joint class let $r_i$ be its least nonnegative residue and
let $D_i=2^{e_i}r_{i+1}-3r_i-1$. The scalar pair
$\sum D_i,\sum k_iD_i$ can vanish on a noninteger flat word, as the
explicit [[theory/g0_cycles/L2628_least_residue_scalar_nonvanishing/_index|L2628 counterexample]]
shows. Either scalar also takes both signs on the retained packing words:
the ordinary sum is positive on `pack2` and negative on `pack3`; the rank
sum is positive on `pack0` and negative on `pack2`. Neither supplies a
universal strict sign.

Reducing row equations modulo a prime dividing $2^E-3^K$ does not create
independent phase numerators. The homogeneous cyclic system has one-dimensional
left kernel because 2 and 3 are invertible; solving successive coefficient
equations determines every weight from one. Its compatibility condition is
the original numerator condition. Arbitrary rank weights are not additional
left-kernel vectors. An extra nonvanishing or integrality input is still
needed.

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/record_zones/evidence/_index|exact evidence]]
recomputes all finite examples. The universal identities above are
author-recorded deductions. They are not an independent review, an exclusion
of integer cycles, or a classification of every orbit-conditioned weighting.
