---
name: theory/models_computation/weak_proper_interpretations/L8295_orthogonal_affine_obstructions
desc: "Commuting and two-dimensional orthogonal affine maps, and three exact noncommuting pairs, cannot supply a weak length-plus-squared-norm value."
tags: []
sources: []
id: L8295
statement: |
  Let z(1)=s, z(2m+b)=R_b z(m)+c_b, and
  W(n)=floor(log_2 n)+||z(n)||_2^2, with real orthogonal R_0,R_1.
  No such W is weak on all shortcut 3x+1 edges n>=2 when
  R_0,R_1 commute, when the dimension is at most two, or for any
  of the following fixed pairs: in dimension three, R_0 cycles
  e_0,e_1,e_2 and R_1 swaps e_0,e_1; in dimension three, R_0
  rotates about x and R_1 about z, both with cosine 3/5 and sine
  4/5; in dimension five, R_0 e_r=e_(2r+1 mod5) and
  R_1 e_r=e_(2r mod5). Seeds and translations are arbitrary.
status: proved
tier: 0
depends_on: [L8283]
created: 2026-10-27T22:41:00Z
updated: 2026-10-28T04:03:29Z
---

# theory/models_computation/weak_proper_interpretations/L8295_orthogonal_affine_obstructions

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8295_orthogonal_affine_obstructions/_proof|_proof]]: Orthogonal fixed drift, exact complement-word comparisons, and full native covariance certificates.

[[theory/models_computation/weak_proper_interpretations/L8295_orthogonal_affine_obstructions/evidence/_index|evidence/]]: Solver-free replay of three full rational covariance identities and their actual affine-state interfaces.

***

The [proof](_proof.md) first reduces orthogonal odd maps to their
fixed drift. Exact complement-word comparisons exclude commuting
pairs and all pairs in dimensions one and two. Full positive
covariance identities exclude the three listed noncommuting pairs.

The [evidence](evidence/_index.md) retains the complete 20-, 34-,
and 63-edge rational witnesses and replays their matrix identities,
length balance, and actual affine-state interfaces without a solver.
All conclusions are author-recorded, tier 0. For the fixed pairs,
the Euclidean norm is part of the hypothesis; changing the quadratic
form while fixing the matrices is not silently included.

The complement-tail inequalities alone do not give the general
higher-dimensional conclusion, as the
[[theory/models_computation/weak_proper_interpretations/L8296_complement_tail_shared_drift/_index|five-dimensional counterexample]]
shows. The separate
[[theory/models_computation/weak_proper_interpretations/L8307_orthogonal_carry_martingale_obstruction/_index|balanced carry-martingale argument]]
excludes general noncommuting orthogonal constructions using full native
tail inequalities; it does not strengthen the complement-tail premise.

## Roadmap

The stated exclusions have no remaining mathematical gap.
