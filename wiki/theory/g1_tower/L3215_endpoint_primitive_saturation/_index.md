---
name: theory/g1_tower/L3215_endpoint_primitive_saturation
desc: The fully relaxed endpoint norm has an exact formula and its guarded paired gain approaches the positive-integer carry ceiling.
tags: []
sources: []
id: L3215
statement: |
  In L3214 with c_j nonnegative, D=N-1, alpha=beta_0 and
  beta=beta_D>alpha, the l1 quotient equals
  h(a,b)=(|b-alpha a|+|beta a-b|)/(beta-alpha). Let Q=2^H,
  H>=1, and 0<M<Q be an integer. On aM+b=0 mod Q, every form
  with nonzero value has Q/h(a,b)<=M+beta. If
  Q/(M+alpha)-Q/(M+beta)>=12, there are two independent primitive
  pairs with odd a, 3 dividing a, 3 not dividing b, negative roots,
  and aM+b=Q, whose maximum cost is less than Q/(M+beta)+12.
  Consequently the optimal paired gain with these guards lies between
  (M+beta)/(1+12(M+beta)/Q) and M+beta. For the carry series of
  one hypothetical divergent positive integer H1 orbit, along cofinal
  normal cuts at the complete source horizon, its ratio to M+beta
  tends to one. This is consistent with the subpolynomial ceiling.
status: proved
tier: 0
depends_on: [L3195, L3214]
created: 2026-10-27T16:00:00Z
updated: 2026-10-27T16:08:00Z
---

# theory/g1_tower/L3215_endpoint_primitive_saturation

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3215_endpoint_primitive_saturation/_proof|_proof]]: Endpoint atoms determine the norm, and two adjacent odd ternary slopes construct the sharp paired lower bound.

***

**Standing.** Author-recorded proof, tier 0. The paired gain is $Q$
divided by the minimum possible maximum norm of two independent primitive
frontier pairs with odd slope and $3\mid a,3\nmid b$. The [proof](_proof.md)
constructs both pairs and their full-content lifts; no generic lattice
saturation assumption is used.

**Dependency roles.**
[[theory/g1_tower/L3214_rectangular_carry_moments/_index|L3214 identifies the endpoint image atoms and rational clearing]], and
[[theory/g1_tower/L3195_h1_subpolynomial_carry/_index|L3195 supplies the subpolynomial carry bound for the conditional H1 application]].

The maximum-degree quotient retains only the two endpoint carry sums in
its norm. Its source congruence still retains the original prefix. This
does not show that intermediate degrees, with their signed contact
constraints, cannot supply the desired estimate.

**How to verify.** Read the proof and run the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/evidence/_index|endpoint evidence]],
which constructs the pairs on actual prefixes of 27 and 16063, clears the
two-term polynomials, and checks sign and multiplier controls.

## Roadmap

The endpoint norm and saturation are proved at author standing. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/_index|intermediate-degree source estimate]]
remains open.
