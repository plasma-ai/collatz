---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_half_source
title: The acquired half-source and its surviving actual branch
desc: A smaller original is available for every odd input; exact departure rules expose the remaining divergence, terminal-case and full-depth obligations.
tags: []
sources: []
created: 2026-10-27T11:20:00Z
updated: 2026-10-27T14:42:01Z
---

# The acquired half-source and its surviving actual branch

***

The target is L528. Choose a least positive divergent H2 source n if
one exists. It is odd and at least three: an even n has the smaller
same-future source n/2, and one is periodic. Every positive original whose
orbit meets n's orbit must be at least n, by the same tail invariance.
This full component minimality is stronger than requiring T^t(n)>=n.

The [[theory/g2_divergence/L4858_original_coalescent_descent/_index|coalescent descent]]
excludes all originals beginning J1^r00, J=111110111000, r>=1. In
particular the original guard of the paid G phase is excluded whatever
its later exits. The remaining problem is source-wide supply of a smaller
divergent H2 original, not the continuation of that excluded guard.
Everything below is author-recorded; no whole-target or keystone proof
is asserted.

## A smaller original with no extra acquisition guard

For every odd n>=3, fix once and for all

    h=(n-1)/2, r=v2(n+1), n+1=2^r u, u odd.

This is one ordinary positive h<n. Repeated odd-step formulas, followed
by the actual first even step, give

    z=T^r(h)=(3^(r-1)u-1)/2,
    X=T^(r+1)(n)=3z+1.                       (1)

The input clock is one step ahead. If z is odd, the next input step is
even and the next output step is odd, and their results agree. This is
L4858's 1^r00 merger. If z is even, X is odd and the input's initial odd
run has exactly one following zero. The paid original h remains fixed;
neither its divergence nor its H2 is established on this surviving branch.

## Complete first departures and paid anchors

Let q=floor(v2(z)/2). The q actual 10/00 loops take (1) to
X=3^(q+1)y+1, y=z/4^q. There are two exits. If v2(z)=2q,
then q>=1 and the actual 0/1 step gives

    X'=3^q Y'+(1-3^q)/2.

This is not the first-step merger: n=11,h=5 reaches (10,1), then
(5,2). If v2(z)=2q+1, the actual 11/01 gives

    X'=3^(q+2)Y'+(7-3^(q+2))/2.

Both Y' are two modulo three. The
[[theory/g2_divergence/L4859_half_source_paid_anchors/_index|complete departure and anchor theorem]]
proves these alternatives, clears each positive rational center to a
positive ordinary anchor M, and proves M<n under the actual original
forward floor. On the initial sigma_2 branch it also pays the further
center (3^a+1)/(2*3^a) without any floor premise.

If the actual input supplies the anchor's clearing-length zero run,
the same h reaches Y=X+M. The zero-run occurrence is open. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_returns|subsequent actual-return calculation]]
keeps the full fixed-original continuation: explicit mergers, every first
negative-center exit, and an open later-anchor price. Unbounded slopes
remain outside the finite-bank assumptions of
[[theory/g2_divergence/L4856_actual_proportional_cut_rigidity/_index|L4856]].
No parity word or original is replaced during these actual deductions.

## A terminal family that any repair must address

For g=6j+3, j>=0, put

    n_j=(2^(g+5)-13)/9, h_j=(n_j-1)/2.

These are positive ordinary integers: 2^(g+5)=13 modulo nine, and the
quotient is odd. Their literal words are

    n_j: 110 1^(g+2) -> 3^(g+2)-1 at time g+5,
    h_j: 1001 0^g -> 1 at time g+4.

Indeed the first three input steps give 2^(g+2)-1. Its next g+2 odd
steps give the claimed endpoint. For the output, T(h_j)=4w where
w=(2^(g+1)-1)/3 is odd. Two even steps give w, then an odd step gives
2^g, followed by g halvings to one. All displayed input homogeneous
prefix multipliers are at least one, so the input stays above n_j
through the stated endpoint. The companion has already converged.

At j=0, (n,h)=(27,13), the input is 242 at time eight and the output
is one at time seven. At j=1, (n,h)=(1819,909), the input is 177146
at time fourteen and the output is one at time thirteen. Nothing here
proves convergence or H2 exclusion of all 3^(6j+5)-1, or asserts that
any n_j is a least divergent source. The family requires additional
arithmetic or another originally paid companion in a terminal case.
A bounded comparison of the two current values cannot supply that step.

## A precise failure of uniform same-cut depth transport

The negative shadow -5 has input (110)^infinity, while its half-source
-3 reaches -1 along 100. For q>=2, let w=(110)^q and L=3q. Its carry
c is a ternary unit. Choose arbitrarily large K with 2^(L+K)=c modulo
3^(2q), and set n=(2^(L+K)-c)/3^(2q). Powers of two generate those
units, as proved in
[[theory/g2_divergence/L4857_paid_phase_forward_floor_obstruction/_proof|the convergent-completion argument]].
Thus these are positive ordinary convergent inputs with full tape
w0^K(10)^infinity and complete envelope D_n(0)=6.

Every homogeneous input prefix through L is at least one. But the same
original h=(n-1)/2 has word 1001^(3q-4): the source cylinder loses one
binary digit under halving and three more through the prefix 100. Hence
D_h(0)>=3(3q-4)-6=9q-18. This disproves a uniform same-cut output bound
even under an arbitrarily long finite input forward floor. The originals
vary with q; it refutes no sourcewise eventual H2 statement.

## Whole-target sketch and the next test

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_returns|complete current sketch]]
uses the paid anchors and forced exits to seek actual bounded-difference
returns. Its consumer is the full renewal inequality of
[[theory/g2_divergence/L4861_bounded_difference_renewal_transport/_index|L4861]],
which permits unbounded intermediate affine states. The expanded
[[theory/g2_divergence/L4860_half_source_return_mergers/_index|original merger language]]
is a proved conditional class, not an occurrence theorem for arbitrary H2.

Three gaps remain separate: actual return or merger supply, the full
original price of later anchors, and the terminal companion case. The
terminal family above continues to test all three. A smaller endpoint,
a finite history census, or a cofinal sequence from changing originals
does not supply a smaller divergent H2 original.

The earlier terminal family and unreset depth counterfamily retain their
[[theory/g2_divergence/L4858_original_coalescent_descent/evidence/_index|exact evidence]].
The stronger unit-reset obstruction with full input D=15 is proved in
[[theory/g2_divergence/L4862_half_source_reset_depth_obstruction/_index|L4862]].
The fixed-anchor projective carry bound is refuted in
[[theory/g2_divergence/L4863_paid_triad_projective_carry_obstruction/_index|L4863]].
These failures do not refute eventual sourcewise transport or the
unrestricted target. No strictly weaker keystone standing is asserted.
