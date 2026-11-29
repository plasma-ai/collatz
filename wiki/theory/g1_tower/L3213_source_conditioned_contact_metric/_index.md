---
name: theory/g1_tower/L3213_source_conditioned_contact_metric
desc: A complete contact correction has an exact Schur metric and positive conditional-innovation trace after the original source is composed.
tags: []
sources: []
id: L3213
statement: |
  Let G be positive definite, E have two independent columns, and let the
  columns of Delta impose independent linear conditions on ker(E^t).
  The quadratic quotient for E^t c=z has H0=(E^t G^-1 E)^-1.
  Put R=Delta^t G^-1 E H0 and
  S=Delta^t G^-1 Delta-R H0^-1 R^t. Then S is positive definite and
  imposing Delta^t c=0 changes the quotient metric to
  H=H0+R^t S^-1 R. For any positive definite two-dimensional old metric
  G_old and invertible source matrix Y, tau=tr(G_old^-1 Y^t H Y)
  satisfies C2^2<=tau<=2 C2^2, where C2 is the corresponding quadratic
  operator norm. If S=L diag(d_i)L^t and Z=L^-1 RY, its correction
  trace is sum_i Z_i G_old^-1 Z_i^t/d_i. A linear least-quadratic lift
  into p coefficients has l1 operator norm at most sqrt(p tau) from
  any old norm dominating the quadratic norm G_old. Empty contact sets
  contribute zero correction.
status: proved
tier: 0
lean: Collatz.L3213.claim
depends_on: []
created: 2026-10-27T15:55:00Z
updated: 2026-11-24T18:27:42Z
---

# theory/g1_tower/L3213_source_conditioned_contact_metric

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3213_source_conditioned_contact_metric/_proof|_proof]]: Orthogonal projection gives the joint correction, and triangular elimination gives its positive innovation sum.

***

**Standing.** Author-recorded proof, tier 0. The statement is finite-dimensional
linear algebra; it supplies no conditioning or asymptotic decay estimate.
The declaration named in the `lean:` field, `Collatz.L3213.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are retained,
so the tier stays as recorded.
Here the metric of a quotient means the minimum of $c^tGc$, and the
coefficient coordinates used for the final l1 comparison have Euclidean
squared norm equal to that quadratic cost.

The [proof](_proof.md) keeps the entire final source matrix inside the
correction. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/_index|rectangular carry construction]]
uses this identity to state a concrete cofinal estimate. Its
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/repairs|diagonal-price counterexamples]]
show why replacing the conditional covariance by its diagonal is not valid.

**How to verify.** Read the proof and run the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/evidence/_index|exact block and moment reconstructions]].
These compare two constructions of the metric and retain the actual source
before taking the trace. They are author checks, not independent review.

## Roadmap

The identity is proved. Controlling its complete source-weighted trace on
cofinal groups of deep windows remains open.
