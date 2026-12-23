---
name: theory/g0_cycles/L14359_stationary_gaps_after_adjacent_swaps
desc: |
  If one least lap of an extra positive cycle comes from disjoint
  adjacent swaps of mechanical odd gaps, both directions occur and
  strictly between 9.54% and 70.44% of the original ones stay put.
  The intermediate fractions remain open.
tags: []
sources: []
id: L14359
statement: |
  Use T(2x)=x and T(2x+1)=3x+2 on the positive integers.
  Take any cycle other than {1,2} with least T-period p and
  q odd sites. Let g_i be the numbers of T-steps from each
  odd site to the next in one least lap, indexed cyclically.
  For any real w let b_i=floor((i+1)p/q+w)-floor(i p/q+w)
  for i modulo q. Suppose the g_i are obtained from the b_i
  by swapping a set of pairwise disjoint cyclic adjacent
  pairs 12 or 21. Then gcd(p,q)=1, q>2^16777216 and the
  largest odd site is less than 3.56 times the least.
  Both directions 12 to 21 and 21 to 12 occur. There are
  2q-p>0 original entries b_i=1. If H of them are in no
  swapped pair, then 0.0954 < H/(2q-p) < 0.7044.
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L13505
  - L13713
  - L13714
  - L13774
created: 2026-12-23T00:49:11Z
updated: 2026-12-23T01:03:31Z
---

# theory/g0_cycles/L14359_stationary_gaps_after_adjacent_swaps

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L14359_stationary_gaps_after_adjacent_swaps/_proof|_proof]]: A phase cell makes ordered differences of correction vectors
distinct. Sampling two starts with the same selected moves then
bounds the entropy of the remaining differences.

[[theory/g0_cycles/L14359_stationary_gaps_after_adjacent_swaps/evidence/_index|evidence/]]: Exact counts for chains of two or three original ones and rational
logarithm bounds for both stationary fractions.

***

**Every representation by disjoint adjacent swaps must leave
strictly between 9.54% and 70.44% of the original unit gaps in
place. Both directions of motion are required.**

## Statement

On positive integers use $T(2x)=x$ and $T(2x+1)=3x+2$. Consider
a cycle other than $\{1,2\}$ with least shortcut period $p$ and
$q$ odd sites. Its cyclic gap word $g_i$ lists the numbers of
shortcut steps between successive odd sites. For any real phase
$\omega$ start with the mechanical word
$$
 b_i=\lfloor(i+1)p/q+\omega\rfloor-\lfloor ip/q+\omega\rfloor,
 \qquad i\in\mathbb Z/q\mathbb Z.
$$
Suppose a set of disjoint adjacent exchanges of unequal entries
transforms $b$ into $g$. This includes exchanges across the end
of the lap. Then $\gcd(p,q)=1$, $q>2^{16777216}$ and the largest
odd site is less than $3.56$ times the smallest.

Both $12\to21$ and $21\to12$ must occur. The original gaps are
ones and twos with $2q-p>0$ ones. If $H$ of these ones belong
to no exchange, then
$$
 0.0954<\frac{H}{2q-p}<0.7044 .
$$

## What it says

The denominator counts the unit gaps before the exchanges. The
conclusion applies separately to every phase and representation.
It excludes moving every one, keeping every one still and moving
an arbitrary subset in only one direction.

## What it does not give

The intermediate proportions remain possible under this test.
No realization of them is asserted. The count uses disjoint
exchanges on a least lap. It gives no general exclusion of extra
cycles or of escaping trajectories.

## What was on file and what is new

[[theory/models_computation/unit_return_trace/L8158_mechanical_edit_exclusion/_index|L8158 excludes sparse exchanges]]
and L11666 treats one or two disjoint changes from $12$ to $21$
under an explicit logarithmic inequality. L14154 concerns
concatenations of two neighboring lower mechanical words with
denominators of the same sign. Here there is no prior bound on
the number of exchanges and the proportion bounds hold at every
period under the inputs below.

The comparison covered ledger entries on mechanical words,
exchanges and cycle spread, and the equal-sum argument in
L13505 Section 11 and the signed-difference argument in L13714(c).
The proof here identifies ordered pairs of distinct starts from
their differences in one phase interval. Two starts conditioned
to agree on selected chains then give an entropy bound for the
remaining moves. This comparison makes no priority claim.

## Standing

Proved at tier 0 by Plasma AI. The proof comes from working
arguments on mechanical gap words and conditional sampling.
Two independent Astra readers, distinct from the writers and the
card author, checked the period range, pair identification and
conditional count. The Astra card author derived the
[proof](_proof.md) and recomputed the chain sums and bounds.
These readings confer no further verification tier.

**Dependency roles.**
[[theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/_index|L13714(d2) and (c1)]]
give the binary minimum bound and exclude the finite period range.
[[theory/g0_cycles/L13713_correlated_pair_all_alphabet_cycle_spread_and_denominator_moments/_index|L13713(d2)]]
supplies the all-period spread bound against moves in only one
direction.
[[theory/g0_cycles/L13774_mantissa_rank_structure_of_a_cycle/_index|L13774(A)]]
gives coprimality at spread below eight.
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505(b)]]
bounds the minimum from above, giving the window length after
multiplication by the spread. All four results are used at tier 0.
Their proofs, underlying inputs and finite certificates are taken
as stated.

## How to verify

Check the centered heights across the seam and apply the spread
bounds to the odd sites. Check divisibility at the end of the
window, then the integer step backwards and irreducibility.
Finally check that the common choice of chains is made before
drawing the two starts and that the diagonal contribution in
the entropy bound is included. The
[[theory/g0_cycles/L14359_stationary_gaps_after_adjacent_swaps/evidence/_index|exact arithmetic checks]]
cover the local pattern sums and the strict numerical margins.

## Roadmap

The stated restrictions are complete. Excluding the remaining
swaps would require another constraint on the simultaneous moves.
