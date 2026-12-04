---
name: theory/models_computation/weak_proper_interpretations/L8306_common_fixed_mean_drift
desc: "A nonzero average translation in the common fixed space excludes an orthogonal affine weak quadratic value in every dimension."
tags: []
sources: []
id: L8306
statement: |
  Let z(1)=s and z(2m+b)=R_b z(m)+c_b, where R_0,R_1 are finite-dimensional
  real orthogonal matrices. Let F=Fix(R_0) intersect Fix(R_1), and let P_F
  be its orthogonal projection. If P_F(c_0+c_1)!=0, then
  W(n)=floor(log_2 n)+||z(n)||^2 fails some native shortcut 3x+1
  comparison at n>=3.
status: proved
tier: 0
depends_on: [L8299]
created: 2026-10-28T03:02:10Z
updated: 2026-10-28T03:02:10Z
---

# theory/models_computation/weak_proper_interpretations/L8306_common_fixed_mean_drift

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8306_common_fixed_mean_drift/_proof|_proof]]: The common fixed quadratic mean has an uncancellable arithmetic defect; the orthogonal complement changes by sublinear order.

***

Let F=Fix(R_0) intersect Fix(R_1). The [proof](_proof.md) separates
the common fixed component from its orthogonal complement. Its quadratic
mean growth produces a linear arithmetic defect that the complementary
component cannot cancel.

**Dependency roles.** The endpoint estimate in
[[theory/models_computation/weak_proper_interpretations/L8299_jointly_nilpotent_all_degree_obstruction/_index|L8299 supplies the degree-one fixed-component calculation and balanced climbing residues]].
The complementary orthogonal estimate is given here without imposing a
strict Fourier or carry contraction.

Standing is author-recorded, tier 0, with no independent examination.
The common fixed mean being zero is necessary, not sufficient.

## Roadmap

The stated obstruction has an author proof. With zero common fixed mean,
drift in other directions remains subject to the
[[research/models_computation/weak_proper_interpretations/arithmetic_continuations/_index|native variance and resonant-carry tests]].
