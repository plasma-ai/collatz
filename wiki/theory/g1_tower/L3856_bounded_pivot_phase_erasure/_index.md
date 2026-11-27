---
name: theory/g1_tower/L3856_bounded_pivot_phase_erasure
desc: Full signed phase erasure at one original pivot has an exact packet congruence and a complete bounded weighted optimizer.
tags: []
sources: []
id: L3856
statement: |
  All logarithms are base two. For a nonzero integer n, out(n) removes
  all factors of 2 and 3 from |n|. Include the negative endpoint in every
  integer zero relation, divide all coordinates by their full gcd, and put
  H=max absolute coordinate, W=product of outside parts, R=H/W, Phi=log R.
  All local three-coordinate relations used by an upper premise are nonzero.
  The statements below are algebraic; no asymptotic estimate is inferred
  from a finite check.

  Given positive original prefix P_i=2^b 3^(p+d)u, pivot
  t_i=2^b 3^p C and endpoint z=2^N v with p,d>=0,N>b and C,u,v
  prime to six, the outputs A_a=2^(b+a)3^p u and B_a=z-A_a admit
  the prescribed one-pivot integer lift iff
  2^a=3^d modulo C/gcd(C,u). Its pivot column is (-M_a,1+M_a),
  M_a=(3^d-2^a)u/C; source and other columns retain their stated sides.
  Its exact mass is sum_(j!=i)|t_j|+(|M_a|+|1+M_a|)|t_i|.
  Excluding B_a=0, D_a=log(R_original/R_a), S_a=log H_a give a
  complete transport price. For every finite exponent window 0<=a<=Amax,
  the maximum R_a^64/H_a is found exactly by the finite congruence
  solver and balance-neighbor reduction stated in the proof: include
  a=N-b, endpoints, nearest nonzero candidates on either side of real
  balance in each ternary root class, intersected with packet feasibility.
  No all-height optimum or cofinal H1 cost bound is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T21:30:00Z
updated: 2026-10-27T21:35:44Z
---

# theory/g1_tower/L3856_bounded_pivot_phase_erasure

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3856_bounded_pivot_phase_erasure/_proof|_proof]]: Proof and exact scope of L3856.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
states the hypotheses, complete prices, and finite scope. No independent
verification or proof of L527 is asserted.

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/_index|paid-consumer argument]] explains the remaining
cofinal weighted bound and original-source obligations. Its
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/evidence/_index|executable evidence]] reconstructs the finite
witnesses and both control charts.

## Roadmap

The stated algebraic result is complete at author standing. The cofinal
weighted upper consumer and signed source-rank theorem remain open.
