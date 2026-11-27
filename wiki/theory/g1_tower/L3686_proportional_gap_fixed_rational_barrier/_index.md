---
name: theory/g1_tower/L3686_proportional_gap_fixed_rational_barrier
desc: "Fixed rational recipes in the two window parameters have negative quadratic primitive margins."
tags: []
sources: []
id: L3686
statement: "Assume the rational finite-place Subspace Theorem. Fix h>=2, odd a>=3, eta=+/-1 and a phase m=10n+s. If the three field inputs are fixed rational functions over Q(t), t^20=2, of x=(t^26/a)^m and y=(a/2)^m, satisfying the five descent equations cofinally, then every nonzero-leading primitive integer output Q_m has actual nonzero dyadic value v2(Q_m(rho))=(13/20)m^2+O(m) and log2||Q_m||_1 >=(log2 a)m^2/2-O(m). Its primitive margin is eventually negative quadratic. Finite menus and arbitrary common scalar multiples obey the same conclusion. The theorem does not cover growing parameter degrees or arbitrary integral reduced inputs."
status: proved
tier: 0
depends_on:
- L3663
- L3667
- L3685
created: '2026-10-28T00:40:00Z'
updated: 2026-10-28T00:46:01Z
---

# theory/g1_tower/L3686_proportional_gap_fixed_rational_barrier

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3686_proportional_gap_fixed_rational_barrier/_proof|_proof]]: Fixed rational recipes in the two window parameters have negative quadratic primitive margins. Proof and scope.

***

**Standing.** Author-recorded, tier 0. The proof establishes the stated
interfaces or obstruction only. No independent verification or tape
exclusion is claimed.

[[theory/g1_tower/L3686_proportional_gap_fixed_rational_barrier/_proof|The proof records all hypotheses and the remaining limitations]].

**Dependencies.** [[theory/g1_tower/L3663_proportional_gap_rational_image/_index|L3663]], [[theory/g1_tower/L3667_proportional_gap_weighted_descent/_index|L3667]], [[theory/g1_tower/L3685_proportional_gap_fixed_window_lift/_index|L3685]]. The proof identifies their roles.

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|Exact finite evidence]] supplements the mathematical argument; it proves no cofinal estimate.

## Roadmap

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/reverse_pade|Growing-degree reverse Padé forms evade the fixed-degree hypothesis]], but their complete cofinal coefficient-height bound is open. Arbitrary quotient reduction also remains open.
