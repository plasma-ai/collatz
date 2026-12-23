---
name: theory/g2_divergence/L14152_segment_length_from_disjoint_rising_blocks
desc: |
  The starting height and the maximum number of disjoint minimal
  excesses over the critical odd count bound the length of a
  segment of distinct states. The blocks may have any length.
tags: []
sources: []
id: L14152
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers, lambda=log_3 2
  and the estimate |j-h lambda|>=c |h|^(-4.12) for some absolute
  c>0 and all integers j,h with h nonzero. There is an absolute
  C>0 such that for every positive integer x and integer N>=0
  with x_i=T^i x pairwise distinct for 0<=i<=N the following
  holds. A block [u,v) of steps, 0<=u<v<=N, is rising if more
  than ceil(lambda(v-u)) of x_u,...,x_(v-1) are odd and no
  proper nonempty contiguous subblock exceeds its own ceiling.
  Let M be the maximum number of pairwise disjoint rising
  blocks, allowing adjacency, and put L=2+log_2 x+M. Then
  N<=C L^2 (ln L)^8.12/(ln ln(2L))^3 for all L>=2.
  In particular N<=C L^2 (ln L)^30 after enlarging C.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-23T03:37:38Z
---

# theory/g2_divergence/L14152_segment_length_from_disjoint_rising_blocks

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14152_segment_length_from_disjoint_rising_blocks/_proof|_proof]]: Delete one step from each selected rise to bound the variation
of a strip around the odd counts minus their critical trend.
Apply the local lower bound and remove the length cutoff.

***

**At fixed starting height a long segment of distinct states
requires many disjoint rising blocks.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers and
$\lambda=\log_3 2$. The arithmetic input is the estimate
$$
              |j-h\lambda|\ge c|h|^{-4.12}
       \quad(j,h\in\mathbb Z,\ h\ne0)
$$
with an absolute $c>0$.

For any positive integer $x$ and integer $N\ge0$ suppose the states
$x_i=T^ix$ for $0\le i\le N$ are pairwise distinct. A block of steps
$[u,v)$ with integers $0\le u<v\le N$ exceeds its ceiling if
$$
          \#\{u\le i<v:x_i\text{ odd}\}>\lceil\lambda(v-u)\rceil .
$$
It is **rising** if it exceeds its ceiling and no proper nonempty
contiguous subblock exceeds its own ceiling. Let $M$ be the largest
number of pairwise disjoint rising blocks in $[0,N)$. Adjacent
blocks are allowed, and $M=0$ if there is none. There is an
absolute constant $C>0$ such that every such segment satisfies
$$
 N\le C L^2\frac{(\ln L)^{8.12}}{(\ln\ln(2L))^3},
 \qquad L=2+\log_2 x+M .
$$
The denominator is positive throughout $L\ge2$, including $x=1$,
$M=0$. In particular $N\ll L^2(\ln L)^{30}$.

## What it says

The affine slope on each rising block exceeds three. On an
escaping orbit the disjoint count must grow without bound.

## What it does not give

This count imposes no fixed upper bound on the lengths of the
selected blocks. It does not decide whether any orbit escapes.

## What was on file and what is new

L13910 counts low visits using minimal excesses with restrictions
on their lengths and starting values. Here the unrestricted count
controls the length of the entire segment. The score
$J_i-\lambda i$, where $J_i$ counts odd steps before $i$,
has range greater than one by a specified
amount on every long enough local block, even with repetitions.
Distinctness bounds the correction in the height formula when
combining blocks on the segment.

## Standing

Proved, tier 0. The bound is Theorem G(3) at
`theorem_g_orbits_that_do_not_repeat` in
`paper/parts/front_matter/introduction.tex`. The
[[theory/g2_divergence/L14152_segment_length_from_disjoint_rising_blocks/_proof|proof]]
uses the harmonic sum for the height correction, where the
manuscript uses the uniform bound for distinct sites. The
formal proposition `Segments.FewRisingBlocks` states the
consequence with power $30$.

**Dependency roles.** In
`paper/parts/p05_non_reaching_orbits/rising_blocks.tex`,
`lem_irrationality_log3_2` supplies the lower bound on the
linear form. It controls a rotation grid, separates exponents
and bounds the value of each factor from below. We derive
the estimate for signed coefficients by the method of
[[theory/models_computation/L10895_finite_binary_recurrence_height/_proof|the proof of L10895]]
without assuming its binary result. Choosing the multiplicities
and primes in the determinant of `lem_rising_measure` gives the
iterated logarithm in the lower bound for Mahler measure.
L13910 is a comparison only.

## How to verify

Check that the last steps of the selected blocks meet every
allowed rise. Bound the motion required in either direction
and sum it over blocks with disjoint increments. For the range
estimate check the counts at both approximation lengths, cancel
again after specialization and compare the two Mahler measure
bounds. Count the roots lost to cancellation before recovering
the factors. Treat bounded starting exponents separately.

## Roadmap

The segment bound is proved.
