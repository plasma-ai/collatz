---
name: research/g2_divergence/c2/quantified_anchor_barrier_l57/doors
desc: |
  Doors on L57: the open below-floor boundary (synthetic models at
  k >= 2, the dilation band A in [2, 3^k - 1), and polylog-count
  witnesses for the k = 1 band A in [2, 8), at or above that level's
  floor 2), and the walled rescaling-rescue attack refuted by
  dilation rigidity.
tags: []
sources: []
created: 2026-07-23T20:37:10Z
updated: 2026-10-07T22:47:23Z
---

# research/g2_divergence/c2/quantified_anchor_barrier_l57/doors

[[research/g2_divergence/c2/quantified_anchor_barrier_l57/_index|..]]

[[research/g2_divergence/c2/quantified_anchor_barrier_l57/doors/below_floor_boundary/_index|below_floor_boundary/]]: Open door: the below-floor boundary. No pullback or
union-of-pullbacks countermodel exists for anchors below
3^k - 1, so the derivability question there is genuinely open,
on three fronts: synthetic below-floor models at k >= 2, the
dilation band A in [2, 3^k - 1), and k = 1, where pullbacks
witness every A >= 2 but polylog-count witnesses stop at A = 8.
Status: open.

[[research/g2_divergence/c2/quantified_anchor_barrier_l57/doors/rescaling_rescue/_index|rescaling_rescue/]]: Walled door: rescale (dilate) a pullback model to cheat the
anchor threshold below the floor. Refuted by dilation rigidity
(_proof.md Lemma 8) for every threshold A < 2: the cap axiom at
sub-2 scales is violated by the odd preimage of the minimal
class-1 element. Status: walled.

***

One open door -- the below-floor boundary the claim provably cannot
reach with pullbacks -- and one walled door, the rescaling attack
that dilation rigidity refutes.
