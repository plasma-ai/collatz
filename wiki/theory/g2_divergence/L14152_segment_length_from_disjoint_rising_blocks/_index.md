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
  N<=C L^2 (ln L)^30. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-20T04:42:23Z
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
             N\le C L^2(\ln L)^{30},\qquad L=2+\log_2 x+M .
$$

## What it says

The affine slope on each rising block exceeds three. On an
escaping orbit the disjoint count must grow without bound.

## What it does not give

This count imposes no fixed upper bound on the lengths of the
selected blocks. It does not decide whether any orbit escapes.

## What was on file and what is new

L13910 counts low visits using minimal excesses with restrictions
on their lengths and starting values. Here the unrestricted count
controls the length of the entire segment.

## Standing

Proved, tier 0. The accompanying paper states Theorem G(3) at
`theorem_g_orbits_that_do_not_repeat` in
`paper/parts/front_matter/introduction.tex`. The
[[theory/g2_divergence/L14152_segment_length_from_disjoint_rising_blocks/_proof|proof]]
combines the local variation estimate with a disjoint selection
of blocks.

**Dependency roles.** In
`paper/parts/p05_non_reaching_orbits/rising_blocks.tex`,
`lem_irrationality_log3_2` supplies the displayed lower bound
for the local estimate `prop_rising_strip_motion`. The latter
uses the
[[../library/khinchin_continued_fractions/theorem_2|determinant identity]],
[[../library/khinchin_continued_fractions/theorem_8|alternation]] and
[[../library/khinchin_continued_fractions/theorem_9|error bound]]
for consecutive convergents to $\lambda$. The library has checked
these statements. L13910 is a comparison only.

## How to verify

Check the spacing and denominator bounds in the local estimate.
In `prop_rising_strip_variation` check that the last steps of the
selected blocks meet every allowed rise and that the constant is
uniform in the length cutoff. Take the limit at fixed $N$.

## Roadmap

The segment bound is proved.
