---
name: theory/g1_tower/L3218_guarded_contact_dual_minimum
desc: "The complete source-consistent dual lattice determines guarded paired gain within the universal factor 28."
tags: []
sources: []
id: L3218
statement: |
  Let h be the rank-two rectangular quotient norm of L3214 at a
  complete parity prefix with integer carry coefficients,
  with contact matrix A, moment matrix V having rows (1,beta_k),
  complete source Q=2^H and rho. Define
  Gamma(p,q)=min_lambda ||p+q beta-A lambda||_infinity and
  J=min{Gamma(p,q): (p,q) in Z^2 minus zero, p=q rho modulo Q}.
  Let G be the supremum of Q/max(h(z),h(z')) over independent
  primitive source images with odd slopes and 3|a, 3 not|b.
  Then J/28<=G<=J. If M=rho modulo Q has a contact lift of (1,-M)
  of cost R and R Gamma(M,1)<=Q, then J=Gamma(M,1).
  If the latter inequality is strict, the only minimizing pins are
  plus and minus (M,1). The dual minimum must include dyadically
  imprimitive pairs; it is not an upper bound on a single form.
status: proved
tier: 0
depends_on: [L3206, L3214]
created: 2026-10-27T18:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L3218_guarded_contact_dual_minimum

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3218_guarded_contact_dual_minimum/_proof|_proof]]: The complete source-consistent dual lattice determines guarded paired gain within the universal factor 28. Proof.

***

**Standing.** Author-recorded theorem, tier 0. No independent verification or proof of L527 is claimed.

[[theory/g1_tower/L3214_rectangular_carry_moments/_index|L3214 supplies the rank-two rational quotient]], and [[theory/g1_tower/L3206_paid_guarded_source_charts/_index|L3206 supplies the explicitly paid parity and ternary guards]].

The [proof](_proof.md) gives the full argument. The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/dual_lattice/_index|source-sensitive research sketch]] states the remaining arithmetic gap.

**How to verify.** Read the proof and the dependency scopes. Run the [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/dual_lattice/evidence/_index|exact evidence]] for the finite controls; those computations do not prove an asymptotic H1 estimate.

## Roadmap

The stated factor-28 guarded dual-lattice equivalence is closed at author standing (tier 0; no independent review or Lean formalization). Establishing a cofinal polynomial lower bound on the dual minimum in [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/dual_lattice/_index|the dual-lattice research sketch]] remains open.
