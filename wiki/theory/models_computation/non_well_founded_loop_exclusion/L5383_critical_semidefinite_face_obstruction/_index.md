---
name: theory/models_computation/non_well_founded_loop_exclusion/L5383_critical_semidefinite_face_obstruction
desc: "Critical face-preserving interpretations on symmetric two-by-two matrices have no strict dynamic comparison."
tags: []
sources: []
id: L5383
statement: |
  Let K be the cone of real symmetric positive-semidefinite two-by-two matrices.
  For each letter U in F,T,A,B,C let U be a linear map preserving K, of the form
  U(x,y,z)=(a_U*x+2*b_U*y+c_U*z,d_U*y+e_U*z,g_U*z), where
  (x,y,z) denotes the symmetric matrix ((x,y),(y,z)). Suppose
  a_F=a_T=g_F=g_T=1. Let X_* be positive definite and let R(x,y,z)=x.
  Suppose AF-FA, BF-TA, CF-FB, AT-TB, BT-FC, CT-TC preserve K;
  A(X_*)-T(X_*), B(X_*)-F^2(X_*), C(X_*)-TF(X_*) belong to K;
  and R composed with (F-I) and R composed with (T-C) are nonnegative
  linear functionals on K. Then both of these functionals are identically
  zero. Composition acts on columns, so AF means A composed with F.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T12:20:14Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5383_critical_semidefinite_face_obstruction

[[theory/models_computation/non_well_founded_loop_exclusion/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5383_critical_semidefinite_face_obstruction/_proof|_proof]]: Carry identities remove strict even descent; a variance bound and explicit integer segments remove strict odd descent.

***

This excludes a continuous cone-valued construction for the
[[research/models_computation/non_well_founded_loop_exclusion/cone_interpretations|rewrite-loop argument]].
The cone order permits signed correlation terms, so entrywise nonnegative
matrix obstructions do not by themselves prove this result.

The [proof](_proof.md) first excludes strict even descent by elementary
carry and boundary identities. If the even comparison is equality,
an increasing-length family of actual positive integers has bounded
initial value and arbitrarily many odd steps. A conserved positive
variance supplies the uniform odd margin needed for the contradiction.

## Standing

Author-recorded, tier 0. The written argument is elementary and uses no
external analytic theorem or solver verdict. It has no independent
whole-statement review or Lean verification. This is an obstruction to
the stated interpretation family, not a proof of cycle exclusion.

## How to verify

Read the full proof, including the zero-diagonal carry argument, the
case with both binary middle coefficients zero, and the lower bound
for a fixed positive functional on all reachable canonical states.
No numerical search is a premise.

## Roadmap

No gap remains in the stated author argument. Nonunit binary diagonal
rates, larger semidefinite cones, and singular initial states remain
outside the statement. In particular, a singular initial state removes
the positive variance used to exclude a strict odd comparison.
