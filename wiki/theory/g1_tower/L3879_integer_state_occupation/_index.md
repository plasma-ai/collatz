---
name: theory/g1_tower/L3879_integer_state_occupation
desc: Integer state occupation makes additive source drift negligible compared with record-bank growth on H1.
tags: []
sources: []
id: L3879
statement: |
  Let T be the positive 3x+1 shortcut map and suppose one positive integer
  orbit satisfies H1: its checkpoint depths tend to infinity along pd times.
  On a fixed sufficiently late tail of successive pd anchors, write
  x_(c_i)+1=2^d_i u_i, with u_i positive odd, and retain the complete rows
  3^D_i u_i+A_i=2^k_i u_(i+1), D_i=d_i+o_i, k_i=G_i+d_(i+1),
  A_i=sum_(even t in the G_i-letter stretch)2^t 3^(odd letters after t),
  with 3d_(i+1)>2G_i. Put P_N=sum_(i<N)D_i, K_N=sum_(i<N)k_i,
  Gamma_N=(log2 3)P_N-K_N, U_N=max_(0<=i<=N)u_i, and
  Z_N=sum_(i<N)-log2(1-A_i/(2^k_i u_(i+1))). Then U_N tends to infinity,
  Z_N=o(log2 U_N), and max_(0<=i<=N)Gamma_i/log2 U_N tends to 1.
  In particular the cumulative multiplier phase is not bounded above.
  Moreover Gamma_N>=-log2 u_0-Z_N, and at record-bank indices
  Gamma_N/log2 u_N tends to 1. For every finite segment of these rows
  whose destination depths are at least h>=1, its additive-log sum is at
  most T_h/((1-w^h)ln 2)+T_h log2 U/(2(1-w^h)), where w=15/16,
  T_h=w^h/(1-w), and U is its largest bank. The proof counts distinct
  ordinary integer states (d,u), not distinct banks. It uses L3863 only
  to exclude bounded U_N and L3865 for the complete positive toll bound.
  No positive linear rate in K_N, convergence of Gamma_N, finite total
  normalized source sum, or upper signed-transport price is asserted.
status: proved
tier: 0
depends_on: [L3863, L3865]
created: 2026-10-28T23:04:43Z
updated: 2026-10-28T23:18:54Z
---

# theory/g1_tower/L3879_integer_state_occupation

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3879_integer_state_occupation/_proof|_proof]]: Proof of the weighted integer-state occupation estimate and the record-bank phase consequence.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the
finite occupation estimate and its stated asymptotic consequences. No
independent examination or proof of L527 is asserted.

**Dependency roles.** [[theory/g1_tower/L3865_pd_chain_clock_budget/_index|L3865
supplies the complete ordered-toll bound and the eventual positive-clearance
geometry]]. [[theory/g1_tower/L3863_future_minimum_state_scale/_index|L3863
excludes bounded original banks along H1]], retaining its held
fixed-dimensional input through L1452. The elementary occupation estimate
itself does not need that latter input.

**Area frame.** [[theory/g1_tower/_index|The g1 tower area studies positive
integer realization of the tending-depth horn]]. The
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/integer_source/sketch|complete signed-source sketch]] consumes this result only
to exclude bounded-above multiplier phase. The
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/integer_source/growing_phase|large positive-phase cofactor and height gap]]
remains open. [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/integer_source/occupation|The applications]] keep the distinct-bank
scope countertest and a slow balanced family exclusion. The
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/integer_source/evidence/_index|executable evidence]] reconstructs complete native
rows, exact products, state-packing tests and the source-chart controls.

## Roadmap

The stated necessary condition is proved at author standing. A cofinal
paid upper price on the remaining large-phase H1 class is not supplied.
