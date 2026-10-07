---
name: research/g2_divergence/realization/shunt_ray_realization_l88/leads/gibbs_dual_transport
desc: |-
  Open lead: the rational-multiplier weak-duality format the corpus
  runs in two other areas -- L563(f)'s Gibbs certificate (sup of
  H(p)/Abar(p) under drift(p) >= 0 is <= 449/1250, by the single
  rational witness lambda = 1997017/500000) and L498's Chernoff
  tilt with endpoint relaxation -- as a candidate for gap R-b's
  open half gamma-model_k <= gamma*_k (L88's Remark R2 gives >=;
  the L89 and L113 witnesses bound both values from above). Such a
  certificate bounds a sup from above, the side the witnesses
  cover; it serves R-b only if recast to bound gamma*_k from below.
  First probe: k = 2 against L89's bracket. Tier-0.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-10-07T21:08:44Z
---

# research/g2_divergence/realization/shunt_ray_realization_l88/leads/gibbs_dual_transport

[[research/g2_divergence/realization/shunt_ray_realization_l88/leads/_index|..]]

***

**Status: open.** A certificate-format transport. It points at
[[research/g2_divergence/realization/shunt_ray_realization_l88/doors/stationary_value_equality/_index|the
stationary-value-equality door]] (gap R-b: gamma-model_k = gamma*_k via
LP duality between the Bellman game and stationary schedules): the lead
proposes for the door's open half the certificate pattern the corpus
already runs in two other areas and has never carried to the realization
program. On 2026-10-07 the lead's directions were corrected: it had
called the L89 and L113 stationary witnesses the ">=" side, but they
bound gamma*_k from above, the same side an L563(f)-shaped certificate
bounds.

**The observation.** The pattern is one rational multiplier certifying
one side of a variational value, exact arithmetic end to end. In the
wall, [[theory/wall/wallk/L563_mirror_calculus_package/_index|L563 clause (f)
proves the rational Gibbs weak-duality certificate: sup over block
distributions of H(p)/Abar(p) under drift(p) >= 0 is <= 449/1250,
certified by the single rational witness lambda = 1997017/500000]]. In
models_computation,
[[theory/models_computation/L498_m3_survival_upper_bound/_index|L498 runs the
same rational-multiplier pattern as a Chernoff certificate with endpoint
relaxation -- the rational tilt t = 41/24 bounding the m = 3 survival rate
from above]]. The lead reads that format as a candidate for the open half
of R-b at each congruence level k, and the directions must be kept
straight.
[[theory/g2_divergence/realization/L88_shunt_ray_realization/_index|L88's
Remark R2 gives gamma-model_k >= gamma*_k]]; the open half is
gamma-model_k <= gamma*_k. The stationary witnesses bound both values
from above:
[[theory/g2_divergence/realization/L89_level2_density_barrier/_index|L89
supplies the steered stationary witness M* at k = 2 (schedule sigma*,
root size 907, exact Perron certificate rho <= 191/250) and, with L15's
certified level-2 floor, the bracket 283/1000 <= gamma*_2 <=
log2(191/125)]], and
[[theory/g2_divergence/realization/L113_level3_density_barrier/_index|L113 the
exhaustive stationary-schedule sweeps with exact Perron certificates at
k = 3]]. Closing R-b needs a lower bound on gamma*_k that meets the best
witness exponent. A rational multiplier in the L563(f)/L498 shape bounds
a supremum from above, which is the side the witnesses already cover, so
the transport serves R-b only if it is recast to give a lower bound on
gamma*_k itself -- a certified value, as L15's floor 283/1000 is at
k = 2; no formulation that does so is written down. A matching pair of
rational values closes the value question.

**What closing yields.** Value equality gamma-model_k = gamma*_k is the
named door on this claim and on L89, and the barrier values gate what
congruence-counting derivations can ever certify on the divergence
front: equality converts the level-k density barriers from brackets
into values, turning the certified upper-bound sequence into the exact
value sequence and giving the sup question sup_k gamma*_k = 1 a
computable attack from above.

**Upgrade.** Set the direction first, then construct the pair at k = 2
against L89's bracket: the stationary schedule sigma* certifies the upper
value log2(191/125); the lower value needs a certified lower bound on
gamma*_2 that meets it if R-b holds at k = 2, which the L563(f)/L498
format supplies only once recast to bound gamma*_2 from below, with
exact-rational arithmetic end to end. A probe would file under
this entry's `evidence/` with the standard contract; nothing is probed
yet.
