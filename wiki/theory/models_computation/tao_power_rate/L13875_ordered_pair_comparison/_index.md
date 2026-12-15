---
name: theory/models_computation/tao_power_rate/L13875_ordered_pair_comparison
desc: |
  At a common date proportional to the input length or later,
  the law of two unequal shortcut states at fixed initial spacing
  agrees to leading order with a multiple of the adjacent law.
  This does not determine the mass left at that date.
tags: []
sources: []
id: L13875
statement: |
  On positive integers take T(2x)=x and T(2x+1)=3x+2.
  Let J_t(x) count odd departures before date t. For each fixed
  positive integer p the limit b(p) of the average of
  |J_t(x+p)-J_t(x)| over 1<=x<=2^t as t tends to infinity
  exists and lies in [1,infinity). Take x uniform on the
  integers in [2^k,2^(k+1)). Write nu(p,h) for the law of
  (T^h x,T^h(x+p)) restricted to unequal coordinates, keeping
  the original mass. Let rev interchange coordinates and let
  ||.||_1 sum absolute masses. For every fixed c>0, uniformly
  in integer h>=ck as k tends to infinity through positive
  integers, both ||b(1)nu(p,h)-b(p)nu(1,h)||_1 and
  ||nu(p,h)-rev nu(p,h)||_1 are o(1/sqrt(k)).
  [map: shortcut]
status: proved
tier: 0
depends_on: [L13744]
created: 2026-12-15T04:29:29Z
updated: 2026-12-15T04:29:29Z
---

# theory/models_computation/tao_power_rate/L13875_ordered_pair_comparison

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13875_ordered_pair_comparison/_proof|_proof]]: Read fair low bits up to a large gap in odd counts. Remove
a residue condition, compare shifted intervals and use
the two equally likely exit signs.

***

**For two starts a fixed distance apart, the entire ordered law
on unequal outputs agrees with a multiple of the adjacent law up
to an error smaller than $1/\sqrt{k}$.** Swapping the two outputs
also changes the law by less than this order.

## Statement

Use the positive shortcut map $T(2x)=x$, $T(2x+1)=3x+2$. Let $J_t(x)$
count odd inputs at dates $0,\ldots,t-1$. For each fixed integer
$p\ge1$ the limit
$$
 b(p)=\lim_{t\to\infty}2^{-t}\sum_{x=1}^{2^t}|J_t(x+p)-J_t(x)|
$$
exists and satisfies $1\le b(p)<\infty$.

For uniform integral $x$ in $[2^k,2^{k+1})$, write $\nu_{p,h}$ for
the law of $(T^h x,T^h(x+p))$ restricted to unequal coordinates,
with its original mass. Let $\nu^\top$ interchange the coordinates
and let $\|\cdot\|_1$ denote the sum of absolute masses. For each
fixed $c>0$, uniformly over integers $h\ge ck$ as the positive
integer $k$ tends to infinity,
$$
 \sqrt{k}\,\|b(1)\nu_{p,h}-b(p)\nu_{1,h}\|_1\to0,\qquad
 \sqrt{k}\,\|\nu_{p,h}-\nu_{p,h}^{\top}\|_1\to0.
$$

## What it says

The estimate is uniform over tests on both outputs bounded by one
in absolute value and zero on equality. The test can be chosen
separately at each date and scale. For instance,
given a binary label $f$, let $D_{p,h}$ be the probability that the
outputs have different labels. Then
$$
 b(1)D_{p,h}-b(p)D_{1,h}=o(1/\sqrt k)
$$
uniformly in $f$ and the indicated dates. To test arrival at one
by date $h+1$, label the states at $h$ by membership in $\{1,2\}$.

## What it does not give

The errors are absolute. Dividing by the mass of unequal pairs
requires a separate lower bound on that mass. The comparison gives
no lower bound on disagreement about eventual arrival at one.
The spacing is fixed, and both paths use the same clock.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744(b1)]]
bounds the probability that two trajectories have not yet met with
equal odd counts. The bound for fixed spacings is of order $1/\sqrt{k}$.
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_index|L13794]]
compares the count and state of one start across residue classes
at error $o(1)$ above its time threshold for the prescribed moduli.
The difference polynomial in
[[theory/models_computation/tao_power_rate/L13862_polynomial_pairs_with_equal_leading_terms/_index|L13862]]
has positive degree. Here the difference is constant. The comparison
retains both exact states at once, with error $o(1/\sqrt{k})$.
It determines a relative factor without an asymptotic formula for
the absolute mass.

## Standing

Proved, tier 0, recorded by Plasma AI. The proof was derived from
the fair pair dynamics. Independent Astra readers checked the
progression calculation, the changes of interval, the stopped
limits and the use of arbitrary ordered tests.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744(b1)]]
supplies the absorption bound on affine pairs and the bound for
translations on complete periods. The other comparisons supply
no premise. No assumption on the density of any basin or on
correlations of two labels is used.

## How to verify

Check the exponent difference when the two tracks exchange order.
In the progression comparison use the same quotient for both
coordinates. Take the interval limits before stopping at a large
gap. Verify that the displacement between two coupled intervals
stays fixed and that the two signs at the gap have the same mass
before any conditioning on the input.

## Roadmap

- [x] Compare all fixed spacings to spacing one on a single octave.
- [x] Control reversal for arbitrary ordered tests.
- [ ] Independent adversarial verification for tier 1.
- [ ] Bound the absolute mass of disagreement on eventual arrival.
