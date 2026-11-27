---
name: theory/g1_tower/L3805_adaptive_word_prefix_price
desc: Even adaptively chosen actual-word prefix centers pay essentially the entire binary clock with both endpoint heights and the full gcd retained.
tags: []
sources: []
id: L3805
statement: |
  Consider a compatible positive normalized word path as in L3804, with
  m_0=M, N_i=sum_(t<i)K_t, S_i=sum_(t<i)D_t,
  r_i=3^z_i m_i-1>=2, z_i>=1, and U_i=2^N_i m_i/3^S_i.
  For any e<j put A_e=2^N_e r_e/3^(S_e+z_e), q0=A_e-M,
  qj=-3^(-z_j), and B=m_j+qj. Clear both denominators in A_e,B,
  then divide the pair (3^S_j A_e, 2^N_j B-3^S_j A_e) by its full
  common factor to obtain the primitive rational direction (P,Q).
  Let out(Q) remove the powers of two and three from abs(Q),
  H(u/d)=max(abs(u),d) in lowest terms, and
  W=(M+1)H(q0)H(qj)out(Q). Then
   W>=2^N_j (U_e/U_j) 3^(z_j-1) r_e/(r_e+1) (r_j+1)/r_j
    >=(2/3)2^N_j U_e/U_j.
  If also C_i^1000<=2^(951K_i) and K_i tends to infinity, no choices
  e=e(j)<j in this family satisfy W<=2^((1-delta)N_j) cofinally for
  any fixed delta>0. [map: shortcut T]
status: proved
tier: 0
depends_on: [L3798, L3804]
created: 2026-10-28T12:50:00Z
updated: 2026-10-28T13:04:48Z
---

# theory/g1_tower/L3805_adaptive_word_prefix_price

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3805_adaptive_word_prefix_price/_proof|_proof]]: Even adaptively chosen actual-word prefix centers pay essentially the entire binary clock with both endpoint heights and the full gcd retained.

***

The [proof](_proof.md) establishes the stated scope. This is an
author-recorded result, tier 0, with no independent review or formal
verification. It does not settle L527 or L3797.

**Dependency roles.** [[theory/g1_tower/L3798_two_boundary_primitive_price/_index|L3798 fixes the fully paid primitive price]]; [[theory/g1_tower/L3804_normalized_word_restoration/_index|L3804 supplies the compatible post-run segment and its exact letter counts]].

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/_index|word-return and center-selection approach]] explains
how the result constrains the open one-integer argument. Its
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/evidence/_index|portable finite evidence]] checks the identities
and controls without asserting any infinite realization.

## Roadmap

The stated result is closed at author standing. The cofinal selection and
arbitrary-length per-bank minimum-clock obligations remain open.
