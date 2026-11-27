---
name: theory/g0_cycles/L2573_retained_two_block_affine_obstruction/_proof
desc: "No single localized affine map on two proper same-count blocks gives the retained prime cancellation and lower rank."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2573_retained_two_block_affine_obstruction/_proof

***

**Dependency role.** [[theory/g0_cycles/L2571_atomic_native_literal_descents/_index|L2571]]
supplies the complete eight-class list of lower targets of the retained
counts whose conductor divides 13. Since the source conductor is
13*186793, these are exactly its conductor-divisor targets that cancel
186793 at lower rank.

For each of the eight full length-fifteen target words v, every source cut i,
every target cut j and every proper odd block length 1<=t<15, compare the
two prefix sums. Only equal sums can form the required first pair of
blocks. Their complementary blocks then have the same counts too.
The source is primitive, so x_(i+t) differs from x_i. The only possible
common affine map on the two boundary values is

    c=(y_(j+t)-y_j)/(x_(i+t)-x_i),
    d=y_j-c x_i.

Any nonconstant conjugacy of the two block maps must have these coefficients:
the full return has a unique fixed point and maps it to the target fixed
point, and the first block maps its endpoint as displayed. A zero slope is
excluded. The complete exact scan finds that for every nonzero candidate
at least one denominator has a prime factor other than 2 or 3. It tests
both signs of c, not only increasing affine maps. The evidence recomputes
the eight target classes before performing this scan.

Conversely, for fixed equal-count blocks a boundary-value affine map
satisfies the block identity: both affine sides have the same slope and
agree at the boundary phase. Thus the test loses no candidate in the
declared class. Any partition into more than two proper equal-count blocks
using one H can be merged into two, preserving the identities. This proves
the extension to such partitions.

The obstruction is confined to this rational source and this fixed-H
class. [[theory/g0_cycles/L2569_periodic_affine_phase_certificates/_index|Periodic
phase-dependent maps]] give explicit closed escapes and show why it is not
a prohibition on higher-support descent. No claim of exhausting all
source-conditioned certificate mechanisms is made.
