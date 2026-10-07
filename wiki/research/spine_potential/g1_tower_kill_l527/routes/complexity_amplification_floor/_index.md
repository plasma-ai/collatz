---
name: research/spine_potential/g1_tower_kill_l527/routes/complexity_amplification_floor
desc: |
  Reformulation entry (direction: STRONGER; bridge: Morse-Hedlund,
  elementary). The complexity floor p_{bits(nu(w))}(n) >= n+1 for every
  H1 word implies the tracked-integrality frontier's minimal form and
  also kills rational seeds. Machine datum: the tower word pairs
  minimal input complexity p(n) = n+1 with maximal amplification in
  bits(nu(w*)) — full p(n) = 2^n through n = 9. The regularity lane's
  polarity inverts; identification lanes are dead; the floor is the
  live pose.
tags: []
sources: []
status: open
created: 2026-07-31T17:35:00Z
updated: 2026-10-07T20:55:06Z
---

# research/spine_potential/g1_tower_kill_l527/routes/complexity_amplification_floor

[[research/spine_potential/g1_tower_kill_l527/routes/_index|..]]

***

**Status: open route, reformulation entry (tier 0 throughout,
author-recorded). This route shares the subspace engine with
[[research/spine_potential/g1_tower_kill_l527/routes/sunit_alignment_bridge/_index|sunit_alignment_bridge]].**

## The reformulation (implication direction: STRONGER)

THE FLOOR: for every H1 word w, the subword complexity of the binary
digit stream of the negated deposit sum satisfies

p_{bits(nu(w))}(n) ≥ n + 1 for all n.

BRIDGE OBLIGATION (stated, elementary): by the one-sided,
eventually-periodic form of Morse–Hedlund
([[../library/morse_hedlund_1938_symbolic_dynamics/theorem_7_4|Theorems 7.3–7.4 of the 1938 paper]];
that form is not printed there, see the caution below), complexity
< n+1 at any n forces the stream eventually periodic, hence nu(w)
rational — so the floor implies the tracked-integrality frontier's
minimal form (TIF*_min) and MORE: it also kills rational seeds, which
TIF*_min does not need. The floor is strictly stronger than the
consumer requires; a proof of the floor discharges the frontier through
one elementary lemma. Until the bridge lands as its own claim, this is
two open problems, and both are recorded as open. Caution from the
card (claims checked, proof not verified): the print's Theorems
7.3–7.4 are for two-sided trajectories and conclude periodicity or
non-periodicity; the one-sided, eventually-periodic form used here (a
one-sided word with p(n) ≤ n for some n is eventually periodic) is
Lothaire's Theorem 1.3.13 / Coven–Hedlund, not printed in either
Morse–Hedlund paper, and the binary bound n + 1 needs both letters to
occur.

## The machine datum (maximal complexity amplification)

The tower word w* has p(n) = n + 1 (quasi-Sturmian MINIMUM, measured),
while bits(nu(w*)) has MAXIMAL 2-kernel F2-rank at every tested level
(1, 3, 7, 15, 31, 63) and full complexity p(n) = 2^n through n = 9;
the Thue–Morse control discriminates (its kernel rank collapses), and
the C → C + 2^17 mutation flips exactly bit 17. Minimal input
complexity, maximal output complexity: the deposit-sum digit map is a
maximal complexity amplifier on the enemy's own ground. No script for
these measurements is retained beside this page; they are
author-recorded.

## Polarity inversion (why the floor, not identification)

The regularity lane INVERTS here: the integer enemy's stream is
eventually zero — maximally regular — so identification lanes are dead
(for 0/1 streams, 2-regular ⟺ 2-automatic: no weaker k-regular lane
exists; integer associates die by growth beta(N)/N → 1). The live pose
is the FLOOR, not identification of the stream's class. Published
template: the Adamczewski–Bugeaud subspace engine (ineffective,
non-anchored; attribution flagged — verify the exact theorem at any
mint).

## Lens

Sign-site: the stream is bits of the negated deposit sum — C_N-defined
and identically zero at c = 0 (L146 P3, tier 0 read live). Ghost: the
ghost has no stream (L34, tier 1). Twin: mirrored on x − 1,
divergence-side, honest.

## What would sharpen it

The first falsifiable sub-question, scoped to ONE word: prove
p(n) ≥ n + 1 for bits(nu(w*)) alone — quasi-Sturmian input, all
identities exact. A proof mechanism that works there
names the general engine; a failure names the obstruction exactly.
First cheap probe: extend the kernel-rank measurement past level 63 and
test p(n) = 2^n through n = 12.
