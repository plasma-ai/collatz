---
name: theory/g1_tower/L3802_fixed_length_floor_cycle_bound
desc: Evertse bounds total clock for floor cycles through each fixed bank and at each fixed length, with the length-dependent constant retained.
tags: []
sources: []
id: L3802
statement: |
  For every fixed positive bank b prime to six, every fixed integer
  r>=1 and every epsilon with 0<epsilon<49/1000, there is a constant
  C_(epsilon,r), independent of b and the cycle, such that every
  positive integer r-edge cycle through b satisfying
  2^K_i m_(i+1)=3^D_i m_i+C_i, positive integers D_i,K_i, banks and tolls
  prime to six, and C_i^1000<=2^(951 K_i), obeys
  (49/1000-epsilon)sum_i K_i <= (1+epsilon)log_2(b)+C_(epsilon,r).
  For r=1 the stronger bound
  (49/1000-epsilon)K+log_2(b)<=C_epsilon holds.
  The input is Evertse (1984), Theorem 2, display (14), at each fixed
  dimension r. No bound uniform in r is asserted. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-28T11:10:47Z
updated: 2026-10-28T11:07:20Z
---

# theory/g1_tower/L3802_fixed_length_floor_cycle_bound

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3802_fixed_length_floor_cycle_bound/_proof|_proof]]: Evertse bounds total clock for floor cycles through each fixed bank and at each fixed length, with the length-dependent constant retained.

***

The [proof](_proof.md) gives the exact finite algebra and the stated
scope. This is an author-recorded result, tier 0; no independent review,
formal verification, or solution of L527 is claimed.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/_index|endpoint-direction approach]] explains its role in
the open cofinal upper-charge construction. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/evidence/_index|portable finite evidence]] checks the displayed
identities and controls; its finite domains do not prove an infinite-path
exclusion.

**Source input.** [[../library/evertse_1984_sums_of_s_units/_index|Evertse (1984), Theorem 2, page 228, display (14)]] supplies the fixed-dimensional arithmetic inequality. The application is re-derived here; no moving-target theorem is used.

## Roadmap

The stated result is closed at author standing. The cofinal supplier and the arbitrary-length fixed-bank cycle obligation remain open; neither follows by passing to a growing dimension in a fixed-dimensional constant.
