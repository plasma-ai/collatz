---
name: theory/models_computation/weak_proper_interpretations/L8298_uniform_expansion_reduction
desc: "Uniform inverse contraction excludes sufficiently expanding affine formats; a dominated conformal top layer forces an exact smaller reached affine hull."
tags: []
sources: []
id: L8298
statement: |
  For actual affine binary states and W=L+Q(z), Q positive
  definite, no weak value exists if all inverse word products
  have norms at most C sigma^(-length), sigma>1, and
  rho(A1)<sigma^(log_2 3). If a weak value has a common
  rho-conformal quotient, rho>1, and its all-ones source states
  are O(rho^k), all reached states lie in one affine fibre of
  that quotient. If instead its maps have the common block form
  x'=rho O_b x+C_b y+a_b, y'=D_b y+d_b, with O_b orthogonal,
  rho>1 and all lower products bounded by C eta^length for
  some 1<eta<rho, the reached affine hull has dimension at
  most dim(y). In both reductions restricting and completing
  the quadratic form preserves the weak format up to a constant.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T22:41:00Z
updated: 2026-10-27T23:04:38Z
---

# theory/models_computation/weak_proper_interpretations/L8298_uniform_expansion_reduction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8298_uniform_expansion_reduction/_proof|_proof]]: Leading-digit density and uniformly convergent affine series, with exact quotient and common-top-subspace reductions.

[[theory/models_computation/weak_proper_interpretations/L8298_uniform_expansion_reduction/evidence/_index|evidence/]]: Exact finite segments and inverse-series interfaces; the universal convergence argument is supplied in the proof.

***

The [proof](_proof.md) uses the actual finite segments
2^k-1->...->3^k-1 and density of their leading binary digits.
Uniform convergence of an inverse-product series turns the endpoint
bound into an exact affine-hull restriction. Individual generator
radii do not replace the uniform lower-product hypothesis.

The [evidence](evidence/_index.md) checks the literal segment,
finite inverse-series identities and a counterexample to that
replacement. All conclusions are author-recorded, tier 0.
A varying invariant-bundle version and a general conformal-flag
rigidity theorem remain unproved. This is not a boundedness proof.

## Roadmap

The stated reductions have no remaining mathematical gap; the unproved extensions are named above.
