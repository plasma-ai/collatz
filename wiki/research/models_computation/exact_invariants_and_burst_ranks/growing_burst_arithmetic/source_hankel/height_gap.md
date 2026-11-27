---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/source_hankel/height_gap
title: "The primitive-height gap for source Hankel rows"
desc: "Exact primitive Hankel prices, counterexamples to monotone gain, and the open scaled transport estimate."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T22:34:01Z
---

# The primitive-height gap for source Hankel rows

***

Use the notation and primitive pullback in
[[theory/models_computation/growing_burst_arithmetic/L8176_affine_hankel_source_rows/_index|L8176]].
For a nonzero native row put

\[
\mathcal Q_{r,b}=\frac{2^{v_2(L_{r,b}(n_0))}}{H_{r,b}}\le n_0,
\qquad p_{r,b}=\nu_{r,b}+k_0-v_2(g_{r,b})-v_2(\eta_{r,b}).
\]

The open supplier is cofinal unbounded p_{r,b}-log_2 H_{r,b}, or a
stronger proved precision bound with that property, on any hypothetical
fixed divergent original. Cofinal nonzero orders are supplied by
[[theory/models_computation/growing_burst_arithmetic/L8177_two_place_hankel_nonvanishing/_index|L8177]];
cofinally useful coefficient heights are not.

## Fixed-source counterexamples and finite calibration

The deterministic native sources and every nonzero leading row used below
are retained in [the exact input asset](evidence/assets/hankel_rows.json).
The checker independently reconstructs each source's actual burst sequence,
coefficients, full cleared content, original pullback, valuation and height.
Binary labels are generated as specified in the evidence, then realized by
the final odd-cofactor congruence modulo 2^{a_h+1}, which retains every
intermediate guard. These are finite positive sources, not infinite tapes.

For the single 351-bit source associated with binary fixture 8175,

\[
\mathcal Q_{12,0}>2^{26},\qquad
0<\mathcal Q_{20,0}<\mathcal Q_{16,0}<1.
\tag{1}
\]

Its order-eight polynomial is identically zero. This refutes both monotone
gain and everywhere-positive gain for these leading rows, on one unchanged
native source. It does not refute cofinal selection on an infinite divergent
original. Fixture 8176 also loses gain at later orders. The exact asset,
rather than rounded logarithms, specifies the numerical claims.

Constant k=2 and k=3 tapes reproduce the primitive source defects n+5
and 11n+19 at order two, up to sign. Higher orders vanish identically.
Alternation has a nonzero order-three defect and higher orders vanish.
Finite Thue--Morse and concatenated binary-block realizers have positive
paid gains at several tested orders; none is promoted to a uniform bound.
Actual 27 and the Mersenne originals 2^{40}-1 and 2^{101}-1 have negative
gains at some tested orders. A long first odd run does not give a cheap row
on the full source.

Later-window banks were also tested, without reanchoring: end in [N-3,N],
orders 2 through 8, N in {20,30,40}, and the same original q_t throughout.
For 2^{40}-1 their best qualities lie respectively in (2^9,2^{10}),
(2^{10},2^{11}) and (2^6,2^7). Selection can repair a poor leading row,
but these finite banks can lose gain too. For source 27 at N=30 and 40,
every row in the bank is identically zero or evaluates to zero. Source-zero
rows are discarded before assigning valuations or claiming a supplier.

## The generic real determinant bound does not close

Subtract adjacent rows of the Hankel matrix. Its first row is W_{b+j};
the others contain u_{b+i+j-1}=q_{b+i+j}-q_{b+i+j-1}.
On the bounded class 0<W_t<=V+1. A common determinant denominator
divides 3^M with

\[
M=\max_\pi\sum_iK_{b+i+\pi(i)}.
\]

If the determinant is nonzero, integrality and its two-adic valuation give

\[
2^\nu\le 3^M|D_{r,b}(V)|.
\tag{2}
\]

The real bound must still pay V+1. In the ideal linear-rate model
K_t=kt, a_t=(k+1)t, let R=2^{k+1}/3^k<1. Then u_t=3^{-k}R^t.
Factoring powers of R from rows and columns, bounding the first row by
(V+1)R^{-(r-1)}, and applying the row-norm determinant inequality gives

\[
|D_{r,0}(V)|\le (V+1)r^{r/2}
  3^{-k(r-1)}R^{(r-1)(r-2)}.
\]

With M=kr(r-1) and nu=(k+1)r(r-1), (2) yields only

\[
\log_2(V+1)\ge(2k+2-k\log_2 3)(r-1)-\frac r2\log_2 r.
\tag{3}
\]

The right side tends to minus infinity. At r=128 it is negative for k=2
and k=3 by exact integer comparison. Constant tapes themselves have zero
higher determinants: this calculation tests the bound's price and does not
assert a nonzero constant-tape witness. Bounded discrepancies in K_t and
a_t alter this norm calculation by O(r), leaving its r log r loss.
Unbounded discrepancies require still more care in the two assignment
bounds. Thus generic geometric decay and this determinant norm estimate
supply no useful asymptotic contradiction. This is a failure of that estimate,
not of every possible content or cancellation argument.

## Primitive scale factors cannot be removed

The full Desnanot--Jacobi identity is

\[
D_{r+1,b}D_{r-1,b+2}
 =D_{r,b}D_{r,b+2}-D_{r,b+1}^2.
\tag{4}
\]

At source 27, r=2, b=0, the primitive (constant, leading) coefficient
pairs for the five polynomials on the right ordering
(D_{3,0},D_{1,2},D_{2,0},D_{2,2},D_{2,1}) are

```text
(7643,10611), (307,2187), (-27,-179), (-1075,-2187), (17,729).
```

Their primitive products do not satisfy (4). Multiplying each by its
actual rational scale g/m restores the identity exactly. Across the declared
native test domain all 140 full polynomial identities hold; 69 fail after
the scales are omitted. Each full identity is checked coefficient by
coefficient, as well as at the fixed source. Generic determinant identities
also hold for the signed and quinary controls, so that alone is no reason
for favorable growth.

Write s_{r,b}=g_{r,b}/m_{r,b}. In cofactor coordinates D=s ell with
primitive ell=aX+c. The exact source-coordinate normalization is

\[
D_{r,b}((n+1)/2^{k_0})=\lambda_{r,b}L_{r,b}(n),\qquad
\lambda_{r,b}=\frac{g_{r,b}\eta_{r,b}}{m_{r,b}2^{k_0}}.
\tag{5}
\]

Every product in (4) retains the corresponding product of lambdas after
this substitution. Zero polynomials require no division and are handled
in (4) before any attempt at a ratio recurrence.

## Concrete remaining attempt

The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/_index|rectangular-image continuation]]
retains (4)-(5) but allows slack in the kernel and prices two selected
affine outputs. It proves cofinal rank two for every aspect at common
orders and all conductors; a positive quadratic pays exactly two source
powers. A finite example requiring large polynomial coefficients is
repaired by reducing its actual affine image. The remaining task is a
native estimate for the second useful primitive output, or a paid signed
or native-prime row on the same good orders. Content transport across
adjacent orders remains a possible tool, with every scale retained.

The scaled identity and its nonvanishing input are established; the
quantitative selection is unknown. A bound on a fixed finite rank, a family
of changing positive sources, a small form product on an automatic
exceptional plane, or a primitive recurrence with its scales removed does
not provide it. No general impossibility claim is inferred from (1)--(3).
