---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/obstructions
title: "Which arithmetic shortcuts fail"
desc: "Exact counterexamples and paid repairs distinguish polynomial degree, coefficient height, parity, and source-pair independence."
tags: []
sources: []
created: 2026-10-28T18:40:00Z
updated: 2026-10-28T18:40:00Z
---

# Which arithmetic shortcuts fail

***

## Degree and arithmetic fiber

The coefficient matrix of $A(Y)R(Y)=0$ is an exact zero-one integer
matrix. Agreement of ranks at two primes is not a characteristic-zero
certificate. The retained minimal-index checks instead combine exact
integer polynomial relations, distinct leading positions, and a complete
module over one good prime. Their predictable-degree Hilbert functions
squeeze every rational coefficient dimension from both sides.

[[theory/models_computation/burst_compression/L4660_convex_spread_regularity/_index|The convex spread shortcut is false]]:
an $8$ by $17$ convex monomial Toeplitz matrix has spread 19 but maximal
minimal index 24. Its repeated slopes violate the binary condition.
This leaves the proposed binary bound $d_{\max}\le2n^2$ open.
A row-by-row bound on the increase is also false: in the retained shifted
Thue-Morse $n=6$ window, the first maximal index is 11 and the next is
24, an increase 13 greater than the proposed $2n-2=10$. Exact
unimodular elimination of the first two rows gives those values. No
final quadratic bound follows by that induction.

[[theory/models_computation/burst_compression/L4661_rational_degree_odd_frame/_index|An odd frame can need more degree than a rational frame]].
The $n=8$ and $n=10$ examples have rational maxima 58,90 and
characteristic-two maxima 59,91. Their integral degree-58 and degree-90
constant ranks are exactly 8 and 10. At the next degree full odd rank
is attained with free coefficient heights 52 and 1756. The complete
uniform prices have bit lengths 410 and 620, below $R_n$.

Exhaustive characteristic-two calculation over all $2^{3n-1}$ binary
windows gives maximal indices 10,18,31 at $n=3,4,5$. These statements
are over $\mathbb F_2$, not uniform rational or integral regularity.
The retained worst windows are checked independently of the enumeration;
the default evidence also repeats the entire enumeration.

## Redundant coefficient relations repair basis swelling

Exact row elimination retains every nonunit pivot. For residual
entries $a,b$, a Bezout identity $sa+tb=g$ replaces columns $U,V$ by
$sU+tV$ and $-(b/g)U+(a/g)V$. The determinant of this transformation is
one over the polynomial field; discarding the nonzero residual column
leaves exactly the next row kernel. Weak Popov reduction has distinct
leading positions and gives the minimal indices. Strong reduction can
shrink coefficients, but it does not give a uniform coefficient theorem.

The exact strong reduced bases and cheaper redundant coefficient families
on the same finite windows have these heights:

| Window | $n$ | Largest rational index | Strong-basis coefficient bits | Strong-basis primitive value bits | Redundant-family coefficient bits | Redundant-family primitive value bits |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| shifted Thue-Morse | 6 | 30 | 65 | 160 | 3 | 98 |
| shifted Thue-Morse | 8 | 58 | 263 | 444 | 6 | 190 |
| shifted Thue-Morse | 10 | 90 | 667 | 950 | 16 | 299 |

The period-ten-labelled $n=8$ window has largest rational index 54,
and a redundant spanning family with 7-bit coefficients and 177-bit
primitive values. Scalar normalization or one shift per minimal generator
does not explain these small heights. All shifts through the selected
degree, followed by exact coefficient saturation, do.

A sparse implementation solves equations with coefficient $\pm1$ and
keeps every integral substitution. If the remaining variables are $f$,
the original vector is $Tf$ with integral $T$ and residual $Cf=0$.
A row HNF $H=UC^t$, with unimodular $U$, supplies a saturated kernel:
its zero-row transformations are an integral basis. No large rational
nullspace or dropped nonunit denominator is required. For a reduced core
basis of height $H_C$, let $T_*$ be the maximum absolute row sum of $T$.
Then

$$\|Tf\|_\infty\le T_*H_C,\qquad
\|9^LR(8/9)\|_\infty\le(L+1)9^LT_*H_C.$$

The exact retained reconstruction data give complete sufficient price bit
lengths 131,230,217,374 for shifted Thue-Morse $n=6,8$, period ten $n=8$,
and shifted Thue-Morse $n=10$. All are paid. The residual sizes are
$29\times87$, $83\times225$, $82\times202$, $169\times427$ respectively.
These data are not a uniform bound on a chosen elimination order.
L4498 replaces the need to bound that order's lift by a fixed graph; the
terminating free-input height is still unbounded in general.

## Scalar factors and primitive cofactors

For integer polynomials $gR=C$, scalar Mahler measure gives
$\mathcal M(g)\ge1$, $\mathcal M(R)\le\mathcal M(C)\le\|C\|_2$ and
$H(R)\le2^{\deg R}\mathcal M(R)$. This does not bound a general low-degree
basis by componentwise divisors of chosen Cramer vectors: linear
combinations and their denominators have not been priced.

The primitive polynomial relation on the consecutive support $n,\ldots,2n$
has the following exact degrees after the entire common polynomial gcd:

| $n$ | shifted Thue-Morse | shifted period ten |
| ---: | ---: | ---: |
| 12 | 410 | 393 |
| 18 | 1263 | 1176 |
| 24 | 2835 | 2607 |
| 30 | 5339 | 4901 |

The $n=24$ value 2835 is greater than $4n^2=2304$. This refutes that
degree bound for this specific divided Cramer construction. It does not
refute a different polynomial combination or the paid spanning condition.
At $n=30$ the primitive values have 16954 and 15480 bits and are still
paid; no asymptotic price failure follows. The retained primitive relation,
its exact zero equations and a nonzero maximal minor establish the
one-dimensional polynomial kernel, so replay need not repeat its costly
determinantal discovery.

## Reciprocal Gram-Schmidt and column shifts

Let $K$ be an integral basis of the ordinary kernel. Its dual basis is
$D=(KK^t)^{-1}K$. Reduce a common integral multiple of $D$, enforce exact nearest-integer
size reduction, and remove
the scale from its Gram-Schmidt squared lengths. Their minimum $\tau$
is a lower bound for every nonzero dual squared norm: use the last
nonzero integral coefficient in the orthogonal decomposition.
For a size-reduced basis, inverse triangular entries are bounded by
summing products of factors at most $1/2$ along increasing paths. This
gives a recovered primal basis with Euclidean norm at most

$$\frac{(n+1)(3/2)^n}{\sqrt\tau}.$$

The exact tests on the unshifted Thue-Morse word, period ten and zero at
$n=6,9,12$ certify that the first reduced dual vector attains $\tau$
and that this sufficient primal bound is paid. A uniform lower bound for
$\tau$ remains open. Failure of paid spanning is not equivalent to one
chosen dual threshold without the correct transference constants.

A simpler column-shift repair cannot create the missing second source
direction. If $r$ is supported below $2n$, making both $r$ and $Xr$
kill rows $1,\ldots,n$ additionally requires $m_0(r)=0$. Exactly this
condition makes their source pairs proportional by $q^Mz$. The two
relations therefore stay on the same source line.

## Scope and post-mortem

The local-window fixtures take bits at Thue-Morse indices
$17n,\ldots,20n-2$ and place them in $M+1-2n,\ldots,M+n-1$.
They are shifted by $n-1$ from the unshifted word. The period-ten local
fixtures have the analogous phase shift. Exact bit lists, not the labels,
are the inputs; these families are not cofinal tests of one fixed source.
The separately retained terminal inputs and dual tests use their actual
unshifted global words.

The useful repair is to price a redundant integral coefficient family,
then reduce the needed family to one specified odd free input. The
uniform $8^L$ lift is proved; bare convexity, rational degree alone and
one ordinary column shift do not supply the remaining arithmetic.
The best next step is a degree-padded integral residual construction
with parity and height controlled together. The held finite padding
repairs make this a live test, not an established cofinal theorem.
