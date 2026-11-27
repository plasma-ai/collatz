---
name: theory/g1_tower/L3728_growing_cascade_order
title: Fixed and growing Taylor depth in the ternary cascade
desc: An explicit energy-four graph defeats every fixed Taylor cutoff, while an order growing quartically in the number of scales controls the entire omitted deficit.
tags: []
sources: []
id: L3728
statement: |
  For the integer graph x_t=1+t, N=3^K, K>=1, use the ternary
  cascade of L3727 and define T_J=(1/3)sum_(k<K)sum_(j=1)^J
  integral Z_k^j/j. Its logarithmic mass M_N is at most log 4.
  For every fixed integer J>=1 and K>=5,
  sum delta_k-T_J >= 2(K-5)/(3^(J+3)(J+1)); hence
  log(N+1)-T_J tends to infinity. Conversely, for every J>=1,
  sum delta_k-T_J <= (8/3)K J^(-1/4). In particular
  J=ceil((8K/3)^4) makes log(N+1)-T_J<=log 4+1.
  This graph is a method control, not a shortcut Collatz orbit.
status: proved
tier: 0
depends_on: [L3727]
created: 2026-10-27T22:37:05Z
updated: 2026-10-28T00:20:35Z
---

# Fixed and growing Taylor depth in the ternary cascade

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3728_growing_cascade_order/_proof|_proof]]: The Dirichlet graph supplies an exact cubic product, a positive tail at each high scale, and an integrable quartic lower envelope for that product.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) consists
of an exact phase identity and elementary integral estimates. It does
not rely on sampled integrals or an all-level Collatz premise.

The normalized bidisk multiplier 1-su has complete energy four on this
graph. Thus the failure of every fixed cutoff is a failure of that
certificate class, despite an elementary bounded-energy construction.
The growing cutoff repairs the same control with its entire tail paid.

## Roadmap

The control is closed. The
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/ternary_cascade|ordinary-source estimate]]
needs sufficient total deficit for its actual orbit. The uniform tail
bound in [[theory/g1_tower/L3730_uniform_cascade_tails/_index|L3730]]
pays the approximation error for every finite graph; this line-control
result alone does not supply the cumulative ordinary-source payment.
