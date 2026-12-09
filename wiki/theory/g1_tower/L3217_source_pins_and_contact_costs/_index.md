---
name: theory/g1_tower/L3217_source_pins_and_contact_costs
desc: "Integer and rational source pins bound primitive carry forms, with a paired determinant bound and an exact contact-sensitive counterexample."
tags: []
sources: []
id: L3217
statement: |
  For nonnegative integer carry coefficients from a parity prefix and
  a rank-two rectangular quotient as in L3214, write
  a=sum u_k, b=sum beta_k u_k, h=min sum |u_k| over all contact lifts,
  alpha=beta_0, beta=beta_D, and Q=2^H at the complete source rho.
  For a primitive guarded image z=(a,b) in the source lattice, every
  integer r congruent to rho modulo Q satisfies
  Q/h(z)<=max(|r+alpha|,|r+beta|).
  For every nonzero integer pair (p,q) with p congruent to q rho modulo Q,
  an independent pair of source images has paired gain at most
  max(|p+q alpha|,|p+q beta|). The same bound holds for a single image
  when ap+bq is nonzero. Independent-pair gain is also at most
  sqrt(Q(beta-alpha)). At fixed source horizon, increasing the allowed
  degree decreases the quotient norm. Endpoint values alone do not
  determine the norm when contacts remain.
status: proved
tier: 0
depends_on: [L3214]
created: 2026-10-27T18:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L3217_source_pins_and_contact_costs

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3217_source_pins_and_contact_costs/_proof|_proof]]: Integer and rational source pins bound primitive carry forms, with a paired determinant bound and an exact contact-sensitive counterexample. Proof.

***

**Standing.** Author-recorded theorem, tier 0. No independent verification or proof of L527 is claimed.

[[theory/g1_tower/L3214_rectangular_carry_moments/_index|L3214 supplies the full-source moment lift, cost and rational clearing]].

The [proof](_proof.md) gives the full argument. The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/dual_lattice/_index|source-sensitive research sketch]] states the remaining arithmetic gap.

**How to verify.** Read the proof and the dependency scopes. Run the [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/dual_lattice/evidence/_index|exact evidence]] for the finite controls; those computations do not prove an asymptotic H1 estimate.

## Roadmap

The stated source-pin bounds and contact-sensitive counterexample are closed at author standing (tier 0; no independent review or Lean formalization). Discharging the cofinal H1 arithmetic gap in [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/dual_lattice/_index|the dual-lattice research sketch]] remains open.
