---
name: research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/periodic_planes/algebraic_centres
desc: "A quantitative repeated-prefix implication is conditional on algebraicity and the explicitly external Subspace Theorem."
tags: []
sources: []
created: 2026-10-29T08:20:00Z
updated: 2026-10-29T08:20:00Z
---

# research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/periodic_planes/algebraic_centres

***

## Conditional statement

Use the row notation and real carry $s_n\to S$ of
[[theory/models_computation/pair_trace/L10719_periodic_approximant_plane_criterion/_index|L10719's complete affine identities]].
Assume $S$ is algebraic. Suppose infinitely many repeated-prefix
approximants have $c\to\infty$ and fixed constants
$\kappa,\delta,\eta>0$, $\zeta\ge0$ with

$$
u\le\kappa c,\quad 3^b\ge2^{(1+\delta)c},\quad
t=o_L-a-b\ge\eta(a+b),\quad
R_L+R'_L\le C_0 2^{\zeta c},\quad
\zeta<\eta(1+\delta).
$$

**Conditional on the external theorem stated below**, these hypotheses
cannot hold for one ordinary positive source. Algebraicity of $Z=m+S$
is equivalent to that of S, since m is an integer. Neither algebraicity
nor the quantitative prefix and tail hypotheses follow here from
divergence. No broad linear-complexity corollary is asserted.

## Local product and height

Put $d=A-B$, $r=C/d$. L10719 gives the original-source congruence
$2^L\mid md-C$ and the real tail estimate
$|Sd+C|\le d(R_L+R'_L)/\lambda_L$. Since $|C|_3\le1$ and
$d<3^{a+b}$,

$$
|Sd+C|\,2^{-L}|C|_3\le(R_L+R'_L)3^{-t}
 \le C_0 2^{-[\eta(1+\delta)-\zeta]c}.                \tag{1}
$$

The periodic tail $R'_L$ has not been omitted. With $q=2^c/3^b$,

$$
-r=s_{u+c}+\frac{q}{1-q}(s_{u+c}-s_u)\longrightarrow S.
$$

Thus $|r|\le S+1$ eventually and
$H_\infty(X)\le(S+1)3^{(\kappa+1)c}$.
Equation (1) is bounded by a fixed negative power of this height,
after absorbing its fixed multiplicative constant.

Use these three fixed independent linear forms at each place:

| Place | Forms |
| --- | --- |
| Real | $X_1$, $X_2$, $S(X_1-X_2)+X_3$ |
| Two | $X_1$, $X_2$, $m(X_1-X_2)-X_3$ |
| Three | $X_1$, $X_2$, $X_3$ |

The first two coordinates are units outside two and three, so their
products of absolute values over these three places are one. The
remaining product is at most (1). Any common divisor of the three
integer coordinates is a power of three because it divides $X_1$ and
$X_2$. Dividing the whole row by that divisor preserves the product over
the three places. Its projective height is the Euclidean real norm of
the primitive row and is at most $\sqrt3 H_\infty(X)$. A smaller positive
exponent absorbs this factor. Heights tend to infinity along a subsequence:
bounded primitive height gives finitely many points, while the ratio
$X_2/X_1=2^c/3^b$ cannot repeat at unbounded c.

## External input and its conditional use

Theorem E in Adamczewski--Bugeaud, *On the complexity of algebraic numbers
I. Expansions in integer bases*, Annals of Mathematics 165 (2007), printed
p. 555, allows independent linear forms with algebraic coefficients at a
finite set of places containing the infinite places. For rational points,
a normalized product smaller than projective height to the power
$-3-\epsilon$ has its solutions in finitely many proper rational subspaces.
The [[../library/adamczewski_bugeaud_2007_digit_complexity/_index|source card identifies the published edition]];
its Theorem 1B about actual Hensel digits is a different result and is
not the premise used here.

The general Subspace Theorem is **not re-derived here**. It remains an
explicit external premise of this research implication, not an accepted
new in-tree premise or a filed proof of the fixed-cut supplier. The
elementary determinant claim L10719 does not consume it.

For the primitive rows above, the product of the local vector norms is
their projective height: outside two and three the sup norms are one,
as a common prime factor would have to divide both first coordinates.
Dividing the unnormalized bound (1) by the cube of that height gives the
stated normalized inequality. The external theorem would then put
infinitely many rows in one rational plane. By the real and 2-adic limit
argument in L10719 this forces $m=-S$, contrary to $m+S>0$.

## Inputs still missing

For arbitrary divergent ordinary integer histories the real centre's
algebraicity, appropriate repeated prefixes, and their two-tail saving
are all unproved. Finite centre alone does not pay the tails, as the
explicit construction in [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/periodic_planes/arithmetic_repairs|the arithmetic repairs]]
shows. Replacing S by $s_u$ has exact residual $-2^uC_V$; adding $x_u$
introduces a non-unit coordinate. Replacing S by $s_L$ gives moving
coefficients of uncontrolled height. These observations reject those
free substitutions, not every possible moving-form argument.
