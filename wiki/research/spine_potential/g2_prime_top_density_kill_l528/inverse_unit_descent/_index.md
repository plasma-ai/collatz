---
name: research/spine_potential/g2_prime_top_density_kill_l528/inverse_unit_descent
title: Ordered inverse descent and actual endpoint supply
desc: |
  Least-positive-seed inverse coalescence for L528: exact positive guards,
  first-arrival side branches, conditional completeness of fair search,
  and complete-forest counterexamples to greedy endpoint policies.
tags: []
sources: []
created: 2026-10-26T05:40:00Z
updated: 2026-10-26T05:40:20Z
---

# Ordered inverse descent and actual endpoint supply

[[research/spine_potential/g2_prime_top_density_kill_l528/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/inverse_unit_descent/controls|controls]]: Exact inverse guards for 3x-1 and 5x+1, finite control scope,
integer-ray summability and the limited role of a bounded-ancestor height window.

[[research/spine_potential/g2_prime_top_density_kill_l528/inverse_unit_descent/evidence/_index|evidence/]]: Exact positive replay, complete smaller-start forests and finite inverse-graph exhaustion.

[[research/spine_potential/g2_prime_top_density_kill_l528/inverse_unit_descent/policy_failures|policy_failures]]: Exact branch-loss witnesses, endpoint and side-aware repairs, minimum
connecting heights, and early-arrival controls for positive inverse descent.

***

**Target and standing.** The target is
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528's exclusion of a divergent positive orbit with cofinal bounded-depth pd checkpoints]].
It remains open. The finite-prefix consumer and conditional search
completeness below are proved at author standing. The actual-endpoint
supplier is open at the full strength of L528. No globally bounded-depth
divergent class is excluded, and no weaker keystone classification is claimed.

This route tests the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/mixed_inverse_height/_index|ordered-unit literal inverse policy]]
against the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/unequal_coalescence/_index|unequal-time coalescence interface and retained endpoint forests]].
Its inverse interruptions and intermediate heights may be unbounded.
The retained failures distinguish faulty search choices from the missing
existence theorem. All results here are author-recorded; finite experiments
establish no independence, density law, or divergence theorem.

## Exact end-to-end sketch

Use the positive shortcut map T(x)=(3x+1)/2 on odd x and T(x)=x/2 on
even x, with d(x)=v2(x+1). A point x is present-dominated, or pd, when
`3d(T^i(x))-2i <= 3d(x)` for every i>=0. H2 means that for some finite
V, pd points of depth at most V occur beyond every index of the orbit.

1. **Finite-prefix transport — proved.** If T^a(m)=T^b(n), their forward
   tails agree. Unboundedness agrees. Being pd and having depth at most V
   depend only on the point and its own future, so cofinal occurrence
   agrees as well. No bound on the depths of the prefix from m is needed.
2. **Least-seed consumer — proved.** From a hypothetical divergent H2
   orbit take the least positive integer n in its coalescence class.
   By transport, n is divergent H2. Put y_k=T^k(n). Every positive
   ancestor of every y_k is at least n. In particular y_k>n for k>0.
3. **Actual-endpoint supply — GAP 1, open.** Use this same n, its
   positive integer trajectory and H2 recurrence to construct finite a,k
   and an ordinary positive m<n with T^a(m)=y_k. Divisibility, positivity,
   the actual forward endpoint and height below the original n must hold
   simultaneously. Descent below y_k alone is insufficient.
4. **Contradiction — proved conditional on GAP 1.** Transport puts m in
   n's coalescence class, contradicting its leastness.

The elementary exclusions in step 2 give n odd, n=3 modulo 4, and
n not 2 modulo 3. An even n descends by halving; n=1 modulo 4 with
n>1 descends in two steps to (3n+1)/4; n=2 modulo 3 has the smaller
odd ancestor (2n-1)/3. The orbit of a divergent positive integer is
injective: a repeated value would make its future periodic and bounded.
An injective sequence of positive integers tends to infinity, since
each finite interval contains only finitely many of its terms.

The supplier on hypothetical least divergent H2 seeds is equivalent to
L528. If L528 holds, the supplier is vacuous. If L528 fails, step 2
constructs a seed for which the asserted smaller ancestor is impossible.
This equivalence does not refute a minimum-counterexample method; it
identifies the strength of its remaining input. No formal-tape supplier,
height estimate, alignment theorem or rational-seed coverage is imported.

## Inverse blocks and ordinary integrality

For j>=1 define

```text
I_j(y) = 2^j ((2y+1)/3^j) - 1,    with guard 3^j | 2y+1;
I_0(y) = 2y.
```

The whole quotient (2y+1)/3^j is a positive odd integer. Hence the
recovered start is positive, has d(I_j(y))=j, and undergoes exactly j
odd steps followed by an even step to y. For an odd x, the identity
`T(x)+1=3(x+1)/2` decreases its depth by one until that even step.
This proves the actual parity word `1^j0`, not just an affine identity.

The full one-step inverse graph has the even child 2y and, precisely
when y=2 modulo 3, the odd child (2y-1)/3. A multiple of three has
only doubling ancestors. Pruning such a child above n is sound, but
being a ternary unit does not ensure an ancestor below n.

In a calibration with a prefix depth cap B, enforce j<=B and check
all included vertices. A general H2 prefix carries no such cap. A
block word necessarily ends in an even step. Any actual merger can
be extended through a future even step, since every positive integer
has finite initial odd-run length d(x). The extended prefix splits
into these blocks. The grammar restriction can therefore be removed
by a justified endpoint extension; that does not repair greedy choices
within the grammar.

## Arrival through the actual side branch

Let U_n be the union of all ordinary forward orbits of the finite set
of starts 1,...,n-1. If K>0 is the first index with y_K in U_n and
y_K>=n, a smaller witness cannot enter through y_(K-1): that would
already put y_(K-1) in U_n. Its final predecessor must be

```text
r_K = 2y_K                 if y_(K-1) is odd;
r_K = (2y_K-1)/3           if y_(K-1) is even and y_K=2 mod 3.
```

At such a first arrival the indicated alternate predecessor exists
and lies in U_n. The precise theorem is
[[theory/g2_divergence/L4200_first_arrival_side_branch/_index|L4200's first-arrival side-branch decomposition]].
For an injective ray its coalescence class is the disjoint union of
the strict forward ray, the ancestors of n, and the ancestors of its
defined side roots. The forward ray itself must be included in that
identity. In the least-seed application all its strict future values
are above n, so any smaller witness would lie in an ancestor basin.

This is a justified use of the original forward trajectory. It does
not show that any side basin intersects [1,n). H2 is so far used only
to transport the divergent class across a merger. Its shallow-pd
recurrence has supplied no such intersection, including in the case
of unbounded depth excursions.

## Search completeness and its exact limit

At stage s, compute y_0,...,y_s and enumerate every legal inverse word
of length at most s from each endpoint. Each stage is finite. If
T^a(m)=y_k with 0<m<n, a stage s>=max(a,k) finds it and exact forward
replay validates it. This proves **conditional completeness**. Equivalently,
dovetail complete finite inverse graphs with height ceilings tending
to infinity over the actual endpoints: every finite witness has
finite height. When n has no smaller ancestor at index zero, searching
the side roots suffices for any first arrival above n.

The [[research/spine_potential/g2_prime_top_density_kill_l528/inverse_unit_descent/policy_failures|exact policy tests]]
show why literal greed, full-graph greed, successive endpoint selection,
side-aware greed and a fixed ceiling 64y do not supply this completeness.
Fair backtracking repairs those search defects. It gives no termination
theorem on a hypothetical divergent H2 input, where the existence of a
successful endpoint is precisely GAP 1.

## Where the attempted supplier stops

The
[[theory/g2_divergence/L4201_capped_early_arrival_obstruction/_index|whole-depth-two example L4201]]
has thirteen genuine shallow pd checkpoints before first descent and
no smaller ordinary ancestor at any earlier endpoint. Other controls
have long pre-descent dwell at moderate height. These finite convergent
examples refute the stated early-endpoint rules; they do not refute a
divergence-specific supplier or all adaptive endpoint rules.

The [[research/spine_potential/g2_prime_top_density_kill_l528/inverse_unit_descent/controls|signed, quinary and summability controls]]
expose the other missing input. Every divergent integer ray has a
finite sum of `(n/y_k)^alpha` when alpha>1, so a proof demanding
divergence of the squared generic-hazard sum cannot work on its target.
Reentry below the smaller bounded forest's maximum also need not be
membership in that forest. No phase-sensitive, coefficient-three
lower bound on actual endpoint supply has been proved.

**Post-mortem.** Exact replay and fair search settle the conditional
controller problem. Enlarging a search budget does not address the
remaining existence quantifier. The open input is a new theorem
coupling shallow-pd recurrence of this one positive integer orbit to
an ancestor of an actual side root below the original n. No surviving
supplier mechanism is obtained by the greedy, endpoint, backtracking,
dwell or reentry repairs retained here. This is a limit of these
attempts, not an impossibility theorem for inverse coalescence.
