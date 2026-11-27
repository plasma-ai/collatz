---
name: theory/g2_divergence/L4918_formal_pd_future_minimum_countertapes/_proof
title: Proof of L4918
desc: |
  Complete author argument with explicit scope, original prices and finite controls.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Proof of L4918

***

**Standing.** Author-recorded arguments and finite exact checks, without independent review or Lean verification. The sourcewise L528 supplier remains open. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/evidence/_index|The evidence page states the computational scope]].

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/_index|the unweighted prefix model]]; all prices refer to the original coefficients.

## Shallow pd anchors need not meet future minima in the formal domain

For an ordinary DIV orbit, future minima are cofinal. They have even states, and an E predecessor of one
is also a future minimum. The logarithmic ballot lower bound is recorded in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/scalar_selection/dual_controls|the future-minimum dual calculation]]. It does not force a deficient prefix.

Consider the proposed implication:

    cofinal shallow pd anchors + real growth
      => cofinal shallow pd anchors among future minima.          (FM)

Here is an explicit aperiodic formal counterexample. Index stages by j>=0,
and put h_j=12+floor(j/16). Choose integers N_j in [h_j,h_j+10] and k_j>=1
so that

    9/8 <= r_j=(3/2)^h_j*(9/8)^N_j/2^(k_j+1) <= 5/4.

The existence needs only a finite rational cover, not an unproved
equidistribution assertion: for any normalized phase t in [1,2], one of
t*(9/8)^q/2^m, 0<=q<=10, lies in [9/8,5/4]. The exact covering
intervals are in the regenerated `formal_controls.json` output and the checker verifies their
overlaps and endpoints. Apply this cover to N=h_j before choosing q.

Concatenate the words

    B_j=E^h_j C (EEC)^N_j C^k_j.                    (FM1)

On a positive REAL starting value Y_0=2^16, driven by this word rather
than by integer parity, the stage recurrence is

    Y_(j+1)=r_j Y_j+b_j,
    b_j=1+((9/2)(9/8)^N_j-5)/2^k_j,
    0<b_j<2.

Thus Y_j<Y_(j+1)<(3/2)Y_j and Y_j grows at least as (9/8)^j.
Every interior stage value is strictly above its endpoint Y_(j+1):
the first E gives (3/2)Y_j, the first C after h_j E's remains well above
that, the EEC block minima increase, and the final C run decreases to
Y_(j+1). Consequently the ONLY future minima are the stage starts.
Their word depths h_j tend to infinity.

Nevertheless the start A_j of (EEC)^N_j is a globally pd depth-two
anchor. All intervening depths are at most two. The next high run is at
distance 3N_j+k_j from A_j, so its depth h_(j+1) obeys the pd cone.
For later high runs, distances increase by at least 3h per stage while
the depth grows by at most one; the cone continues to hold. Interiors
of those high E runs only decrease depth. Hence (FM1) has cofinally many
depth-two pd anchors and has no bounded-depth future-minimum subsequence.

This example even satisfies the elementary depth-size constraint
2^h_j<=Y_j, since (9/8)^16>2 and Y_0>=2^12. That constraint alone does
not restore the intersection. Forty stages, 2,984 letters, and all their
cone and minimum comparisons were checked exactly.

Every finite prefix has an ordinary positive integer realizer: lift its
unique residue modulo 2^length. For the first 180 letters, the checker
constructs an explicit 181-bit source and verifies every branch and all
three stage comparisons. The later word of that integer is unrestricted.

**Exact scope:** (FM) is false if deduced only from the formal word, the
pd cone and a positive growing real realization. The real trajectory
above and the infinite tape's two-adic source are not identified with one
ordinary integer. The corresponding integer-specific intersection
statement remains unknown here. This is not a target counterexample.

**Post-mortem:** retrying the same cone argument cannot fix (FM). One must
use information tying the real trajectory to its ordinary integer source,
or avoid demanding an intersection. The next subsection tests the latter
repair by granting an intersection outright.

## A shallow-minimum intersection does not force a deficient prefix

Consider the aperiodic formal tape formed from

    A_j=(EEC)^(j+4) EC,             j>=0.           (FM2)

Every E run is of length at most two. Every stage start is a depth-two
pd point. Every homogeneous prefix multiplier within a stage is at least
one: the only possible smaller endpoint is the last EC, and even there

    (3/4)(9/8)^(j+4) >= (3/4)(9/8)^4 > 1.

The positive affine deposits only increase the real states. Stage starts
are therefore cofinal future minima on every positive driven real
trajectory, and those trajectories diverge. No prefix starting at any of
these minima has E-density below 1/log2(3), much less below the slightly
smaller necessary ballot bound for a large integer minimum.

The increasing gaps between the single-E blocks make the tape aperiodic.
Ten stages and 275 homogeneous prefix inequalities were checked exactly.
An ordinary positive integer realizing that 275-letter prefix is retained
and all its finite steps stay above its start. Again no infinite positive
integer realization is claimed.

Thus adding the desired shallow-minimum intersection does not make a
purely wordwise deficient-prefix assertion true. Integrality is the missing
input in this repaired route too. Restricting to BR2 alone leaves the
problem of excluding one positive integer that remains in the allowed
branch region forever; no finite survival count or entropy calculation
provides that exclusion.

## The full bounded-run entropy calculation

The blocks in the depth-at-most-two model are
C, EC and EEC. With critical E density
rho=1/log2(3), mean E-run length is

    mu=rho/(1-rho)=1.709511291... .

If p_i is the frequency of E^i C, then p_2>=mu-1=0.709511291...,
so that necessary proportion survives. But the maximum entropy at that
mean uses p_i proportional to x^i, i=0,1,2, where

    x=(mu-1+sqrt((1-mu)^2+4(2-mu)mu))/(2(2-mu)).

The maximizing probabilities are approximately
(0.048927...,0.192634...,0.758438...), and entropy per letter is
0.359193... . Restricting to p_0=0 instead gives 0.320851... .
Only the exact displayed formulas are used; these decimal values are
illustrative. The maximizing-mean formula follows from
the usual elementary constrained concavity calculation, not an imported
estimate. Even the corrected entropy is a word-count exponent only.
It yields no maximum survival/log-height bound for the specified integer.

**Post-mortem:** the geometric future-minimum repair and its bounded-run
version both need ordinary-source arithmetic. These countertapes prevent
calling either geometric ingredient a proved bridge. They do not establish
that every possible proof must use equidistribution or large deviations.
An arithmetic bridge of another kind remains allowed.
