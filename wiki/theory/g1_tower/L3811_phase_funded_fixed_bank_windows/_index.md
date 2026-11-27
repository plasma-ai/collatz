---
name: theory/g1_tower/L3811_phase_funded_fixed_bank_windows
desc: Each fixed departure window after a recurrent fixed bank is negligible relative to its preceding arrival clock.
tags: []
sources: []
id: L3811
statement: |
  Assume an infinite normalized positive integer path with positive integer
  D_i,K_i, banks and tolls prime to six, K_i tending to infinity and
  C_i<=2^(951K_i/1000), together with the actual-word phase bounds of
  L3810. If m_e=b along an unbounded sequence of indices for fixed b,
  then for every fixed r>=1,
  (sum_(i=e..e+r-1) K_i)/K_(e-1) tends to zero,
  liminf log2(m_(e+r))/K_(e-1)>=49/1000,
  liminf log2(m_(e-1))/K_(e-1)>=49/1000,
  and liminf log2(3)*zeta_e/K_(e-1)>=49/1000.
  The constants used are allowed to depend on r; no growing-window or
  arbitrary-length cycle estimate is asserted. [map: shortcut T]
status: proved
tier: 0
depends_on: [L3810]
created: 2026-10-28T17:03:10Z
updated: 2026-10-28T17:03:10Z
---

# theory/g1_tower/L3811_phase_funded_fixed_bank_windows

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3811_phase_funded_fixed_bank_windows/_proof|_proof]]: Each fixed departure window after a recurrent fixed bank is negligible relative to its preceding arrival clock.

***

The [proof](_proof.md) gives the exact statement at author standing. No independent review, formal verification or solution of L527 is claimed.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/phase_transport/_index|The phase and center account]] places this result in the still-open whole-history argument. Its [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/phase_transport/evidence/_index|finite evidence]] checks complete integer words and both rational prices without asserting an infinite realization.

**Dependency role.** [[theory/g1_tower/L3810_actual_word_phase_windows/_index|L3810 supplies the incoming phase and preceding-clock inequalities]].

## Roadmap

The stated finite or conditional result is closed at author standing. The whole-history supplier and arbitrary-length fixed-bank cycle bound remain open.
