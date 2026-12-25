---
name: theory/g0_cycles/L15015_periods_in_short_intervals
desc: |
  In every interval of length H the number of distinct odd counts,
  or distinct least periods, of positive integer cycles of the shortcut map is
  o(H^(103/153)) using the paper's logarithm estimate. With only
  the finite sum of cycle gaps, the number of distinct ratios of
  period to odd count through odd count H is o(sqrt H).
tags: []
sources: []
id: L15015
statement: |
  For each positive integer cycle C of the shortcut map T other than
  {1,2}, let l_C be the least period and k_C its number of odd
  sites. Let P be the set of distinct (k_C,l_C), theta=log_2 3,
  lambda=log_3 2. For H tending to infinity,
  #{l/k:(k,l) in P, k<=H}=o(sqrt H).
  For fixed w>=2 suppose |d-lambda p|>=c |p|^(-w) with c>0
  for all integers d,p with p nonzero. Uniformly in intervals
  I of length H, the numbers of pairs in P with k in I or with
  l in I are both o(H^(w/(w+2))). In particular the exponent
  is 133/153 using the effective measure in L328 or 103/153
  using the estimate at w=4.12 in the paper. No multiplicities
  of cycles with a common pair are counted. [map: shortcut T]
status: proved
tier: 0
depends_on: [L3, L328, L13628]
created: 2026-12-24T11:34:59Z
updated: 2026-12-24T11:34:59Z
---

# theory/g0_cycles/L15015_periods_in_short_intervals

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15015_periods_in_short_intervals/_proof|_proof]]: Place the pairs with small cycle gaps in a parallelogram.
A triangulation gives a square root bound except on a line.
The arithmetic of its primitive direction controls that case.

***

**The sum of the gaps between periods and their critical
values limits the number of distinct least periods in any interval.**

## Statement

For every positive integer cycle other than $\{1,2\}$ let $\ell$ be
its least period and $k$ its number of odd sites. Put the distinct
pairs $(k,\ell)$ in $\mathcal P$. Then

$$
 \#\{\ell/k:(k,\ell)\in\mathcal P,\ k\le H\}=o(\sqrt H).
$$

If $|d-p\log_3 2|\gg|p|^{-w}$ for integers $d,p$ with $p\ne0$
and fixed $w\ge2$, the count of pairs with either specified
coordinate in an interval of length $H$ is $o(H^{w/(w+2)})$,
uniformly in the interval. The exponent is $103/153$ with the
paper's estimate $w=103/25$.

## What it says

Even when the interval moves much faster than its length,
only a vanishing fraction of the possible odd counts can occur.
The same holds for least periods. For ratios we count from zero.
The square root estimate for ratios uses no irrationality measure.

## What it does not give

The counts do not bound how many cycles have the same pair.
The asymptotic estimates do not decide whether another cycle exists.

## What was on file and what is new

[[theory/g0_cycles/L13497_odd_step_count_sparsity/_index|L13497 bounds the number of different odd counts by separating consecutive counts]]
under a finite verification hypothesis. The
[[research/consequences_of_joined_claims|deduction from the collective cycle margin]]
removes that hypothesis with exponent $133/143$. Here we use
area and control only the collinear case by the logarithm
estimate. With the same exponent $13.3$ in that estimate the
resulting power is $133/153$.

## Standing

Author-recorded proof, tier 0.

**Dependency roles.**
[[theory/g0_cycles/L3_cycle_product_identity/_index|L3 gives positivity of the gap]]
and [[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628 (1a) gives its summability]],
using the finite arithmetic specified there.
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the effective exponent for the linear form]].
The stronger specialization uses `lem_irrationality_log3_2`
in `paper/parts/p05_non_reaching_orbits/rising_blocks.tex`.
The paper proves the same sparsity bound in
`cycles_periods_interval` from its own total gap estimate.

## How to verify

Check the order of the two limits and the primitive direction
on a line. In the ratio count include the origin so that the
selected points cannot all lie on a line.

## Roadmap

- [x] Count pairs and ratios using summability.
- [ ] Bound the multiplicity at a fixed pair of counts.
