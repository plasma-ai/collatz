---
name: theory/g1_tower/L3852_signed_circuit_conservation
desc: An exact outside-factor and height conservation identity for paid trivalent integer split-and-merge circuits.
tags: []
sources: []
id: L3852
statement: |
  All logarithms are base two. For a nonzero integer n, out(n) removes
  all factors of 2 and 3 from |n|. Include the negative endpoint in every
  integer zero relation, divide all coordinates by their full gcd, and put
  H=max absolute coordinate, W=product of outside parts, R=H/W, Phi=log R.
  All local three-coordinate relations used by an upper premise are nonzero.
  The statements below are algebraic; no asymptotic estimate is inferred
  from a finite check.

  Let a finite trivalent integer flow have nonzero incident values at
  each vertex, primitive external data consisting of the original leaves
  and negative endpoint, and each internal edge incident to two vertices.
  Let g_v be the full gcd at vertex v, S=sum_v log H_v,
  D=Phi_original-sum_v Phi_v, and
  Q_circ=2 sum_internal_edges log out(x_e)-3 sum_v log out(g_v).
  Then D+S=log H_original+Q_circ. At every outside prime-power level,
  2 E_internal-3 V_3=V_1-E_external, where V_j counts vertices with
  j divisible incident edges. These are identities; neither supplies
  a favorable cofinal upper bound on epsilon S+D.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T21:30:00Z
updated: 2026-10-27T21:35:44Z
---

# theory/g1_tower/L3852_signed_circuit_conservation

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3852_signed_circuit_conservation/_proof|_proof]]: Proof and exact scope of L3852.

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
