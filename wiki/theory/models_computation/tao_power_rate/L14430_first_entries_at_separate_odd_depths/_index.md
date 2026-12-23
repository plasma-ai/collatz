---
name: theory/models_computation/tao_power_rate/L14430_first_entries_at_separate_odd_depths
desc: |
  Sum the peak reciprocal weights of first entries over odd targets,
  each at its own odd depth, even after taking power 0.906311.
  A finite set needs only one logarithmic depth of injectivity.
  The bound allows a persistent visitor on an escape.
tags: []
sources: []
id: L14430
statement: |
  On positive integers use T(2u)=u, T(2u+1)=3u+2. On positive
  odd x put g(x)=v_2(3x+1), Sx=(3x+1)/2^g(x). For a set Y of
  positive odds and y in Y let L_Y(y) be the supremum over
  integers j>=0 of the sum of 1/x over positive odd x with
  S^j x=y and S^h x outside Y for all 0<=h<j. For every real
  p>=0.906311 there are constants C_p,B_p>0 such that
  sum_(y in Y) L_Y(y)^p <= B_p if S^i is injective on Y for
  every i>=0. For 1<=M=|Y|<infinity it suffices that S^L be
  injective on Y at L=ceil(C_p log_2(2M)).
  For j>=0 put R_j(y)=sum_(S^j x=y) 3^j 2^(-sum_(h<j) g(S^h x))
  over all positive odd x, and b_j(y)=3 2^(-g(y)) R_j(y)/R_(j+1)(Sy).
  For each positive v prime to six with y_i=S^i v tending to
  infinity, sum_(i>=0) (sup_(k>=i) (1-b_k(y_i)))^p is finite.
  Use the finite-place rational Subspace Theorem and the three
  integer vector checks of L14098. For the L_Y bound alone
  these inputs can be omitted for p>H_2(1/log_2 3), where H_2
  is binary entropy in bits.
  [map: shortcut T and odd return S]
status: proved
tier: 0
depends_on: [L13779, L13889, L14098, L14158, L14169]
created: 2026-12-23T03:04:30Z
updated: 2026-12-23T05:28:36Z
---

# theory/models_computation/tao_power_rate/L14430_first_entries_at_separate_odd_depths

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14430_first_entries_at_separate_odd_depths/_proof|_proof]]: Cut at the first minimum of tilted height over the whole future.
A bound for inverse paths with a prescribed loss pays for the
distance from a first entry to a later minimum.

***

**One can choose a different odd depth for each target and still
sum the first-entry weights to a power below one.**

## Statement

On positive integers take $T(2u)=u$ and $T(2u+1)=3u+2$. On positive
odd integers write
$$
 g(x)=v_2(3x+1),\qquad Sx=\frac{3x+1}{2^{g(x)}},\qquad
 H_j(x)=\sum_{h=0}^{j-1}g(S^h x).
$$
Thus $H_j$ counts shortcut steps during $j$ odd returns. All source
sums below run over positive odd integers, including multiples of
three. All dates are nonnegative integers. Use binary logarithms.

For a set $Y$ of positive odd integers and $y\in Y$ put
$$
 L_Y(y)=\sup_{j\ge0}
   \sum_{\substack{S^j x=y\\S^h x\notin Y\ (0\le h<j)}}\frac1x .
$$
This includes $1/y$ at depth zero. For every real $p\ge0.906311$
there are $C_p,B_p>0$ such that
$$
                       \sum_{y\in Y}L_Y(y)^p\le B_p                 \tag{1}
$$
whenever every $S^i$ is injective on $Y$. If $1\le M=|Y|<\infty$,
it suffices that $S^L$ be injective on $Y$ for
$L=\lceil C_p\log(2M)\rceil$.

For a positive odd site $y$ define
$$
 R_j(y)=\sum_{S^j x=y}3^j2^{-H_j(x)},\qquad
 b_j(y)=\frac{3\,2^{-g(y)}R_j(y)}{R_{j+1}(Sy)} .
$$
Here $R_0=1$. The ratio gives the fraction of the slope sum
at $Sy$ arriving through $y$ on the last return.
For each fixed $v$ prime to six with $y_i=S^i v\to\infty$,
$$
             \sum_{i\ge0}\left(\sup_{k\ge i}(1-b_k(y_i))\right)^p
                         <\infty .                                 \tag{2}
$$
The bound in (2) may depend on $v$.

The exponent range uses the finite-place rational Subspace
Theorem and the three integer vector checks of L14098.
For (1) alone one can omit these inputs if $p>H_2(1/\log 3)$,
where $H_2(u)=-u\log u-(1-u)\log(1-u)$.

## What it says

Neither invariance of $Y$ nor a cutoff on the starts is required.
The finite test allows later mergers and places no bound on the
depths in the suprema. For a simultaneous example take
all odd cycle sites and one odd forward orbit from each escaping
component. Here two starts belong to the same component if their
orbits meet, possibly at different dates. Each individual list
has injective iterates and different components stay disjoint.

For every $a>0$ at most $B_p a^{-p}$ targets have $L_Y(y)\ge a$.
On a fixed escaping orbit (2) controls all the alternative last
edges together, uniformly over depths $k+1\ge i+1$ at $y_{i+1}$.

## What it does not give

One source can keep contributing at successive points of its own
orbit. It has only one first entry into a given set. The estimate
forces no lower bound on the competing weight at late edges and
excludes neither escape nor an additional cycle.

## What was on file and what is new

L13905 treats first entries under shortcut injectivity with a
starting octave and a prescribed difference of departure counts.
L13909 bounds the cost of a finite tree for an invariant target
set. L14003 Section 4 sums changes with shortcut time on escaping
orbits. L14169 gives a limit at one odd target, and L14199 gives
joint local limits for shortcut time and odd count. Here (1)
sums over targets after pooling all starting sizes and shortcut
times at each odd depth. It tests injectivity on the odd clock
and permits the finite test above.

## Standing

Proved, tier 0, recorded by Plasma AI. The statement and argument
come from working notes on first entries and last odd edges.
Two Astra readers examined the first-entry estimate independently
of the writer and the card's author. The card's author derived
the estimates in the [proof](_proof.md), including the endpoint
exponent, the finite test and the orbit consequence. The inputs
below are used at tier 0 without rederiving their proofs or
repeating their computations. The readings confer no higher tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779]]
bounds the remaining slope sum after an inverse prefix is fixed.
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]]
bounds the number of images at a common shortcut date with
exponent strictly below $0.906311$. Its three vector checks and
the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
enter through that image bound with zero corrections. The library
records the theorem's statement as checked.
For (2), [[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
gives positive visitor density at the fixed unit, and
[[theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth/_index|L14169]]
gives the corresponding positive limit of reciprocal mass.
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
bounds the correction product on distinct odd departures above one.

## How to verify

Check that the inverse cut includes the empty prefix and that
rounding the interval for the cut site costs at most its allowed
weight. In the later-minimum case retain both the odd distance
and the shortcut duration. Check that the bound is independent
of the entrance depth before taking suprema. For (2) check
the depth $k-i$ of the histories extended through $v$.

## Roadmap

The estimates leave open whether an escaping orbit would have
to receive a nonsummable amount of weight through other last
edges in (2). Such a lower bound at any stated power would
exclude escape.
