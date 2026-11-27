---
name: theory/g1_tower/L3671_proportional_gap_coupled_interpolant
desc: A finite Vandermonde sum solves the combined-source interpolation equations
  and has exact three-adic content.
tags: []
sources: []
id: L3671
statement: Fix a=3, t^20=2, r=t^26/3, z_0=t^295/3^11 and c=3/2. Let N>=1 and m>=N.
  For k=m+1,...,m+N set x_k=r^-k/z_0 and A_k=c^(k+10). For epsilon in {0,1}^N put
  v_k=x_k c^(-epsilon_k), w_epsilon=(-1)^(sum epsilon_k) product A_k^epsilon_k and
  V(v)=product_(i<j)(v_j-v_i). Then P_N(v)=sum_epsilon w_epsilon V(v_epsilon) product_k(v-v_k)
  is a nonzero degree-N polynomial satisfying P_N(x_k)=A_k P_N(x_k/c). After clearing
  its power-of-two coefficient denominators in the basis 1,t,...,t^19, the exact common
  three-adic order is sum_(j=0)^(N-1)(N-j-1)(m+j+12). This is a source interpolant,
  not a descended integer-bank certificate or a cofinal height theorem.
status: proved
tier: 0
depends_on:
- L3663
created: '2026-10-27T16:00:00Z'
updated: 2026-10-27T16:15:43Z
---

# theory/g1_tower/L3671_proportional_gap_coupled_interpolant

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3671_proportional_gap_coupled_interpolant/_proof|_proof]]: A finite Vandermonde sum solves the combined-source interpolation equations and has exact three-adic content. Proof and scope.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
precisely the recorded statement; no independent review or formal verification is
claimed. The fixed proportional-gap tape remains open.

**Dependency roles.** [[theory/g1_tower/L3663_proportional_gap_rational_image/_index|L3663 supplies the two-source parameters whose combined cancellation gives these interpolation equations]].

**Evidence.** [[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The exact construction evidence reconstructs the finite checks and symbolic certificates]].
Finite lattice successes do not establish a cofinal height or basis theorem.

## Roadmap

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/weighted_repairs|The combined-source repair has an exact formula; its useful descended height remains open]].
