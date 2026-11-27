---
name: theory/g1_tower/L3822_chronological_center_clock_bound
desc: "Local clocks are at most linear in the accumulated clock, and small chronological targets give no fixed proximity surplus."
tags: []
sources: []
id: L3822
statement: |
  Let one fixed infinite positive integer path satisfy
  2^K_i m_(i+1)=3^D_i m_i+C_i, with positive D_i,K_i, banks and tolls
  prime to six, K_i tending to infinity, C_i<=2^(.951K_i), and
  log2(m_j/M)<=(log2(3)-1)N_j+c, where M=m_0 and N_j=sum_(i<j)K_i.
  There is a fixed B depending on M,c such that K_i<=19N_i+B.
  Assume additionally D_i<=K_(i-1)+K_i-3 for i>=1 and put
  S_j=sum_(i<j)D_i, U_j=2^N_j m_j/3^S_j, h_j=N_j+log2 m_j.
  For any p=p(j)<j with h_p=o(h_j), the all-place proximity over
  {infinity,2,3} of L_p=3^S_p X_0-2^N_p m_p X_1 at
  P_j=[2^N_j m_j:3^S_j] equals
  T(p,j)=N_p+log2(3)S_p+log2 U_j+log2 U_p-log2(U_j-U_p)=o(h_j).
  The coordinate targets together contribute 2h_j-log2 m_j.
  Hence adding any fixed number of such chronological targets gives
  at most 2h_j+o(h_j), without assuming all local clocks are o(N_j).
  [map: shortcut T]
status: proved
tier: 0
depends_on: ['L3826']
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:20:52Z
---

# theory/g1_tower/L3822_chronological_center_clock_bound

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3822_chronological_center_clock_bound/_proof|_proof]]: Local clocks are at most linear in the accumulated clock, and small chronological targets give no fixed proximity surplus.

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
