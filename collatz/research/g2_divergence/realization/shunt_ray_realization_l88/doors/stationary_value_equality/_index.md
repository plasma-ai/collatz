---
name: research/g2_divergence/realization/shunt_ray_realization_l88/doors/stationary_value_equality
desc: |
  Open door (gap R-b): is gamma-model_k = gamma*_k for k >= 2 --
  does the best stationary steered witness attain the game value?
  The candidate route is LP duality between the Bellman recursion of
  the split-adversary game and stationary schedules. The weak route
  (one schedule with certified spectral exponent < 1 per level) is
  delivered at k = 2 and k = 3; equality is open at every k >= 2.
tags: []
sources: []
status: open
created: 2026-07-23T21:00:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/realization/shunt_ray_realization_l88/doors/stationary_value_equality

[[research/g2_divergence/realization/shunt_ray_realization_l88/doors/_index|..]]

***

**Status: open.**

**The question (gap R-b).** Remark R2 gives gamma-model_k >= gamma*_k;
level 1 attains equality (both are 0, [_proof.md](../../../../../../theory/g2_divergence/realization/L88_shunt_ray_realization/_proof.md) Theorem
1(4)). Is gamma-model_k = gamma*_k for k >= 2? The candidate witness is
T(sigma*) for sigma* a stationary adversary-optimal schedule -- a choice
depending only on the current class, or on bounded local data.

**The two halves.** (b1) Compute the growth exponent of T(sigma) for
stationary sigma: a Perron--Frobenius / weighted-digraph quantity,
exactly computable per schedule -- this half is solved machinery
([[theory/g2_divergence/realization/L89_level2_density_barrier/_index|L89]]'s
weight argument gives certified upper bounds via exact positive-vector
certificates, per schedule, per level). (b2) Prove that the minimum over
stationary schedules of that exponent equals the game value sup: LP
duality between the Bellman recursion of the finite-horizon
split-adversary game and stationary schedules -- the local-to-global step
relating the fixed-composition game value to the infinite-tree spectral
radius. (b2) is the open half, at every k >= 2.

**Why the weak route already ships barriers.** Any stationary sigma
whose certified exponent is < 1 proves the level-k density barrier with
no equality needed -- that route needs only (b1), the cap normalization
(gap R-a, resolved by root-size normalization), and one explicit schedule
per level. It is delivered at k = 2
([[theory/g2_divergence/realization/L89_level2_density_barrier/_index|L89]]:
gamma*_2 <= log2(191/125)) and k = 3 (L113: gamma*_3 < 7875/10000). What
equality would add: the certified upper-bound sequence would become the
exact value sequence, turning the freedom-stratification data (L113's
Remark S) into a theorem about gamma*_k itself and giving the sup
question sup_k gamma*_k = 1 a computable attack from above.
