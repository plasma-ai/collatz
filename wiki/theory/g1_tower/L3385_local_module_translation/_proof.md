---
name: theory/g1_tower/L3385_local_module_translation/_proof
desc: |
  Unimodular translation and local index containment give the exact
  module equalities and the original integer root norm obstruction.
tags: []
sources: []
created: 2026-10-26T15:40:00Z
updated: 2026-10-26T15:40:00Z
---

# theory/g1_tower/L3385_local_module_translation/_proof

***

Write tau_s(Q)(X)=Q(X+s). In the monomial coefficient basis,
tau_s is triangular with diagonal entries one. For s in Z its
matrix and inverse tau_(-s) are integer unimodular. Thus tau_t
preserves the lattice index and the Smith factors of its inclusion
in Z^(n+1). Multiplication by integer matrices in both directions
also preserves the gcd of all coefficients of all lattice vectors.
The two congruences defining t are compatible by the Chinese
remainder theorem, including the case e=0.

Fix an odd prime ell and let a=v_ell(Delta). The local module
Gamma_ell contains ell^a Z_ell^(n+1): the finite quotient has
order ell^a. Since ell^a divides t, every off-diagonal entry
of tau_t is divisible by ell^a, and tau_t is the identity
modulo ell^a. Therefore (tau_t-I)Gamma_ell is contained in
ell^a Z_ell^(n+1), hence in Gamma_ell. This gives
tau_t Gamma_ell contained in Gamma_ell. Applying the same
argument to -t gives equality. This also covers a=0, when
Gamma_ell is the whole ambient module.

For the binary place, Gamma_2 contains 2^e Z_2^(n+1).
Centering at rho is an integral invertible transformation over
Z_2, so tau_rho Gamma_2 has the same containment. Put
s=M+t-rho, which lies in 2^e Z_2. The argument above shows
that tau_s fixes tau_rho Gamma_2. Translations commute, so

~~~text
tau_M(Gamma_* tensor Z_2)
  =tau_(M+t) Gamma_2
  =tau_s tau_rho Gamma_2
  =tau_rho Gamma_2.
~~~

Evaluation at the center is the constant coefficient in the
centered module. The equalities prove that every P in Gamma_*
has P(M) in 2^t_0 Z_2. The ideal is nonzero because the
constant polynomial Delta belongs to Gamma. If P(M) is nonzero,
it is an ordinary integer and therefore

~~~text
2^t_0 <= |P(M)| <= M^n ||P||_1,
~~~

using M>=1. This is the claimed norm lower bound.

Finally, every full index-Delta subgroup of Z^(n+1) contains
Delta Z^(n+1), since multiplication by Delta kills its finite
quotient. Consequently Gamma_* contains Delta(X-M)^j for
1<=j<=n. Their distinct degrees prove independence. This
does not assert that those directions are norm-minimal; no
quantitative change of coefficient height under tau_t is omitted.
