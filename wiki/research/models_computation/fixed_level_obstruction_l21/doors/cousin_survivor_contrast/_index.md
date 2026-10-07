---
name: research/models_computation/fixed_level_obstruction_l21/doors/cousin_survivor_contrast
desc: |
  Dormant door: a claim-grade statement about cousin survivor
  densities. The survivor DP depends only on the multiplier (proved
  on the claim page), and the multiplier-5 anchors N5(20), N5(40)
  checked by the evidence show a fraction near 0.2, not vanishing. The
  statement an opening asked for is proved (tier 0) in a sibling
  cluster: L493's all-k floor N5(k)/2^k >= c5 > 0 (explicit rational,
  ~0.17319) and L492's assembled 3-vs-5 spectral-gap
  contrast; the door keeps only the contrast's home on this
  claim's terms.
tags: []
sources: []
status: dormant
created: 2026-07-23T16:45:00Z
updated: 2026-10-07T22:34:12Z
---

# research/models_computation/fixed_level_obstruction_l21/doors/cousin_survivor_contrast

[[research/models_computation/fixed_level_obstruction_l21/doors/_index|..]]

***

**Dormant** (answered by a sibling cluster; no consumer on this
page's terms).

**What stands.** Two facts about cousins are proved on the claim
page: survival depends only on the multiplier m (the level test is
m^{a_j} > 2^j; the additive constant b never enters), so the
(3, +1) and (3, -1) survivor counts are identical by construction;
and the same DP with the test 5^a > 2^j computes the multiplier-5
counts N5(k), which the evidence checks at the anchors
N5(20) = 232,912 and N5(40) = 215,787,786,144 beside the N3
anchors.

**The observed contrast.** The N3 fraction decays through the
computed range (0.026... at k = 20 to 0.0058... at k = 40) while
the N5 fraction falls only slowly (0.2221... at k = 20 to
0.1962... at k = 40) — consistent with the heuristic that
log2 5 > 2 makes the multiplier-5 drift expansive, so a positive
fraction of classes never dips. No statement on the claim page asserts anything
asymptotic about either fraction; the asymptotics are claimed and
proved on the sibling cluster below.

**Shape of an opening.** For m = 5 the endpoint constraint 5^{a_j} > 2^j asks
only a_j > j log5 2 ~ 0.43 j, below the typical ones-count j/2, so the endpoint
test is a bulk event rather than a tail event; a claim-grade statement (the 5n+1
survivor fraction is bounded below by an explicit positive constant) plausibly
follows from a submartingale or renewal argument on the prefix walk.

**What a sibling cluster pins.** The statement this door sketched is
proved in-corpus:
[[theory/models_computation/L493_m5_survival_lower_bound/_index|L493's all-k floor
N5(k)/2^k >= c5 > 0, an explicit positive rational (display ~0.17319) by an
exact weight (supermartingale) bound — the martingale-type opening this
door sketched, realized]], and
[[theory/models_computation/L492_survival_spectral_gap/_index|L492 assembles the
3-vs-5 contrast as a theorem: c5 2^k <= N5(k) <= 2^k against
N3(k)^65 <= R^k]] — the multiplier decides whether the fixed-level
obstruction thins or persists at positive density, and the cousin-rig story
of the
[[research/models_computation/dk_exactly_regular_l20/doors/cousin_rig_extension/_index|cousin_rig_extension]]
door has its quantitative anchor there. Nothing remains this door's own
beyond hosting the contrast on this claim's terms.
