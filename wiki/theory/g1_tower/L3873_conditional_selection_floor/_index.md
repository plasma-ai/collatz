---
name: theory/g1_tower/L3873_conditional_selection_floor
desc: A fixed-dimensional norm premise bounds the reward of every sparse selection of primitive triples.
tags: []
sources: []
id: L3873
statement: >
  Fix q in {3,5} and define Phi(T)=log2 H(T)-sum log2 out_q(T_j) on primitive nonzero integral zero-sum triples. Assume explicitly that for every eta>0 there is C(q,eta)>=0 with Phi(T)<=eta log2 H(T)+C(q,eta) for all such triples. For any epsilon>0, original norm Phi_I and m selected triples, put S=sum log2 H(T) and D=Phi_I-sum Phi(T). Then D+epsilon S>=Phi_I-m C(q,epsilon). Only finitely many primitive triples have Phi(T)-epsilon log2 H(T)>=0. Consequently any selection with m=o(K) has total weighted reward at most o(K). This is a conditional selection bound, not an impossibility theorem for H1-dependent contradictions or for all signed source-polynomial constructions.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T18:35:00Z
updated: 2026-10-28T18:45:26Z
---

# theory/g1_tower/L3873_conditional_selection_floor

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3873_conditional_selection_floor/_proof|_proof]]: Conditional reward floor, finite positive motifs, and the exact limit of the sparse-selection conclusion.

***

**Standing.** Author-recorded conditional proof, tier 0. The norm estimate in
the statement is an explicit hypothesis; this card neither proves it nor
imports a new external theorem. There is no independent review or L527 solution.

The [proof](_proof.md) fixes the scope of sparse selection. The
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/norm_and_cuts|complete source ledger]]
retains the endpoint valuation refunds that a selected-triple comparison must pay.

**How to verify.** Read the proof. The exact ledger and boundary examples run
through the shared [evidence entry point](../../../research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evidence/main.py).
The finite checks do not certify the quantified norm hypothesis.

## Roadmap

The conditional deduction is complete. A cofinal H1 supplier for a contradictory
upper price, or a distinct fully paid source-polynomial gain, remains open.
