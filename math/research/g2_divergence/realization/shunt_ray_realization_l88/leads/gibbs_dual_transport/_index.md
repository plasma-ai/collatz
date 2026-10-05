---
name: research/g2_divergence/realization/shunt_ray_realization_l88/leads/gibbs_dual_transport
desc: |-
  Open lead: the rational-multiplier weak-duality format the corpus
  runs in two other areas -- L563(f)'s Gibbs certificate (sup of
  H(p)/Abar(p) under drift(p) >= 0 is <= 449/1250, by the single
  rational witness lambda = 1997017/500000) and L498's Chernoff
  tilt with endpoint relaxation -- is the untransported "<=" half
  of gap R-b's stationary LP; the ">=" half is the primal side L89
  and L113 already supply. First probe: an exact-rational dual pair
  at k = 2 against L89's bracket. Tier-0.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/realization/shunt_ray_realization_l88/leads/gibbs_dual_transport

[[research/g2_divergence/realization/shunt_ray_realization_l88/leads/_index|..]]

***

**Status: open.** A certificate-format transport. It points at
[[research/g2_divergence/realization/shunt_ray_realization_l88/doors/stationary_value_equality/_index|the
stationary-value-equality door]] (gap R-b: gamma-model_k = gamma*_k via
LP duality between the Bellman game and stationary schedules): the door's
open half asks for exactly the certificate pattern the corpus already
runs in two other areas and has never carried to the realization program.

**The observation.** The pattern is one rational multiplier certifying
one side of a variational value, exact arithmetic end to end. In the
wall, [[theory/wall/wallk/L563_mirror_calculus_package/_index|L563 clause (f)
proves the rational Gibbs weak-duality certificate: sup over block
distributions of H(p)/Abar(p) under drift(p) >= 0 is <= 449/1250,
certified by the single rational witness lambda = 1997017/500000]]. In
models_computation,
[[theory/models_computation/L498_m3_survival_upper_bound/_index|L498 runs the
same tilt as a Chernoff certificate with endpoint relaxation -- the
rational tilt t = 41/24 pinning the m = 3 survival rate from above]].
That format is the missing "<=" half of R-b at each congruence level k:
write the level-k game value as a sup over stationary block/schedule
distributions (the Bellman-to-stationary LP the door names), and a
rational tilt witness in the L563(f)/L498 shape bounds it from above.
The ">=" half is the existing primal side:
[[theory/g2_divergence/realization/L89_level2_density_barrier/_index|L89
supplies the steered stationary witness M* at k = 2 (schedule sigma*,
root size 907, exact Perron certificate rho <= 191/250) and the bracket
283/1000 <= gamma*_2 <= log2(191/125)]], and
[[theory/g2_divergence/realization/L113_level3_density_barrier/_index|L113 the
exhaustive stationary-schedule sweeps with exact Perron certificates at
k = 3]]. A matching pair of rational values closes the value question.

**What closing yields.** Value equality gamma-model_k = gamma*_k is the
named door on this claim and on L89, and the barrier values gate what
congruence-counting derivations can ever certify on the divergence
front: equality converts the level-k density barriers from brackets
into values, turning the certified upper-bound sequence into the exact
value sequence and giving the sup question sup_k gamma*_k = 1 a
computable attack from above.

**Upgrade.** Construct the dual pair at k = 2 against L89's bracket:
one rational tilt witness in the L563(f)/L498 format certifying the
upper value, one stationary schedule certifying the lower, with
exact-rational arithmetic end to end. A probe would file under
this entry's `evidence/` with the standard contract; nothing is probed
yet.
