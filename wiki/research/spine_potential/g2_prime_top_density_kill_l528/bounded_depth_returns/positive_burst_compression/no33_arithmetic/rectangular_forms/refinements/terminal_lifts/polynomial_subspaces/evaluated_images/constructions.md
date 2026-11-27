---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evaluated_images/constructions
title: "Integral image constructions and their exact costs"
desc: "Primitive consecutive anchors, saturated residuals, evaluation-factor division and structured Gaussian relations."
tags: []
sources: []
created: 2026-10-29T07:40:00Z
updated: 2026-10-29T07:40:00Z
---

# Integral image constructions and their exact costs

***

Use the notation of [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evaluated_images/_index|the evaluated-image problem]].
The arguments in this page are complete at author standing except where
an open quantitative input is explicitly named.

## Primitive consecutive anchors

For rows $1,\ldots,t$ and columns $c,\ldots,c+t$, let $P_j(Y)$
be the signed deletion minors. Write $h=1-c$.
The last-deletion minor has unique lowest assignment of weight $t u_h$,
with coefficient $\pm1$: strict convexity at $h$ and the displacement
sum zero prove uniqueness, as in
[[theory/models_computation/burst_compression/L11430_eventual_odd_image/_proof|the normalized pivot argument]].
For deletion $j<t$, the ordered assignment has $j$ offsets $h$ and
$t-j$ offsets $h-1$. Thus its minimum exceeds $tu_h$ by

$$(t-j)(u_{h-1}-u_h)
 =(t-j)(c-\epsilon_{M-c})\ge(t-j)(c-1).$$

Let $g$ be the integral polynomial gcd of the $P_j$.
Its $Y$-valuation is exactly $tu_h$. Write $g=Y^{tu_h}g_0$.
After division, the last coordinate has constant $\pm1$, since
the product of its constant and $g_0(0)$ is $\pm1$.
All other coordinates retain the displayed extra powers of $Y$.
Gauss's lemma makes the divided vector integral.
At $t=n$ it is an odd specialized kernel vector.

This removes a compulsory odd scalar from this particular construction.
It does not bound the degree or coefficients after polynomial gcd division.
In particular the constants 5 and 757579 of specific two-minor Bezout
identities are not compulsory scalars for a primitive consecutive vector.

Over $\mathbb Q[Y]$, all the Cramer vectors on $(n+1)$-column subsets
generate $g_{\max}\ker_{\mathbb Q[Y]}A$, where $g_{\max}$ is the gcd of
the maximal minors. To see this, apply Smith form. For $[D\ 0]$ the
nonzero Cramer vectors are $\det(D)e_j$ in the free coordinates.
Exterior multilinearity makes the generated module equivariant under
unimodular row and column changes. This proves rational polynomial
generation, not integral generation or bounds for the combination coefficients.

## Exact coefficient reduction

For degree at most $L$, make every coefficient of every row of $AR$
an equation over $\mathbb Z$. A row containing a coefficient $\pm1$
solves that variable integrally in the others. Record the substitution
and repeat. Dividing a homogeneous row by its content preserves its
integer solutions. The remaining system and the reverse substitutions
give an integral bijection with $K_L$.

Saturate the remaining integer kernel, rather than just taking a rational
basis. A unimodular row transformation of the transpose is checked by
its matrix identity and determinant $\pm1$; its zero rows give the
integral kernel, with the rank checked. Reverse substitution reconstructs
every coefficient. Every final polynomial vector is replayed in the
original equations.

An equivalent construction uses the normalized pivot graph
$R_B=-B^{-1}C f$ over $\mathbb Z[\![Y]\!]$. Truncate this formal graph at
degree $L$ and retain every remaining coefficient of $AR$ as a residual
equation. Vanishing of all these coefficients is equivalent to a
polynomial lift. Formal convergence supplies no bound for the integral
residual kernel.

Evaluate the full saturated coefficient basis with the factor $9^L$.
Integer row reduction of those evaluations preserves their actual
image subgroup. Apply the same integer combinations to the polynomial
vectors, so each resulting image has an integral preimage. Saturating
the image inside $\mathbb Q^{m}$ would change the subgroup and is not
part of this procedure.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evaluated_images/evidence/_index|retained producer and checker]] implement the
unit-elimination construction. The checker independently verifies the
mathematical certificates; it does not trust the producer's success flags.

## Dividing a common evaluation factor

Let $s>8$ be odd, and let a nonzero integral polynomial vector $R$
have $R(8/s)=0$. Gauss's lemma for the primitive polynomial $sY-8$
gives $R=(sY-8)S$ with integral $S$. If $AR=0$, the integral-domain
identity also gives $AS=0$. Write
$a_{j+1}=s b_j-8b_{j+1}$ in each coordinate, with absent coefficients
zero. Downward recursion gives

$$H(S)\le \frac{H(R)}s\sum_{j\ge0}(8/s)^j
 =\frac{H(R)}{s-8}.$$

Repeated division terminates at a nonzero evaluation and does not
increase coefficient height for $s=9$; it contracts by at least 17
per division for $s=25$. It does not prescribe the target parity or
supply a spanning evaluated family. For $n=6,c=4$ in the zero word,
the Gaussian anchor at $a=5$ below has a unit last coordinate and
nonzero evaluation, while coordinate $c+n=10$ evaluates evenly.
It has no common evaluation factor to remove. Changing the prescribed
support may repair this finite example; it is not a counterexample to
the adaptive supplier.

## The structured zero and one windows

For a zero window and $c\le a\le n$, put on columns $a,\ldots,a+n$

$$R_{a+j}(Y)=(-1)^{n-j}Y^{(n-j)a}{n\brack j}_Y.$$

To verify the row equations, factor $Y^{\binom{i-a}{2}+na}$.
The remaining sum is
$(-1)^n\sum_j(-1)^jY^{\binom j2}{n\brack j}_Y(Y^{1-i})^j
=(-1)^n\prod_{t=0}^{n-1}(1-Y^{1-i+t})$, which vanishes for
$i=1,\ldots,n$. This uses the Gaussian binomial product, also proved
by induction on $n$.

The rightmost coordinate is one. Each coordinate has degree
$(n-j)(a+j)\le n^2$; its nonnegative coefficient sum is
$\binom nj\le2^n$. Evaluation at $8/s<1$, with full $s^L$ clearing,
therefore has sup norm at most $2^n s^{n^2}$ for $s=9,25$.
For $s=9$ these vectors are paid. Their distinct right endpoints
give $n-c+1$ independent vectors.
For an all-one window replace $a$ in the monomial exponent by $a-1$;
the extra factor in the matrix is $Y^{i-k}$ and the same product proves
the identity.

Thus an eventually constant fixed word eventually admits this explicit
construction. A fixed finite packet is not a cofinal obstruction even
if one window of it defeats a consecutive anchor.

## Short spanning vectors and a prescribed parity

Let a rank-$b$ lattice have $b$ independent vectors of sup norm at most
$H$ and a nonzero parity character. If one of those vectors is odd, it
already has norm at most $H$. Otherwise take any odd lattice vector,
expand it in their real basis, and subtract the nearest integer
combination. The character stays odd and the remaining coefficients
have absolute value at most one half. The resulting vector has norm at
most $bH/2$. Thus a bound $\max(1,b/2)H$ always suffices.
For $b\ge2$, a full short span with $H\le2R_n/b$ would supply a paid
odd vector. The conclusion is non-strict, which is enough for the
original consumer. Establishing such a span cofinally remains open.

## What remains

These constructions prove existence or finite certificates. They do not
supply a word-uniform degree bound with a paid odd representative.
In particular the complete multiplier of L11430 can be very large,
and full rational generation can leave an integral index. The next
quantitative input must retain both the image subgroup and the
specified parity class.
