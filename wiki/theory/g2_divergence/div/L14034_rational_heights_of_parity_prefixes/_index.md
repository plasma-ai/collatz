---
name: theory/g2_divergence/div/L14034_rational_heights_of_parity_prefixes
desc: |
  On a fixed escaping orbit with rare large gains, one estimate
  gives the minimum rational height at every binary precision
  throughout almost every neighborhood of logarithmic length.
tags: []
sources: []
id: L14034
statement: |
  Assume the finite-place rational Subspace Theorem. Use binary
  logarithms. Let x_i=T^i x_0 tend to infinity for a fixed positive
  integer x_0, with T(2u)=u and T(2u+1)=3u+2. Put m_i=floor(log x_i).
  For j,h>=0 let H_j(h) be the minimum of max(c,|d|) over integers
  c,d with c positive odd and 2^h dividing c x_j-d, allowing zero
  residual. Suppose along horizons N tending to infinity, for each
  fixed epsilon>0, only o(N) indices 0<=i<N have x_(i+t)/x_i at
  least 2^(epsilon m_i) at some 0<=t<=min(m_i,N-i).
  For each fixed A,delta>0 on the same horizons, outside o(N)
  centers 0<=i<N, |log H_j(h)-min(h/2,m_j)|<=delta m_j holds
  simultaneously for all j,h>=0 with |j-i|<=A m_i. All dates,
  precisions and horizons are integers.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-17T06:09:22Z
updated: 2026-12-17T06:09:29Z
---

# theory/g2_divergence/div/L14034_rational_heights_of_parity_prefixes

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L14034_rational_heights_of_parity_prefixes/_proof|_proof]]: Bound total logarithmic range on consecutive blocks.
Products of separated displacements give independent forms
with a small product at three places. A reduced lattice basis
then gives odd denominators at every precision.

***

**A single set of typical centers gives the entire height profile.**
The cost of matching $h$ forward parity bits grows on the scale
$2^{h/2}$ until it reaches the size of the state. The logarithmic
error is measured relative to the bit length of that state.

## Statement

Assume the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].
Use the shortcut map $T$ with $Tx=x/2$ for even $x$ and
$Tx=(3x+1)/2$ for odd $x$. All logarithms are binary. Fix a positive
integer $x_0$ with $x_i=T^i x_0\to\infty$. Write $y_i=\log x_i$ and
$m_i=\lfloor y_i\rfloor$. For integers $j,h\ge0$ put
$$
 H_j(h)=\min\{\max(c,|d|): c,d\in\mathbb Z,\ c>0,\ c\text{ odd},
                         \ 2^h\mid cx_j-d\}.
$$
The numerator may have either sign or be zero. The exact representative
$(1,x_j)$ is allowed.

**Theorem.** Along a sequence of horizons $N\to\infty$, suppose that
for every fixed $\epsilon>0$,
$$
 B_N(\epsilon)=
 \#\{0\le i<N:\max_{0\le t\le\min(m_i,N-i)}
                     (y_{i+t}-y_i)\ge\epsilon m_i\}=o(N).
 \tag{1}
$$
Then for every fixed $A,\delta>0$, all but $o(N)$ centers $0\le i<N$
satisfy
$$
 \left|\log H_j(h)-\min(h/2,m_j)\right|\le\delta m_j
 \tag{2}
$$
simultaneously for all integers $j\ge0$ with $|j-i|\le A m_i$ and
all integers $h\ge0$. Only the test in (1) stops at $N$. Neither $j$
nor $j+h$ in (2) is required to be at most $N$.

## What it says

The [[theory/g2_divergence/div/L14034_rational_heights_of_parity_prefixes/_proof|proof]] controls nonzero residuals
$c x_j-d$ even when $c$ is even. The shortest vector in the
congruence lattice can have an even first coordinate. Completing
it to a short basis supplies an odd denominator. The exact
representative gives the constant part of the profile.

## What it does not give

A single exceptional neighborhood can contain many low-height
matches. The conclusion allows such neighborhoods at a set of
centers of density zero along the chosen horizons. It gives no
estimate for cycles or for horizons with frequent large gains.

## Related bounds

[[theory/g1_tower/L13560_word_follower_elementary_floors/_index|L13560 (c,d)]]
gives the determinant test for common prefixes and the lower
bound for nonexact followers.
[[theory/models_computation/burst_compression/L4489_parity_coset_transference/_index|L4489]]
treats a parity condition on lattice vectors.
[[theory/models_computation/tao_power_rate/L13851_precision_at_distinct_displacements/_index|L13851]]
and [[theory/g2_divergence/L13893_common_divisors_on_odd_arcs/_index|L13893 (2)]]
bound divisibility at distinct displacements with sublinear
coefficient log heights on the scale of the list. Here the log
heights may be proportional to the local bit length. Products
indexed by equal-size subsets cancel the individual height costs.

## Standing

Proved, tier 0, subject to the stated theorem. Plasma AI derived
the proof from working arguments on separated displacements and
lattice bases. Separate Astra readers independent of the writer
checked the selection and linear forms, the passage from gains to
short intervals, and the odd-denominator argument. These readings
carry no higher tier.

**Dependency roles.** The [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
is used as stated by Corvaja and Zannier (2005), page 741. The
library records the statement as checked. The theorem is imported.
Section 2 uses rational forms at infinity, two and three. Their
dimension is fixed after choosing the error tolerance. The
thresholds are ineffective. The other cards above are comparisons.

## How to verify

Sum the ranges on the short intervals before passing to longer
blocks. Check the distinct valuations of the product coordinates
and the triangular matrix of real forms. Sum the unmatched counts
by reflection. Finally check both parities of a shortest vector
and the zero residual at the transition $h=2m_j$.

## Roadmap

The bound covers every precision under (1). To contradict (2)
one would need a proportional deviation near a positive fraction
of centers on the same horizons. Frequent large gains would
require a separate argument.
