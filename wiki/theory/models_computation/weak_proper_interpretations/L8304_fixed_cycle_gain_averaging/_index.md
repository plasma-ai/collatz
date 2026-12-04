---
name: theory/models_computation/weak_proper_interpretations/L8304_fixed_cycle_gain_averaging
desc: "A fixed balanced rational cycle can have quadratic affine-isometry gain at all its points, so averaging that cycle does not force linear gain."
tags: []
sources: []
id: L8304
statement: |
  For the rotations R_0 about the x-axis with cosine 3/5 and sine 4/5,
  and R_1 about the y-axis with cosine 5/13 and sine 12/13, take
  G_0(x)=R_0 x-v, G_1(x)=R_1 x+v, v=(1,2,-1).
  For a in {-19,-23,-29,-38}, let B_(a,j)=a*11^(-1) mod 2^j,
  and let G_B apply its j binary digits from most to least significant,
  including leading zeroes. Then
  (1/4) sum_a ||G_(B_(a,j))(0)||^2=O(j) along j=8+20k.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T03:02:10Z
updated: 2026-10-28T03:02:10Z
---

# theory/models_computation/weak_proper_interpretations/L8304_fixed_cycle_gain_averaging

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8304_fixed_cycle_gain_averaging/_refutation|_refutation]]: Exact positive drift of every balanced period produces quadratic gain even after averaging all four cycle points.

[[theory/models_computation/weak_proper_interpretations/L8304_fixed_cycle_gain_averaging/evidence/_index|evidence/]]: Exact author evidence with retained inputs; finite checks do not independently certify the written proof.

***

The [refutation](_refutation.md) exhibits positive fixed-axis drift in
all four balanced period products. The mean translation of the two digit
maps is zero, so centering does not remove the obstruction.

Standing is refuted, tier 0, by an author-recorded exact counterexample.
The [evidence](evidence/_index.md) rebuilds all four periods and their rational
drift coefficients. This refutes a gain estimate, not the boundedness target.

## Roadmap

The stated fixed-cycle estimate is false. A parity-conditioned family that
varies its periods is a distinct open repair, described in the
[[research/models_computation/weak_proper_interpretations/arithmetic_continuations/_index|arithmetic continuation sketch]].
