---
name: theory/g1_tower/L3827_prefix_series_root_removal
desc: "Removing the known binary root has exact coefficients and gives no radius-product gain on a regular normalized path."
tags: []
sources: []
id: L3827
statement: |
  For one infinite positive integer path 2^K_i m_(i+1)=3^D_i m_i+C_i
  with positive integer clocks, banks and tolls prime to six,
  K_i tending to infinity and C_i<=2^(.951K_i), put N_i=sum_(t<i)K_t,
  S_i=sum_(t<i)D_t and M=m_0. The series
  F(z)=sum_(i>=0) C_i 3^(-S_(i+1)) z^N_i is not rational and
  F(2)=-M in Q_2. For F(z)+M=(z-2)G(z),
  [z^n]G=-2^(N_(i+1)-n-1)m_(i+1)/3^S_(i+1) whenever N_i<=n<N_(i+1).
  If additionally K_i=o(N_i) and log2 m_i/N_i tends to finite c'>=0,
  the real and 3-adic radii of F are 2^(1+c') and 2^(-(1+c')),
  and its radii at all other primes are one. The real and 3-adic
  radii of G are 2 and 2^(-(1+c')), and its other prime radii are
  one. Thus product_v R_v(G)=2^(-c')<=1. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:20:52Z
---

# theory/g1_tower/L3827_prefix_series_root_removal

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3827_prefix_series_root_removal/_proof|_proof]]: Removing the known binary root has exact coefficients and gives no radius-product gain on a regular normalized path.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent
verification or solution of L527 is asserted.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/complete_centers/_index|The complete-center sketch]] explains the role of this
result and retains the unproved cofinal arithmetic selection.
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/complete_centers/evidence/_index|The portable evidence]] replays the original
finite integer histories and checks the stated exact formulas and controls.
Finite checks do not prove an infinite-history supplier.

## Roadmap

The stated result is closed at author standing. Its role in a proof of
L527 still requires the explicitly open supplier in the linked sketch.
