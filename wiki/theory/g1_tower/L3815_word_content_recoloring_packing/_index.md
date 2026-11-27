---
name: theory/g1_tower/L3815_word_content_recoloring_packing
desc: Complete-word tolls bound reused bank content and the size of a block that can change between two cheap positive partitions.
tags: []
sources: []
id: L3815
statement: |
  For consecutive complete positive normalized shortcut-T word blocks,
  put B_pq=2^L m_q-3^T m_p, L=N_q-N_p, T=S_q-S_p and let zeta_q be
  the terminal phase. Then 0<B_pq<=3^(L-zeta_q-1) and gcd(m_p,m_q)|B_pq.
  At a fixed endpoint j, take two distinct positive two-group partitions of
  the same full prefix, with carry-only sums Y,Yprime and outside contents
  g=gcd(m_j,Y), gprime=gcd(m_j,Yprime). If [p,q) spans exactly the changed
  indices, their signed difference after removing 2^N_p*3^(S_j-S_q) is
  nonzero H with abs(H)<=B_pq, gcd(g,gprime)|out(H), and
  g*gprime/m_j<=gcd(g,gprime)<=B_pq. On a fixed infinite slow-clock floor
  path as in L3814, if both primitive budgets are <=(1-delta)N_j, then
  L>=zeta_q+1+delta*N_j/log2(3)-o(N_j). For 0<delta<=1/2 and fixed
  integer k with k*delta>1, one compatible two-coloring (no retroactive
  recoloring) cannot have k
  consecutive sufficiently late endpoints all satisfying that budget.
  Sparse cofinal selection and global recoloring are not excluded. [map: shortcut T]
status: proved
tier: 0
depends_on: [L3810, L3814]
created: 2026-10-28T19:40:50Z
updated: 2026-10-28T19:52:06Z
---

# theory/g1_tower/L3815_word_content_recoloring_packing

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3815_word_content_recoloring_packing/_proof|_proof]]: Complete-word tolls bound reused bank content and the size of a block that can change between two cheap positive partitions.

***

The [proof](_proof.md) is author-recorded. No independent verification or solution of L527 is claimed.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/_index|The complete-word and joint-center sketch]] explains the remaining cofinal price obligation. Its [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/evidence/_index|finite exact evidence]] tests the stated formulas on complete positive integer histories; the universal deductions are the written proof.

**Dependency roles.** [[theory/g1_tower/L3810_actual_word_phase_windows/_index|L3810 supplies complete-word normalization and phase balance]]; [[theory/g1_tower/L3814_positive_partition_source_position/_index|L3814 supplies the primitive source-position and necessary-content inequalities]].

## Roadmap

The stated result is closed at author standing. A cofinal supplier on one fixed integer path remains open; these necessary restrictions and exact constructions do not supply it.
