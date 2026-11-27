---
name: theory/g1_tower/L3826_fixed_packet_primitive_loss
desc: "Fixed-dimensional primitive packet estimates retain their full gcd, true norm and nonvanishing hypotheses."
tags: []
sources: []
id: L3826
statement: |
  For each fixed positive integer d and epsilon>0 there is c_d(epsilon)>=0
  such that, for nonzero integers z_1,...,z_d with every nonempty subsum
  nonzero, writing X=sum z_l, N=v2(X), beta=min_l v2(z_l), and
  g=gcd_l |z_l|, one has
  N-beta-sum_l log2 out(z_l/g)<=epsilon log2 max_l |z_l/g|+c_d(epsilon).
  Here out(n)=|n|/(2^v2(n)3^v3(n)). For positive summands the norm can
  be replaced by X. For a positive integer path
  2^K_i m_(i+1)=3^D_i m_i+C_i, with positive integer clocks and banks
  and tolls prime to six, put M=m_0, N_i=sum_(t<i)K_t,
  S_i=sum_(t<i)D_t, N=N_j, S=S_j. Its full-prefix row has source
  3^S M and toll leaves 2^N_i 3^(S-S_(i+1))C_i. If C_i<=2^(.951K_i), any
  partition into at most d packets separating the source and first toll
  has fresh outside cost sum_l log2 out(P_l/g)-log2 M-sum_i log2 C_i
  at least .049N-log2 M-epsilon log2 X-c_d(epsilon), after enlarging
  c_d to cover all term counts at most d. No bound uniform in d is asserted.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:20:52Z
---

# theory/g1_tower/L3826_fixed_packet_primitive_loss

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3826_fixed_packet_primitive_loss/_proof|_proof]]: Fixed-dimensional primitive packet estimates retain their full gcd, true norm and nonvanishing hypotheses.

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
