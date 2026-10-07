---
name: research/g2_divergence/realization/level3_density_barrier_l113/doors
desc: |
  Doors on L113: two open approaches -- re-emit a +1-native
  level-3 witness at the corrected root size (>= 10748), giving the
  transport-based +1 half its first modelhood proof and a second,
  transport-free proof of the +1 barrier; and separate levels 2 and
  3 genuinely (a level-3 floor above log2(191/125), or, for
  stationary witnesses only, per-schedule lower bounds on rho), the
  strict-rise question Remark S leaves open.
tags: []
sources: []
created: 2026-07-23T22:03:06Z
updated: 2026-10-07T22:47:23Z
---

# research/g2_divergence/realization/level3_density_barrier_l113/doors

[[research/g2_divergence/realization/level3_density_barrier_l113/_index|..]]

[[research/g2_divergence/realization/level3_density_barrier_l113/doors/plus1_native_modelhood/_index|plus1_native_modelhood/]]: Open door: re-emit a +1-native level-3 witness whose cap has a
valid derivation. The draft accounting (odd-shift slop <= 1) is
refuted -- deficits double under even steps, exact counterexample
paths on the emitted witness -- and the corrected run-grouped
deficit lemma demands root size >= 10748, above the emitted
10059. The theorem does not need this door (the +1 barrier rides
L16 transport, and no +1 model is constructed); success would give
the first +1 modelhood proof and a second, transport-free proof of
the +1 barrier.

[[research/g2_divergence/realization/level3_density_barrier_l113/doors/strict_rise_2_to_3/_index|strict_rise_2_to_3/]]: Open door: does the barrier strictly rise from level 2 to level 3
(gamma-model_2 < gamma-model_3)? The certified caps rise (0.6118
-> 0.7875) but caps are upper bounds; the certified level-3 floor
3881/10000 sits below the level-2 cap, and Lemma P gives only
non-strict monotonicity. Routes: a level-3 floor above
log2(191/125), or per-schedule LOWER bounds on rho at k = 3 (a
rise only as certified by stationary witnesses).
Bears on the sup question sup_k gamma*_k = 1.

***

Both doors are additive: the theorem's barrier stands without either.
The +1-native-modelhood door records exactly what the refuted draft
argument got wrong (deficit doubling) so the corrected route is entered
with the wall mapped; the strict-rise door holds the one question
Remark S surfaces but cannot answer -- whether the model-barrier
genuinely rises from level 2 to level 3.
