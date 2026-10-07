---
name: theory/wall/value_floors/L311_cone_nesting_death/_proof
title: L311 -- proof
desc: |
  Proof of L311 (cone-nesting death), a textbook dead end: strict
  tightening is universal so the functional collapses to the
  anchor count; the count's divergence is the cofinal-coast
  hypothesis restated; and the convergent family 2^j realizes
  unbounded coast counts, so no true integral wall bounds what
  the candidate reads.
tags: []
sources: []
created: 2026-07-23T23:19:05Z
updated: 2026-10-07T20:13:38Z
---

# L311 -- proof

***

This cannot work, and here is exactly why. Setting as on
[[theory/wall/value_floors/L310_blindness_boundary/_index|L310]]; write
s_0 < s_1 < ... for the coast anchors of an orbit tail.

## The functional collapses to a count

By L310's cone-data collapse, the s_j-cone tightens every earlier
coast cone by exactly twice the lag -- a positive amount at every
pair, on every orbit, unconditionally. So "strict tightening" is
not an event, it is an identity: the number of prior anchors
strictly tightened at stage j is j, and any sup-normalization of
tightening amounts reads 2 x lag, i.e. the lag sequence's values
scaled by a constant -- which as a NESTING datum (the candidate as
registered reads tightening structure, not lag values) carries
nothing beyond the count. The candidate's excess over the
automatic 2-per-lag tightening is identically zero. Whatever
intuition suggested that deep cone nesting is a special, costly
configuration: it is the generic, free configuration -- every
coast nests strictly inside every earlier coast, always.

## The count is the hypothesis

The anchor count at stage J is J + 1; it diverges along a tail if
and only if the coast times are cofinal. Cofinal coasts are the
defining hypothesis of the flat-return divergence case the reader
hunt targets (case (III) of the committed funnel split, L294's
Theorem CP4). A functional whose "separation of divergence" is
literally the case hypothesis restated confronts nothing: any
argument it could anchor is circular at the first step.

## No true wall bounds it

For the candidate to be a kill mechanism anyway, some committed or
provable wall would have to bound the anchor count on integral
orbits, so that cofinal coasts contradict it. No such wall can
exist, because CONVERGENT orbits already realize unbounded coast
counts: on the orbit of 2^j,

    2^j -> 2^{j-1} -> ... -> 2 -> 1 -> 2 -> 1 -> ...,

every value 2^i has depth v(2^i) = v_2(2^i + 1) = 0, and v(1) = 1.
For i >= 2 the future terms of D3(2^i) are 3v - 2k with v = 0
until the orbit reaches 1 at offset k = i >= 2, where
3 x 1 - 2k <= 3 - 4 < 0, and later returns to 1 sit deeper still:
D3(2^i) = 0, a coast. At the bottom, D3(2) = max(0, 3 x 1 - 2,
...) = 1 and D3(1) = 3 v(1) = 3: not coasts. So the orbit of 2^j
carries exactly j - 1 coasts -- finite on every member (as on
every convergent orbit: past the entry into the cycle 1 -> 2 -> 1
there are no coasts, since D3 >= 1 there), yet unbounded over the
family. A wall bounding coast counts on integral orbits would be
false at 2^j for large j; and an orbit-DEPENDENT bound ("this
orbit's coast count is finite") is exactly the assertion that the
orbit is not a cofinal-coast divergent orbit -- the divergence
question itself, not a wall.

## Verdict

Dead -- refuted as a kill mechanism. Not by separation failure:
the count is finite on every convergent orbit and cofinally
growing on the targeted tails, so it separates trivially. Dead
because the separation is definitionally the case hypothesis, and
no confrontation surface exists: nothing committed, and by the
2^j family nothing true, bounds what the candidate reads. Kill
content zero. QED
