---
name: theory/models_computation/pair_trace/L6048_guarded_gain_neighborhoods
desc: "Actual excess classes never vanish at a unit endpoint, and nearby fully guarded gains coexist with a tight positive integer."
tags: []
sources: []
id: L6048
statement: |
  In the nonperiodic positive-source setting of L6045, suppose a unit
  endpoint x_t has original count O and let c=2^(t-4O). For every
  k>=1, b_k>=(c/Gamma)^2(9/256)^k>0. For each k>=1 there
  is a fully guarded gaining ternary subball in n+3^k Z_3, realized
  by positive integer pairs with the same finite original parity word
  but a changed start. At the singleton endpoint 7, Gamma=1, b_1=3/5,
  every positive excess class is infinite, and the relaxed survivor
  in 7+3 Z_3 is closed, nowhere dense, of conditional measure at least
  2/5, and of density one at 7. Distinct starts with the same length-t
  binary word and k ternary digits differ by a multiple of 2^t 3^k.
status: proved
tier: 0
depends_on: [L6045]
created: 2026-10-27T22:00:00Z
updated: 2026-10-27T22:09:29Z
---

# theory/models_computation/pair_trace/L6048_guarded_gain_neighborhoods

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6048_guarded_gain_neighborhoods/_proof|_proof]]: Short unit inverses and full all-odd guards create ternary holes without selecting their center.

[[theory/models_computation/pair_trace/L6048_guarded_gain_neighborhoods/evidence/_index|evidence/]]: actual excess classes and full guarded gains near a tight integer.

***

Use the actual orbit, bounded capacity $J_s\leq R$, nonperiodic
endpoints, attained incoming envelope $\Gamma$, and disjoint excess
classes $b_k$ of
[[theory/models_computation/pair_trace/L6045_integer_conditioning_bound/_index|the integer conditioning bound]].
All sources here are unrestricted positive integers; a unit means
coprime to three, and does not change the domain of the supremum.

The [proof](_proof.md) constructs unit cuts at every excess and retains
the entire conductor after prepending enough odd steps. The gaining
integer starts it produces differ from the fixed start $n$. Even a
closed survivor with no interior can contain an actual tight positive
integer: endpoint seven gives the stated example. No infinite actual
survivor or all-start arrival theorem is asserted.

The [evidence](evidence/_index.md) checks 48 complete gaining pairs,
the endpoint-seven classes, both control cycles and isolation inside
the original annulus. All standing is author-recorded, tier 0.

## Roadmap

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/source_entry/dense_diagonal|The fixed-integer gap]]
records the missing selector at the unchanged start.
