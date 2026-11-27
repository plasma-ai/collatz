---
name: theory/g0_cycles/L12283_cofactor_norm_denominator/_proof
desc: "Cofactor and component norms have source-denominator bounds without coprimality assumptions."
tags: []
sources: []
created: 2026-10-29T14:40:00Z
updated: 2026-10-29T14:40:00Z
---

# theory/g0_cycles/L12283_cofactor_norm_denominator/_proof

Use the closing identity from [[theory/g0_cycles/L12281_closed_cofactor_scope/_index|L12281]].
In R=Z[X]/(f), f=X^K-2^A, put U=T-P and H=S_c-(X-mu)P.
Multiplicativity of the determinant norm gives

    N(H)=(-1)^(K+1)*D*N(U).

Evaluation at X=mu defines R -> Z/g and kills H. If M_H is its
integral multiplication matrix and v=(1,mu,...,mu^(K-1)) modulo g,
then v*M_H=0. Multiplication by the adjugate gives N(H)*v=0, and
its first coordinate proves g divides N(H). Thus q*N(U) is integral,
including when the norm is zero. Neither irreducibility nor either
coprimality hypothesis enters this argument.

The same argument in Z[X]/(h) uses the nonzero integer h(mu) in
place of D, up to sign. Evaluation modulo gcd(|h(mu)|,S_c(mu)) kills
H, giving the component assertion. These denominators are prime to
2 and mu because their prime divisors divide D. Removing the native
powers from a nonzero norm therefore leaves a positive integer
multiple of 1/q, or 1/q_h for a component.

Literal clearing replaces (c,T,P) by (qc,qT,qP). A norm of degree d
is multiplied by q^d. The sharper denominator bound does not remove
that degree charge or the change of forcing.
