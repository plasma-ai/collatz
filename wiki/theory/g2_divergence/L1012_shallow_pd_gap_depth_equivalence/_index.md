---
name: theory/g2_divergence/L1012_shallow_pd_gap_depth_equivalence
title: Bounded shallow-pd gaps and bounded depth
desc: |
  L1012: an eventual global depth ceiling is equivalent to the existence
  of a bounded-gap shallow-pd induction, with the shallow ceiling allowed
  to change. Deep excursions force long returns but no carry sign.
tags: []
sources: []
id: L1012
statement: |
  Let (d_t)_(t>=0) be nonnegative finite integers, and call t pd when
  3d_(t+s)-2s<=3d_t for all s>=0. Suppose a cofinal increasing sequence
  of pd times has depths at most V and successive gaps at most L,
  eventually. Then d_t<=V+2(L-1)/3 eventually. Conversely, if d_t<=B
  for all sufficiently large t, pd times are cofinal, eventually have
  depth at most B, and their successive gaps are at most floor(3B/2)+1.
  Thus existence of an eventual bounded-gap shallow-pd induction is
  equivalent to eventual global bounded depth, allowing its depth
  ceiling to change. For an actual shortcut-Collatz depth sequence,
  if successive anchors a<b of depths at most V enclose a position u
  of depth D>V, then b-a>=5(D-V)/2.
status: proved
tier: 0
lean: Collatz.L1012.claim
depends_on: []
created: 2026-10-24T21:23:56Z
updated: 2026-12-04T03:27:45Z
---

# Bounded shallow-pd gaps and bounded depth

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L1012_shallow_pd_gap_depth_equivalence/_proof|_proof]]: L1012: an eventual global depth ceiling is equivalent to the existence
of a bounded-gap shallow-pd induction, with the shallow ceiling allowed
to change. Deep excursions force long returns but no carry sign.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. The declaration
named in the `lean:` field, `Collatz.L1012.claim`, exists in the Lean corpus
and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, and the statement and its
proof have no other independent examination, so the card stays
author-recorded (tier 0). The finite checks
calibrate the stated identities and examples; they do not certify an
asymptotic claim or settle L528.

The first two assertions use only a nonnegative depth sequence and its
future score envelope. The deep-excursion conclusion additionally uses
the literal rule that a run of odd shortcut steps decreases the depth
by one per step until the next even step.

The change of ceiling matters: unbounded gaps between anchors below one
chosen V need not imply globally unbounded depth. A larger ceiling can
restore bounded gaps.

## Roadmap

The equivalence and excursion bound are complete at author standing.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/_index|whole-L528 sketch]]
uses them to separate globally bounded depth from genuinely unbounded
excursions, without discarding either branch.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/switched_sharp_returns|A research page reports words on which the gap bound of the last sentence of the statement is attained at every return, on integers that reach 1]];
that report has had no second reader.

**How to verify.** Read the [proof](_proof.md) and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/evidence/_index|shared exact evidence with its declared finite ranges]].
