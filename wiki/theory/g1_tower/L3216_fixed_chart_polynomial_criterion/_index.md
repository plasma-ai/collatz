---
name: theory/g1_tower/L3216_fixed_chart_polynomial_criterion
desc: A single fixed old chart and a cofinal polynomial decay estimate for full rectangular costs would contradict the H1 integer ceiling.
tags: []
sources: []
id: L3216
statement: |
  Fix one hypothetical divergent positive integer H1 orbit, one old normal
  chart with normalized coefficient norm g_*, and its original integer M.
  At cofinally many normal N choose N/2<=D_N<N, the complete source
  Q_N=2^H_N, and an integral unimodular chart U_N such that
  B_N U_N(3,1) is primitive with odd first coordinate and character
  3 dividing a and 3 not dividing b, where
  B_N=((1,0),(-rho_N,Q_N)), rho_N=M mod Q_N. Choose linear rational
  lifts of these images in K_(D_N,N) with full weighted l1 cost and let
  C_N be their entire normalized operator from g_*. If for some fixed
  epsilon>0 and finite K, C_N<=K N^-epsilon cofinally, this contradicts
  L3195. For least-quadratic lifts a sufficient condition is
  (D_N+1) tr(G_*^-1 Y_N^t H_(D_N,N) Y_N)<=K^2 N^(-2epsilon),
  where Y_N=Q_N^-1 B_N U_N and G_* is the old normalized quadratic
  quotient metric dominated by g_* squared. No such cofinal estimate
  is asserted.
status: proved
tier: 0
depends_on: [L3195, L3213, L3214]
created: 2026-10-27T16:00:00Z
updated: 2026-10-27T16:08:00Z
---

# theory/g1_tower/L3216_fixed_chart_polynomial_criterion

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3216_fixed_chart_polynomial_criterion/_proof|_proof]]: One fixed admissible coordinate converts complete operator decay into a positive-power gain exceeding the subpolynomial ceiling.

***

**Standing.** Author-recorded conditional implication, tier 0. This is not
a proof of its unproved coefficient estimate or of L527, and no strictly
weaker keystone status is claimed.

**Dependency roles.**
[[theory/g1_tower/L3195_h1_subpolynomial_carry/_index|L3195 supplies the arbitrary-cutoff ceiling at the one original integer]],
[[theory/g1_tower/L3214_rectangular_carry_moments/_index|L3214 supplies the rectangular lift and full-content division]], and
[[theory/g1_tower/L3213_source_conditioned_contact_metric/_index|L3213 supplies the trace upper bound for the complete operator]].

The [proof](_proof.md) needs neither a return to normal degree nor products
of successive rectangular operators. Its
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/_index|remaining estimate]]
keeps the source, degree, contact order and guards simultaneous.

**How to verify.** Read the proof and the stated dependency scopes. Finite
operator evidence tests the construction but cannot establish the cofinal
rate. Unbounded gain without a rate is insufficient for this criterion.

## Roadmap

The closing implication is proved. Constructing its cofinal polynomial
decay, or another sufficient lower gain, remains the whole-target gap.
