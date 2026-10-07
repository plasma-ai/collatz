---
name: research/wall/wallb/d2_d3/shallow_chain_kill_l247/leads/backstep_rotation_coding
desc: |
  The backward constructor's deep/shallow itinerary, written in the
  doubling-invariant coordinate mu(v) = v/2^(bitlen(v)-1) in [1,2),
  is an O(2^-b)-perturbed circle rotation by 2 - log2 3 with cut at
  log2(3/2). The no-3-deep lemma is the rotation fact
  (4/3)^2 < 2 < (4/3)^3, and fence F-a's itinerary-divergence
  obstruction becomes an inhomogeneous approximation question about
  that orbit against the cut. Exact algebra plus a finite word test;
  the Sturmian consequences are direction, not results.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-27T18:41:15Z
updated: 2026-10-07T22:47:23Z
---

# research/wall/wallb/d2_d3/shallow_chain_kill_l247/leads/backstep_rotation_coding

[[research/wall/wallb/d2_d3/shallow_chain_kill_l247/leads/_index|..]]

[[research/wall/wallb/d2_d3/shallow_chain_kill_l247/leads/backstep_rotation_coding/evidence/_index|evidence/]]: Probe for the rotation coding: the exact branch identity and both
exact normalized maps on every legal odd backstep with
5 <= v < 40000 (13332 instances), the rational shadow facts, the
realized-versus-pure-rotation 20-symbol word agreement under mod-9
unit-child steering at the 2^200 scale (267 agree, 0 disagree, 133
skipped where no steering exists), and max deep run 2 realized and
pure. A computation record for a lead — it prints its counts and
exits 0; it gates no claim.

***

**What it is aimed at.** L247's fence F-a has three components; the card's
proof machinery closes the first (the doubling perturbation of the
no-3-deep comparison, via the exact normalized backstep map), and the two
that remain open — bumped-itinerary divergence near dichotomy boundaries,
z-ladder termination — are statements about the deep/shallow itinerary.
This lead identifies what that itinerary IS: the coding of a perturbed
irrational rotation. It closes nothing; it changes the shape of what is
left from ad-hoc bit-length bookkeeping to arithmetic of `log2 3`.

**The exact coordinate.** For a state `v` with `b = bitlen(v)`, put
`mu(v) = v/2^(b-1) in [1,2)`. Doubling (`v -> 2v`) fixes `mu`. A legal odd
backstep `u = (2w-1)/3` from `w = v*2^a` is deep (bit length drops by 1)
iff `mu <= 3/2` — exactly, no logarithm: `2v <= 3*2^(b-1)` — and the two
branches act by

    deep:    mu' = (4/3) mu - 4/(3*2^(a+b))
    shallow: mu' = (2/3) mu - 2/(3*2^(a+b))

with `mu'` back in `[1,2)`. Both identities are exact at every legal
backstep (probe leg L1; L247's evidence gates the dichotomy and the
deep-step recursion).

**The pure-rotation shadow.** Dropping the `O(2^-(a+b))` corrections
leaves ONE map: multiply by `4/3`, halve on overflow of `[1,2)` — in
`s = log2 mu in [0,1)` the rotation `s -> s + (2 - log2 3) mod 1`, coded
deep/shallow by the cut at `log2(3/2)`. The itinerary of the constructor
is that rotation's coding perturbed by `O(2^-b)` per step — negligible at
the constructor's scales (`b >= 61` always) until an orbit point lands
within the perturbation's reach of the cut.

**Three consequences, in ascending strength of claim.**

1. *(Exact, and already banked by L247's card.)* No three consecutive
   deep steps at `b >= 5`: three deep steps multiply `mu` by
   `(4/3)^3 = 64/27 > 2`, overflowing `[1,2)`; two are permitted since
   `(4/3)^2 = 16/9 < 2`. The card's closing constant is the same fact:
   `27/32 = 2/(64/27)`. The bound is sharp, needs no case analysis, and
   is immune to interleaved doublings because `mu` is doubling-invariant.
2. *(Direction, not derived.)* The landing combinatorics of the
   constructor — which jam levels `l in {0,1,2}` occur, how missed levels
   space themselves — is the gap structure of a Sturmian word of rotation
   number `2 - log2 3`, which is three-distance-theorem territory: such
   statements are standard there rather than empirical.
3. *(Direction, not derived — the F-a reframing.)* The card fences
   itinerary divergence as happening within `O(2^-bitlen)` of a dichotomy
   boundary. In this coordinate that is exactly: how close does the orbit
   `{s_0 + n(2 - log2 3)}` approach the cut `log2(3/2)` — inhomogeneous
   approximation governed by the continued fraction of `log2 3`; and the
   bumped-path comparison (the X4 trick's `l`) compares two orbits of the
   SAME rotation from different starts, where the classical machinery is
   strongest.

**What is checked.** Probe legs, exact integers/Fractions throughout: the
branch identity and both maps on every legal backstep with
`5 <= v < 40000` (13332 instances); the rational shadow facts of consequence 1; and the
word test under the constructor's own mod-9 unit-child steering at the
`2^200` scale — the realized 20-symbol deep/shallow word equals the pure
rotation surrogate's word at all 267 testable odd starts (133 starts
skipped where no unit-child steering exists in <= 3 doublings; skipping
recorded, never asserted away), with max realized deep run 2, matching
the max deep run over 200000 pure-rotation words of length 40.

**What is NOT claimed.** No part of F-a is closed here: `H_Fa` is
unproved, bumped-itinerary divergence and z-ladder termination stay open.
Consequences 2 and 3 are not derived — no three-distance statement and no
approximation bound is asserted, only identified as the natural home of
the remaining question. The word test is finite evidence at one scale;
near-cut starts diverge from the surrogate by construction and no rate is
claimed.
