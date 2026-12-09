---
name: theory/models_computation/moving_scale_hubs/L5284_predecessor_size_flux
title: "Exact predecessor size flux with the root boundary correction"
desc: "A size-ordered reciprocal identity distinguishes nonperiodic roots, cyclic roots, natural density and depth-ordered sums."
id: L5284
statement: "For T_c(n)=n/2 on even n and (3n+c)/2 on odd n, c=+-1, let B(a) be the actual predecessor set, f=1_B, and delta=1 if a is nonperiodic and 0 otherwise. Put c_1(y)=1/2+1[y=(3+c)/2 mod 3]3y/(2y-c). For every integer X>=1, delta 1[Ta<=X]/a + sum_{y<=X} f(y)(c_1(y)-1)/y equals the reciprocal mass of even B-elements in (X,2X] minus that of odd B-elements in ((2X-c)/3,X]. If B(a) has natural density d, the boundary tends to (d/2)log(4/3), so d=(2/log(4/3))(delta/a+lim_{X->infinity}sum_{y<=X} f(y)(c_1(y)-1)/y). For d>0 the series is not absolutely convergent."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T11:15:00Z
updated: 2026-12-09T08:08:24Z
---

# Exact predecessor size flux with the root boundary correction

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5284_predecessor_size_flux/_proof|_proof]]: Count each predecessor once, retain the root edge, and derive the qualified density limit by partial summation.

***

The [proof](_proof.md) is elementary and includes the affine \(+1\) or
\(-1\) correction and the distinct depth-order identity. This is a
conditional density formula, not a theorem asserting that the density exists
or is positive. It imports no unrefereed density theorem.

The root indicator is necessary. For the plus map, \(a=X=3\) has
\(B(3)=\{3\cdot2^j:j\ge0\}\). The size sum and boundary are both
\(-1/6\), whereas adding \(1/a\) gives \(1/6\). At a periodic
root there is no root term at any cutoff.

The [[research/models_computation/moving_scale_hubs/predecessor_density|density comparison]]
keeps natural density, lower density, finite complete predecessor counts,
and depth order separate. Its
[[research/models_computation/moving_scale_hubs/evidence/_index|finite evidence]]
checks exact root and parity corrections on complete ordinary-integer
forests. The infinite identity is proved in prose; no finite census is a
density premise. Standing is author-recorded, tier 0, without independent
verification or Lean construction.

## Roadmap

The stated size-ordered reciprocal identity is closed at author standing (tier 0; no independent review or Lean formalization). Proving existence or positivity of predecessor density in [[research/models_computation/moving_scale_hubs/predecessor_density|the predecessor-density comparison]] remains open.
