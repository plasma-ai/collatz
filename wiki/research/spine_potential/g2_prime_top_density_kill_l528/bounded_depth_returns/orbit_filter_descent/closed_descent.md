---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/closed_descent
title: "Closed descent classes and the affine closure obstruction"
desc: "A closed integer descent would remove prefix payment; all finite future common-slope recodings of the full depth-two/three language stop at A and B."
tags: []
sources: []
created: 2026-10-26T16:10:19Z
updated: 2026-10-26T16:10:19Z
---

# Closed descent classes and the affine closure obstruction

A set D of two-adic points contains no positive ordinary integer if every
positive integer x in D has an integer image $0<\Phi(x)<x$ still in D.
Otherwise the least positive integer in D contradicts the image property.
If every divergent H2 orbit has a tail point in such a D, this proves L528.
Taking the least element of D would avoid paying the prefix before entry.
This is a conditional consumer, not a supplied descent class.

The construction must prove closure under its own outputs, positivity and
strict descent at **every** positive integer in D. Defining D to contain
images of the known phase maps gives no operation on those new images.
For D equal to all divergent H2 futures the unrestricted supplier remains
L528-equivalent. Restricting the starting class to the entire depth-two/three
language proves only a restricted exclusion, if closure can be supplied.
No strictly weaker keystone is asserted.

## The finite future affine tower breaks at B

[[theory/g2_divergence/L4508_finite_future_affine_recoding/_index|L4508 classifies every finite future context]]
under a common slope, whole-cylinder ordinary integrality, and preservation
of each original return's length and odd count. The only slopes in (0,1)
are 13/16 and 17/32, with precisely the phase maps A and B. This is an
all-context result; enlarging the lookahead or allowing state-dependent
offsets within these hypotheses does not repair the tower.

Suppose a map on an A-image or B-image has rational common slope and a
finite future rule, and its composite with the original map satisfies
these hypotheses on the original cylinders. A strict second contraction
after A can only give B, with relative slope 17/26. Any strict contraction
after B would give composite slope below 17/32, which is impossible in
this class. The same reasoning rules out an unbounded tower of such
finite-context composites, even when its successive relative slopes tend
to one. It does not classify a map integral only on a sparse image subset,
an odd arithmetic guard, varying slopes, asynchronous profiles, or a
nonlocal rule.

## What a repair must supply

One live repair uses state determined by odd congruences of the original
source. [[theory/g2_divergence/L4509_arithmetic_later_target_pullback/_index|L4509 combines that state with a later transformed target]]:
at initial depths 5,2,2 and n=558 mod729, the smaller source is
$(544n-1017)/729$. This lies outside whole-cylinder integrality and changes
the number of inverse odd steps. It is an exact original-source operation,
but its guard is not supplied for every counterexample.

The alternative is to change output clocks or relative leading factors.
Their edge relation must be

\[
 \frac{\rho_t}{\rho_s}
 =3^{b-a}2^{K-L},
\]

where the input edge has length K and weight a and the output edge length
L and weight b. Cycle products constrain every proposed finite-state
choice. A rule must also identify legal carries and prove its integer
domain; assigning compatible real slopes alone is insufficient.

The exact first test allows the slope and offset to depend on the current
depth, requires integrality on every two-return cylinder, and allows a
different positive output length on every ordered pair of depths. It
places no independent length cutoff: the self-loop forces length d+1 and
weight d; the two-edge cycle d,e forces the cross lengths to sum to d+e+2
and weights to sum to d+e. The affine carry tests are then finite.
On depths two and three they give only A, B, and the map equal to B at
depth two and T(B) at depth three, with slopes 17/32 and 51/64. The last
map moves an output anchor and does not contract past B. Adding depth four
leaves no map in this model. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/evidence/_index|exact evidence]]
recomputes both tests. A slope depending on a larger context or on odd
arithmetic is not covered by these current-depth tests.

For a finite family of affine maps a uniform positivity/contraction
threshold can be checked separately on the finitely many smaller integers.
For an unbounded family the thresholds can grow without bound. The phrase
"check the small cases" does not remove that obligation: either a uniform
threshold or a source-dependent proof is required. Likewise H2 transfer
needs bounded output runs, eventual depth domination, or a direct pd
argument. Comparable real growth does not give a depth bound.

The next construction must join its arithmetic or profile state to one
fixed original source. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/prefix_coverage|cumulative prefix problem]]
and arbitrary-H2 coverage remain open. No closed descent class containing
all the required futures is constructed.
