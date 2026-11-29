---
name: theory/g1_tower/L3454_positive_integer_root_minimum
desc: A planar Gauss basis gives the exact weighted Euclidean minimum whose original-bank polynomial has no positive integer root.
tags: []
sources: []
id: L3454
statement: |
  Let Lambda be a rank-two sublattice of Z^2 and let S,T,d be
  nonnegative integers and E a nonnegative integer. Set a=2^T,
  b=3^d(E+3^S), and
  W_(A,B)(Z)=2^T A+3^d E B+3^(S+d)BZ. In the norm
  sqrt((aA)^2+(bB)^2), let v,w be an ordered Gauss-reduced basis.
  The exact minimum norm among nonzero rows for which W has no
  positive integer root is ||v|| if W_v has no such root, and ||w||
  otherwise. In the second case W_w has no real root at least one.
  The same rule holds in the norm with squared length
  (aA)^2+(bB)^2+kappa^2(A-fB)^2 for every kappa>=0 and
  0<=af<=b. This optimizes raw norm, not norm after row-dependent
  removal of bank content. For an actual original bank M>=1 with
  2^(e+T) dividing W(M), a guarded row gives
  M>=2^(e+T)/(a|A|+b|B|). Two independent rows give the analogous
  bound with the maximum of their paid norms, without a separate
  residue guard. [map: shortcut T]
status: proved
tier: 0
lean: Collatz.L3454.claim
depends_on: [L3444]
created: 2026-10-27T11:51:44Z
updated: 2026-11-24T18:27:42Z
---

# theory/g1_tower/L3454_positive_integer_root_minimum

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3454_positive_integer_root_minimum/_proof|_proof]]: Positive-root directions occupy a narrow cone incompatible with two Gauss rows; the same argument survives an internal-axis stretch.

[[theory/g1_tower/L3454_positive_integer_root_minimum/evidence/_index|evidence/]]: Exact finite root-guard comparisons and rational-bank controls, including the specified 256/6561 evaluation.

***

**Standing.** Author-recorded proof and finite exact tests, tier 0. The
declaration named in the `lean:` field, `Collatz.L3454.claim`, exists in the
Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, so the tier stays as recorded.

**Dependency role.** [[theory/g1_tower/L3444_parameter_polynomial_suppliers/_index|L3444 supplies the original-bank identity and valuation consumer]]. The
[_proof.md](_proof.md) proves the minimum rule directly by the angle of
positive-root directions. Content removal preserves roots but changes the
optimization problem.

**How to verify.** From the repository root, run
`uv run --no-sync python wiki/theory/g1_tower/L3454_positive_integer_root_minimum/evidence/main.py`.
The finite checks exercise both branches, actual prefix weights, the extra
real-direction metric, and positive rational-bank controls. The all-order
claim rests on the written proof, not bounded enumeration.

## Roadmap

This removes a separate mod-three requirement from a proposed short
independent pair. The optimum is in the stated weighted Euclidean norm;
each actual evaluated one-norm and full bank content remain separate in
the consumer. The [[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/contact_lift_phases|paid contact sketch]] still needs a cofinal guarded quotient-cost bound.
[[theory/g1_tower/L3456_integral_lift_phase_bound/_index|L3456 gives expensive fixed integral fibers]], while
[[theory/g1_tower/L3461_projective_source_quotient/_index|full-content rational lifts repair their multiples with independent source precision]].
