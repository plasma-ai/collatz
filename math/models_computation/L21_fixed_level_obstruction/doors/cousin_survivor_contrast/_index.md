---
name: models_computation/L21_fixed_level_obstruction/doors/cousin_survivor_contrast
desc: |
  Dormant door: a claim-grade statement about cousin survivor
  densities. The survivor DP depends only on the multiplier (proved
  on the claim page), and the multiplier-5 counts N5(k) recorded in
  the evidence output show a visibly non-vanishing fraction — an
  observed trend, recorded and not claimed. Opening it means
  proving the 5n+1 survivor fraction stays bounded away from 0.
tags: []
sources: []
status: dormant
created: 2026-07-23T16:45:00Z
updated: 2026-07-23T16:45:00Z
---

# models_computation/L21_fixed_level_obstruction/doors/cousin_survivor_contrast

[[models_computation/L21_fixed_level_obstruction/doors/_index|..]]

***

**Dormant** (data recorded, no claim attached).

**What stands.** Two facts about cousins are proved on the claim
page: survival depends only on the multiplier m (the level test is
m^{a_j} > 2^j; the additive constant b never enters), so the
(3, +1) and (3, -1) survivor counts are identical by construction;
and the same DP with the test 5^a > 2^j computes the multiplier-5
counts N5(k), which the evidence records alongside N3(k) for
k <= 40.

**The observed contrast.** The N3 fraction decays through the
computed range (0.026... at k = 20 to 0.0058... at k = 40) while
the N5 fraction visibly does not — consistent with the heuristic
that log2 5 > 2 makes the multiplier-5 drift expansive, so most
classes never dip. This is an observed trend in exact data,
recorded and NOT claimed: no statement on the claim page asserts
anything asymptotic about either fraction.

**Shape of an opening.** For m = 5 the endpoint constraint 5^{a_j} > 2^j asks
only a_j > j log5 2 ~ 0.43 j, below the typical ones-count j/2, so survival is
the bulk event rather than a tail event; a claim-grade statement (the 5n+1
survivor fraction is bounded below by an explicit positive constant) plausibly
follows from a submartingale or renewal argument on the prefix walk. That would
make the 3-vs-5 contrast a theorem — the multiplier decides whether the
fixed-level obstruction thins or persists at positive density — and would give
the cousin-rig story of the
[[models_computation/L20_dk_exactly_regular/doors/cousin_rig_extension/_index|cousin_rig_extension]]
door a quantitative anchor. Dormant until a consumer needs the contrast at claim
grade.
