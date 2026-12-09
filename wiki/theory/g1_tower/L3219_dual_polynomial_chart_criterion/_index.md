---
name: theory/g1_tower/L3219_dual_polynomial_chart_criterion
desc: "Cofinal polynomial decay of full paid charts is equivalent to a cofinal polynomial lower bound for the complete dual minimum, whose endpoint is explicit."
tags: []
sources: []
id: L3219
statement: |
  Fix one old normalized coefficient norm g_* on R^2 and the
  nonnegative carry series of a parity word. For its rank-two
  rectangular quotients at later normal cuts, let J_N,D
  be L3218's complete-source dual minimum. Existence of cofinal full
  rational lift charts with normalized operator C_N<=K N^-epsilon,
  for some epsilon>0 and finite K, is equivalent to a cofinal lower
  bound J_N,D>=c N^delta for some c,delta>0. The forward construction
  can be chosen with the paid guards of L3206. Allowing any N/2<=D<N
  is equivalent for this existence criterion to taking D=N-1. At that
  endpoint J is the minimum of max(|p+q beta_0|,|p+q beta_(N-1)|)
  over the complete-source dual lattice. On a hypothetical actual
  positive-integer H1 orbit of M, this minimum equals M+beta_(N-1)
  at every sufficiently late such cut. No cofinal polynomial lower
  bound is asserted; one would contradict L3195 and imply L527.
status: proved
tier: 0
depends_on: [L3195, L3206, L3214, L3215, L3218]
created: 2026-10-27T18:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L3219_dual_polynomial_chart_criterion

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3219_dual_polynomial_chart_criterion/_proof|_proof]]: Cofinal polynomial decay of full paid charts is equivalent to a cofinal polynomial lower bound for the complete dual minimum, whose endpoint is explicit. Proof.

***

**Standing.** Author-recorded theorem, tier 0. No independent verification or proof of L527 is claimed.

[[theory/g1_tower/L3195_h1_subpolynomial_carry/_index|L3195 supplies the one-integer ceiling]], [[theory/g1_tower/L3206_paid_guarded_source_charts/_index|L3206 pays the charts]], [[theory/g1_tower/L3214_rectangular_carry_moments/_index|L3214 supplies the rectangular lift]], [[theory/g1_tower/L3215_endpoint_primitive_saturation/_index|L3215 supplies the endpoint norm]], and [[theory/g1_tower/L3218_guarded_contact_dual_minimum/_index|L3218 supplies the complete dual comparison]].

The [proof](_proof.md) gives the full argument. The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/dual_lattice/_index|source-sensitive research sketch]] states the remaining arithmetic gap.

**How to verify.** Read the proof and the dependency scopes. Run the [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/dual_lattice/evidence/_index|exact evidence]] for the finite controls; those computations do not prove an asymptotic H1 estimate.

## Roadmap

The stated equivalence between paid-chart polynomial decay and the dual-minimum lower bound is closed at author standing (tier 0; no independent review or Lean formalization). Proving that cofinal dual-minimum lower bound in [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/dual_lattice/_index|the dual-lattice research sketch]] remains open.
