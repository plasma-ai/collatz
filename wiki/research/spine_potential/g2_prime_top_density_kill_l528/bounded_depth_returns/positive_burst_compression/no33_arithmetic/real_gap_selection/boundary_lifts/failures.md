---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/boundary_lifts/failures
title: "Exact failures and the repairs they require"
desc: "Concentrated germs, masked point defects, ambient divisibility, formal-tail prices, and the surviving construction."
tags: []
sources: []
created: 2026-10-29T01:00:00Z
updated: 2026-10-29T01:00:00Z
---

# Exact failures and the repairs they require

***

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/boundary_lifts/conventions|the fixed-word conventions and complete original prices]]. The statements below distinguish false proposed implications
from the open existence of a better selected family.

## A paid full family can hide every small germ

For the all-zero word, let $B_0,\ldots,B_n$ be the Gaussian rows of
[[theory/models_computation/burst_compression/L9962_paid_constant_and_edge_ghosts/_index|the paid Gaussian construction]]. Put $\ell=8n+3$ and

$$R_0=B_0,\qquad R_i=B_0+Y^\ell B_i\quad(1\le i\le n).$$

Every row has first coordinate one and is primitive. The change
determinant is $Y^{n\ell}$, nonzero both as a polynomial and at $8/9$.
Thus function-field and original point ranks are $n+1$; the full original
pair image has rank two. The degrees are at most $n^2+8n+3$ and the
coordinate coefficient sums at most $2^{n+1}$. The complete surplus is
bounded below by

$$
(120-70\log_2 3)n^2+(74-62\log_2 3)n
 +6-6\log_2 3-\log_2 5.
$$

Using $3^{41}<2^{65}$ and $\log_2 5<3$ bounds this below
$(370n^2-996n-267)/41$, positive for $n\ge3$ and tending to infinity.
Nevertheless every $\Delta(R_i,R_j)$ is divisible by $Y^\ell$.
Every displayed pair fails the valuation threshold, since
$v_2(\Delta(8/9))\ge24n+9$ (including the value $+\infty$).

Subtracting $R_0$ and dividing by $Y^\ell$ recovers $B_i$ exactly and
without coefficient growth beyond the subtraction. The evidence checks
this repair and the full original prices at $n=3,4,6,8$.
The example refutes an inference about an arbitrary supplied cheap
family; it does not refute the existence of a better family, the paid
two-direction supplier, or a degree-to-supplier implication with a
further selection theorem.

## Full-origin recovery and its strongest simple repair

[[theory/models_computation/burst_compression/L9967_quantitative_origin_recovery/_index|the quantitative origin lemma]] gives bounded-height full-origin recovery in the ambient kernel.
[[theory/models_computation/burst_compression/L9968_primitive_origin_rank_implies_point_rank/_index|the primitive point-rank counterexample]] gives the all-order primitive family
$B_0,\,YB_0+(9Y-8)B_i$, which remains of original pair rank one.
Origin cofactor recovery followed by removal of individual common factors
and integer content is an exact fixed point on that family. The cheaper
variant $B_0+(9Y-8)B_i$ is repaired by that procedure, so testing only it
would miss the obstruction. The actual masked family is repaired by
polynomial subtraction and exact $9Y-8$ division. Uniform simultaneous
height control of those combinations remains unknown here.

[[theory/models_computation/burst_compression/L9969_boundary_divisibility_implies_row_divisibility/_index|the ambient-divisibility counterexample]] gives a separate obstruction to doing the same operation on
only two boundary coordinates. A row $U=Y^\ell B+SW$ has the desired
boundary factor but an ambient coordinate equal to $\pm1$ at zero.
Subtracting the actual kernel row $SW$ repairs the example. The general
input still missing is an affordable polynomial kernel correction with
the required jets in the selected module.

## Formal sections and their true residual price

The unit triangular minor in the boundary theorem solves the formal
equations integrally. Writing its matrix as $A(Y)=\sum A_hY^h$, the
coefficients obey

$$u_a=A_0^{-1}\left(v_a-\sum_{h=1}^aA_hu_{a-h}\right).$$

Its integral constant inverse has entries $0,1,-1$. This supplies
formal boundary directions. Truncating at order $L$ is not generally an
exact polynomial kernel row. If the residual of original equation $i$
starts at order $a_i$, its guaranteed contribution to the two-adic
precision is

$$3\left[\binom M2+Mi+C_M+a_i\right]+7(M+i).$$

The valid lower bound is the minimum of these contributions and the
old tail precision $V$. At fixed Thue--Morse order eight with $L=66$,
the two apparent old surpluses near 559 and 558 become guaranteed
surpluses near $-736$ and $-737$. At order ten, $L=82$, they become
approximately $-1170$ and $-1164$. These are failures of the proposed
guarantee, not upper bounds on accidental cancellation.

A stronger finite repair prices the same approximate row literally.
Compute the full-prefix rational values
$A_0=\sum r_kt^kS_{M-k}$ and $B_0=\sum r_kt^k$; clear their exact
least common denominator, a power of three, and use the actual integer
pair height. This is a separate approximate-row experiment, not a change
to the exact-kernel consumer. Evaluate the error through $N=9n$.
The omitted tail begins at valuation at least

$$3\left[\binom{N+1}2+C_{N+1}\right]+7(N+1).$$

All other factors are integral at two. When the measured error is below
that bound its valuation is exact for the same infinite word.

At order eight and $L=66$, the exact denominator exponents are
4496 and 4494 instead of $E=4720$. The exact error orders are 6992 and
6994. Even the actual pair prices leave surplus approximately $-364.59$
and $-361.48$. At order ten and $L=82$, the surpluses are approximately
$-630.48$ and $-625.44$. For each of $n=6,8,10$, every tested
$L\in\{0,4n,8n+2,n^2,2n^2\}$ has both prices negative, verified as
integer comparisons. At $n=4,L=0$, one row has a positive finite surplus
near 5.62 and the other is negative. No universal impossibility theorem
for all truncations is asserted.

This repair leaves the need for an actual global polynomial tail
correction. A formal section, locality of its low jets, or substitution
of the old $V$ cannot pay that missing input.

## Degree and shift obstructions

[[theory/models_computation/burst_compression/L9973_unit_quadratic_kernel_degree/_index|the exact rational degree counterexample]] exactly refutes the universal largest minimal degree bound $n^2$:
at order four, local word 00010010010 has reduced degrees
$[5,5,10,10,18]$. The weaker cofinal price-compatible quadratic cutoff
remains open.

The unqualified shift ladder $K=D_2+SD_2$ is false at order two for the
zero word. The dimensions are respectively three, one, and two, and an
integral generator of $D_2$ is

```
(-4608,13888,-15624,6561,0).
```

Deeper ladder assertions need their own rank calculation. The exact
zero-fibre theorem and two-direction consumer do not need this equality.

## Expensive lift control

In $\mathbb Z(2K,1,0)+\mathbb Z(K,0,1)$ the row $(0,1,-2)$ is short,
but any row with odd last coordinate has height at least $K$ because
its first coordinate is the nonzero odd multiple $K(2u+v)$.
The boundary image has rank two and unit determinant nevertheless.
The joint-minor bound retains the input height $2K$ and pays $4K$.
This control rules out a quotient-only estimate, not a bound using the
actual sparse coefficient equations and their actual representatives.
