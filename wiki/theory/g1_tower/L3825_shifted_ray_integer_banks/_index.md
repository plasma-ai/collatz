---
name: theory/g1_tower/L3825_shifted_ray_integer_banks
desc: "Shifted endpoint rays preserve an exact integer lattice, and source integrality alone can miss a rational endpoint bank."
tags: []
sources: []
id: L3825
statement: |
  Fix ordinary integers M,m_j,m_k satisfying 2^N_j m_j=3^S_j M+B_j
  and 2^L m_k=3^T m_j+B, where N_k=N_j+L, S_k=S_j+T and all clocks
  are positive. For positive coprime rays (r_i,b_i), let
  Q_i=2^N_i b_i-3^S_i r_i be nonzero,
  Delta_i=r_i m_i-b_i M, and Lambda=2^L b_k r_j-3^T b_j r_k.
  Then B_j Lambda-Q_j r_k B=Q_k Delta_j-2^L Q_j Delta_k.
  All integral defect solutions differ by
  (Delta_j',Delta_k')=(Delta_j,Delta_k)-u(2^L Q_j,Q_k)/g_star,
  u integer, g_star=gcd(|2^L Q_j|,|Q_k|). Their reconstructed banks are
  M'=M+2^N_k u/g_star, m_j'=m_j+2^L 3^S_j u/g_star,
  m_k'=m_k+3^S_k u/g_star. All three are integers iff g_star divides u;
  M' alone is integer iff g_star/gcd(g_star,2^N_k) divides u.
  For the actual 507 word, banks (127,143,161), clocks (3,6,2,4),
  tolls B_j=B=1 and rays (2,1),(4,1), g_star=20 and u=5 gives
  positive banks (143,161,725/4) with integral defects (179,582).
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:20:52Z
---

# theory/g1_tower/L3825_shifted_ray_integer_banks

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3825_shifted_ray_integer_banks/_proof|_proof]]: Shifted endpoint rays preserve an exact integer lattice, and source integrality alone can miss a rational endpoint bank.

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
