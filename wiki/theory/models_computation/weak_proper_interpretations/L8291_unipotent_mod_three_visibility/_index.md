---
name: theory/models_computation/weak_proper_interpretations/L8291_unipotent_mod_three_visibility
desc: "Unipotent odd updates determine actual modulo-three spans and make every mixed block mode visible for spectral transfer."
tags: []
sources: []
id: L8291
statement: |
  Let z(1)=s, z(2m)=Az(m)+c0, z(2m+1)=Jz(m)+c1 in a finite
  real space, with J unipotent. Write X(n)=(z(n),1), B0,B1 for
  the homogeneous digit maps, V=span{X(n):n>=1}, and
  Vj=span{X(n):n>=1, n=j mod3}. Then V0=V1=V,
  B1 V2=V2, and B0 V is contained in V2. Every digit word containing
  a zero maps V into V2. If L(n)+Q(z(n)) is weak on all shortcut
  3x+1 edges n>=2 for positive definite Q, then for every odd t>=3
  and 0<a<2^t-1 the homogeneous products on V for the t-bit blocks
  a and 3a mod(2^t-1) have equal spectral radii.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T21:49:00Z
updated: 2026-10-27T21:49:42Z
---

# theory/models_computation/weak_proper_interpretations/L8291_unipotent_mod_three_visibility

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8291_unipotent_mod_three_visibility/_proof|_proof]]: Actual residue-span closure, a finite unipotent square root, and spectral transfer with visible singular suffixes.

[[theory/models_computation/weak_proper_interpretations/L8291_unipotent_mod_three_visibility/evidence/_index|evidence/]]: Exact invariant residue-span closure with actual numeral witnesses and square-root polynomial checks.

***

The [proof](_proof.md) uses the residue transitions of the actual
binary numerals and the fact that a unipotent matrix is a polynomial
in its square. The span of residues zero and one is the entire reached
span. Residue two need not have that full span, but contains the image
of every mixed block, exactly what expanding-mode visibility needs.
Explicit carry suffixes avoid singular annihilation.

The [evidence](evidence/_index.md) computes residue spans by exact
invariant closure while retaining actual numeral witnesses, and checks
the unipotent square-root polynomial. This is an author proof, tier 0.
No independent review or boundedness proof is claimed.

This removes the full odd-orbit assumption from the spectral-transfer
interface, after restriction to the reached span. The maximal-degree
assumption in
[[theory/models_computation/weak_proper_interpretations/L8290_cyclic_odd_idempotent_obstruction/_index|the idempotent obstruction]]
is still needed for that proof's rank-versus-degree comparison. Arbitrary
unreached ambient eigenvalues and equality V2=V are not justified.

## Roadmap

The stated result has no remaining mathematical gap; the conclusions it does not reach are named above.
