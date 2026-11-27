---
name: theory/g1_tower/L3810_actual_word_phase_windows
desc: Consecutive complete reset words retain phase conservation and bound large ternary jumps by the preceding clock.
tags: []
sources: []
id: L3810
statement: |
  For complete shortcut-T reset segments beginning and ending with an even
  letter, let G_i be length, o_i odd count, d_i>=1 selected odd-run depth,
  w_i=v3(x_i+1), zeta_i=d_i+w_i, and m_i=(x_i+1)/(2^d_i 3^w_i).
  For any consecutive grouping whose normalized D_i is positive,
  K_i=G_i+d_(i+1), D_i=zeta_i+o_i-w_(i+1), C_i=A_i/3^w_(i+1).
  Writing a=log2(3), n_i=G_i-o_i and X_i=aD_i-log2 C_i, for i>=1 one has
  D_i=K_i+zeta_i-zeta_(i+1)-n_i,
  C_(i-1)<=3^(K_(i-1)-zeta_i-1),
  a zeta_i>=K_(i-1)-log2 C_(i-1)+(a-1)d_i-1,
  a zeta_i-n_i<X_i<=a zeta_i<=a(K_(i-1)-1)-log2 C_(i-1).
  If preceding tolls obey log2 C<=951K/1000 and K_i tends to infinity,
  then along any subsequence D_i/K_i tends to infinity if and only if
  K_i/K_(i-1) tends to zero. The original phase is fixed on one ordinary
  integer history. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-28T17:03:10Z
updated: 2026-10-28T17:03:10Z
---

# theory/g1_tower/L3810_actual_word_phase_windows

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3810_actual_word_phase_windows/_proof|_proof]]: Consecutive complete reset words retain phase conservation and bound large ternary jumps by the preceding clock.

***

The [proof](_proof.md) gives the exact statement at author standing. No independent review, formal verification or solution of L527 is claimed.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/phase_transport/_index|The phase and center account]] places this result in the still-open whole-history argument. Its [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/phase_transport/evidence/_index|finite evidence]] checks complete integer words and both rational prices without asserting an infinite realization.

## Roadmap

The stated finite or conditional result is closed at author standing. The whole-history supplier and arbitrary-length fixed-bank cycle bound remain open.
