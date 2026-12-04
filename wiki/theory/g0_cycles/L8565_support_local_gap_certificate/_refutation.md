---
name: theory/g0_cycles/L8565_support_local_gap_certificate/_refutation
desc: "A whole product cylinder refutes a support-local certificate for quiet close gaps."
tags: []
sources: []
created: 2026-10-27T23:10:00Z
updated: 2026-10-27T23:10:00Z
---

# theory/g0_cycles/L8565_support_local_gap_certificate/_refutation

***

Use [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/conventions|the literal PS law, canonical recipes, actual normalization and retained-constant conventions]]. Every probabilistic statement includes recipe realization in its event; no conditioning on actual heights or branches preserves the product law.

The proof uses [[theory/g0_cycles/L8562_whole_response_small_ball/_index|L8562 supplies its stated input]].

**False with a whole-cylinder counterexample.** The statement
"a close gap with no usable large response supplies a strict original pair
or canonical triangle on its own support" is false, even if every remaining
block choice is allowed after a finite cylinder is fixed.

Use the nonshared-top-deletion pair described below on K=15601,E=24727,input 1.
The forms are T1=-x22+3x40-2x43 and T2=5x6-21x34+16x50. Its support is {6,22,34,40,43,50}, with heights {18,21,20,22,23,24}. Fix the
first 32 climb blocks and last eight descent blocks of that word, together
with the deterministic closing. The cylinder has probability 2^(-72),
and 4081 independent random blocks remain free. On every completion:

* the two forms remain original, their actual branches are (9,3),(3,9),
  and their distinct norm gap has absolute value in
  [78148267/125000000,156365339/250000000], a subinterval of (0,2);
* all fifteen ordinary pairs and all twenty original canonical triangles
  on those six labels have norm at least 246;
* the usable large-response count is zero.

This is a full product-cylinder certificate. Every required future parity
cylinder and past ternary cylinder for those 35 values is fixed; their
maximum valuations are 11 and 9. All support rows precede the first free
block, so their real values are affine functions of x0. The total return
offset is a positive linear function of all free block offsets. Set every
free offset to its minimum or maximum and rebuild full closure. At both
extrema every height, normalized ordering, sign, branch, stated norm bound
and gap bound is checked exactly. Linearity, monotonicity of x0, and the
fixed residue cylinders prove the assertions for every completion.

This is deliberately **not** a strict-or-close avoiding source. The ordinary
pair x16-x20, outside the six-label support, is strict on every completion;
its branch is (20,1), also fixed by the cylinder. Thus LC rules out only
the support-local certificate repair. A genuinely nonlocal supplier is not
refuted by it, and no fixed positive lower bound on bad-event probability
as K tends to infinity follows from this finite cylinder.

## Verification and limits

This is an author-recorded argument. The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/evidence/_index|exact finite checks]] validate their declared finite domains only. No finite pass proves the probability limits, the external premises, or L526.
