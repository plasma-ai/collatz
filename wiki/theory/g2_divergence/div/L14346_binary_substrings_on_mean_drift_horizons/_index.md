---
name: theory/g2_divergence/div/L14346_binary_substrings_on_mean_drift_horizons
desc: |
  Under a vanishing mean absolute drift condition on a fixed
  escape, almost every neighborhood of logarithmic length
  excludes long binary copies and complements inside any one
  state. Shifts can vary and overlaps are allowed. The error
  cap is fixed.
tags: []
sources: []
id: L14346
statement: |
  Assume the finite-place rational Subspace Theorem. Take one
  fixed positive integer x_0 with x_i=T^i x_0 tending to infinity,
  where T(2u)=u and T(2u+1)=3u+2. Put m_i=floor(log_2 x_i),
  theta=log_2 3 and J_i equal to the number of odd departures
  before time i. Suppose along a sequence of integer horizons
  N tending to infinity that
  lim_(h->infinity) limsup_N sum_(0<=i<N)
  abs(theta(J_(i+h)-J_i)-h)/(hN)=0, with integer h>=1.
  For every fixed A,epsilon>0 and integer K>=0, outside o(N)
  centers 0<=i<N on these horizons the following holds at once
  for all integers j>=0 with abs(j-i)<=A m_i. Any two substrings
  at distinct positions of the ordinary binary expansion of x_j
  without leading zeros, of the same integer length l>=1 with
  l>=epsilon m_j, have Hamming distance strictly between K and
  l-K. The positions and shifts can vary and overlaps are allowed.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T00:41:33Z
updated: 2026-12-23T01:03:31Z
---

# theory/g2_divergence/div/L14346_binary_substrings_on_mean_drift_horizons

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L14346_binary_substrings_on_mean_drift_horizons/_proof|_proof]]: Match subset sums of the varying shifts to obtain fixed
linear forms. Group rounded states by exponent at infinity
and by date to exclude a rational relation.

***

**Two long substrings within one state must differ in many
positions and agree in many positions throughout almost every
neighborhood on the specified horizons.**

## Statement

Assume the finite-place rational Subspace Theorem. Use the shortcut
map $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. Fix one start
$x_0$ with $x_i=T^i x_0\to\infty$. Write
$$
 m_i=\lfloor\log_2 x_i\rfloor,\qquad
 J_i=\sum_{0\le t<i}(x_t\bmod 2),\qquad \theta=\log_2 3 .
$$
Suppose that along a sequence of integer horizons $N\to\infty$,
$$
 \lim_{h\to\infty}\limsup_N
 \frac1{hN}\sum_{i=0}^{N-1}
       \left|\theta(J_{i+h}-J_i)-h\right|=0 .                 \tag{1}
$$
The inner limit superior uses these horizons with the positive
integer $h$ fixed.

Fix $A,\epsilon>0$ and an integer $K\ge0$. Except for $o(N)$
integer centers $0\le i<N$, the following holds simultaneously
for every integer $j\ge0$ with $|j-i|\le A m_i$. Write $x_j$ in
binary with no leading zeros, numbering positions from zero at
the units bit. For any integers $b\ge0$, $d,\ell\ge1$ with
$$
         b+d+\ell\le m_j+1,\qquad \ell\ge\epsilon m_j ,
$$
let $P$ and $Q$ be the length-$\ell$ strings at $b$ and $b+d$,
read in the same direction. Their Hamming distance satisfies
$$
                      K<d_H(P,Q)<\ell-K .                     \tag{2}
$$
This includes overlaps. The dates $i+h$ in (1) and $j$ in (2)
may exceed $N$.

## What it says

The upper bound in (2) is the lower bound on the distance from
the bitwise complement. The shift and the number of discarded
low bits may both be proportional to the length of the numeral.
They can be chosen separately for each date. A single exceptional
set of centers suffices for all positions at all the dates tested
with the fixed parameters.

## What it does not give

There is no rate as $\epsilon$ decreases or $K$ increases. The
argument allows exceptional neighborhoods and supplies no reason
a fixed escape would have to produce the excluded copies. It
requires (1) and gives no conclusion for cycles.

## Comparison

[[theory/g2_divergence/L13803_digit_sums_on_distinct_segments/_index|L13803]]
tests selected leading digits, using binary digits at odd returns
and ternary digits on the shortcut clock.
[[theory/g2_divergence/div/L14034_rational_heights_of_parity_prefixes/_index|L14034]]
bounds the height of rational matches to parity prefixes.
[[theory/g2_divergence/div/L14070_affine_tests_of_nearby_states/_index|L14070]]
tests affine forms with small coefficients and excludes repeated
parity words at distinct states. Here the words lie inside one
integer. A large shift introduces a large power of two, and a
long discarded suffix also affects the constant in a congruence.

The theorem on repeated digits at the two endpoints in
`paper/parts/p05_non_reaching_orbits/factor_complexity.tex`
uses a linear bound on parity factor counts at every length.
It bounds the combined ternary and binary repetitions by the
excess initial height up to a sublinear error. Here (1) is a
condition on odd counts and the conclusion is local to typical
neighborhoods.

## Standing

Author-recorded at tier 0. The statement and argument come from
working notes on binary repetitions and mean drift. Two Astra
readers independent of the writer and the card author checked
the argument separately. The card author derived the block
selection, the congruences for both signs, the systems of forms
and the exclusion of exceptional subspaces. No independent
verification record is filed.

**Dependency roles.** The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
on printed page 741 supplies the finite union of proper subspaces
for fixed rational forms at infinity, two and three. The library
records the statement as checked. The theorem is imported and
the thresholds are ineffective. The other claims are comparisons.

## How to verify

In the [[theory/g2_divergence/div/L14346_binary_substrings_on_mean_drift_horizons/_proof|proof]]
check the correction for complements before forming the sums.
For each unbounded shift check the matching size and the
additional divisibility at two. At infinity subtract coordinates
for the same exponent. In a proposed relation group by date
instead and compare the least binary valuations. Take the block
length factor to infinity only after the limit over horizons.

## Roadmap

An obstruction to (1) from this estimate would need long copies
or complements with a fixed error cap near a positive fraction
of centers on the same horizons.
