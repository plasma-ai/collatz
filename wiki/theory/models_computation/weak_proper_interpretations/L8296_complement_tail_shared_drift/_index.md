---
name: theory/models_computation/weak_proper_interpretations/L8296_complement_tail_shared_drift
desc: "Modulo-five permutations refute the inference from every orthogonal complement-tail inequality to a common fixed drift."
tags: []
sources: []
id: L8296
statement: |
  For every finite dimension and real orthogonal matrices R0,R1,
  if v!=0, R1 v=v, and <v,P_bar(3h)v><=<v,P_bar(h)v> for every
  positive integer h, then R0 v=v. Here P_bar(h) applies the
  digit matrices along the complement of the binary numeral of h.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T22:41:00Z
updated: 2026-10-27T23:04:38Z
---

# theory/models_computation/weak_proper_interpretations/L8296_complement_tail_shared_drift

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8296_complement_tail_shared_drift/_refutation|_refutation]]: A finite residue induction proves the entire infinite complement-tail equality and exhibits the nonfixed drift.

[[theory/models_computation/weak_proper_interpretations/L8296_complement_tail_shared_drift/evidence/_index|evidence/]]: Exact checks of the five-state induction, centered drift, and the full infinite premise's finite residue interface.

***

The [refutation](_refutation.md) uses five-dimensional permutation
matrices R1:e_r->e_(2r mod5), R0:e_r->e_(2r+1 mod5), and v=e_0.
Every required inequality is an equality, but R0v=e_1!=v.
The same construction works after removing the common fixed line.

The [evidence](evidence/_index.md) checks the finite residue induction,
fixed-vector and scalar interfaces exactly. The refutation is
author-recorded, tier 0. It invalidates this tail-only implication,
not the construction target: the full native quadratic inequalities
for this fixed pair are separately excluded by
[[theory/models_computation/weak_proper_interpretations/L8295_orthogonal_affine_obstructions/_index|the 63-edge covariance certificate]].

## Roadmap

Nothing is open: the counterexample refutes the stated implication.
