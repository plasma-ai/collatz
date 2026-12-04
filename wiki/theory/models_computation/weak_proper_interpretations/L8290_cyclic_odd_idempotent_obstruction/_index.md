---
name: theory/models_computation/weak_proper_interpretations/L8290_cyclic_odd_idempotent_obstruction
desc: "An idempotent zero linear part cannot combine with a unipotent odd affine orbit spanning the state space."
tags: []
sources: []
id: L8290
statement: |
  In real dimension d>=1 let J be unipotent, let A^2=A, and assume
  (J-I)^(d-1)c1 is nonzero. For arbitrary s,c0 define actual binary
  states z(1)=s, z(2m)=Az(m)+c0, z(2m+1)=Jz(m)+c1. For every
  positive definite quadratic form Q, the value
  W(n)=floor(log_2 n)+Q(z(n)) fails W(n)>=W(C(n)) at some n>=2.
  The hypothesis on c1 is equivalent here to the odd affine orbit
  having full affine span and polynomial degree d.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T21:40:00Z
updated: 2026-10-27T21:49:42Z
---

# theory/models_computation/weak_proper_interpretations/L8290_cyclic_odd_idempotent_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8290_cyclic_odd_idempotent_obstruction/_proof|_proof]]: Actual-prefix spectral transfer, eventual algebraic monotonicity, and a rank-versus-degree native comparison.

[[theory/models_computation/weak_proper_interpretations/L8290_cyclic_odd_idempotent_obstruction/evidence/_index|evidence/]]: Exact cyclic odd-orbit, rank, native degree, and scalar-tail interfaces.

***

The [proof](_proof.md) establishes periodic-block transfer for the
specified singular maps using the full odd affine orbit to supply actual
prefixes. Idempotence turns that transfer into equality of spectral
radii at adjacent exponents. An algebraic monotonicity argument makes
the characteristic polynomial constant. A native family then compares
polynomial degree at most rank(A) with degree d, giving a contradiction
when A is singular. The remaining A=I case has a scalar tail contradiction.

The [evidence](evidence/_index.md) checks the polynomial orbit, actual
residue families, and degree comparison exactly. This is an author proof,
tier 0, without independent examination. The maximal-degree hypothesis
is explicit: arbitrary unipotent odd orbits are not covered.

This strengthens the tested projection boundary left by
[[theory/models_computation/weak_proper_interpretations/L8288_unipotent_rank_one_obstruction/_index|the rank-one obstruction]]
and complements
[[theory/models_computation/weak_proper_interpretations/L8289_two_dimensional_unipotent_obstruction/_index|the two-dimensional result]].
It supplies no interpretation or four invariant sets for the
[[research/models_computation/weak_proper_interpretations/signed_affine_construction|boundedness construction]].

## Roadmap

The stated exclusion has no remaining mathematical gap; the cases it leaves out are named above.
