---
name: theory/models_computation/L9622_torsion_exponent_coordinates/_proof
title: "Argument for L9622"
desc: "integral exponent coordinates retain the torsion component."
tags: []
sources: []
created: 2026-10-29T11:15:00Z
updated: 2026-10-29T11:15:00Z
---

# Argument for L9622

***

Let a word w of length p have k positive one positions
s_0<...<s_(k-1), numbered from zero. Throughout these pages write

    S_w(X,Y)=sum_j X^s_j Y^(k-1-j),
    F_w(Y)=S_w(2,Y), Q=2^p, D_m=Q-m^k.

The shortcut map is x/2 at an even ordinary integer and (m*x+d)/2 at
an odd one. Its word affine formula is (m^k*x+d*F_w(m))/Q.

The displayed change of exponent coordinates has determinant -1. Its
integer inverse is exactly X=t^k0*z^b, Y=t^p0*z^(-a).
Since X^p-Y^k is a Laurent unit times z^g-1, this proves the algebra
isomorphism over Z, including every torsion component. Substitution of
2,m is defined modulo N because both are units and N divides D_m.
It gives z^g=1 and the inverse formulas without further hypotheses.

For g=1 write s_w(t)=S_w(t^k,t^p); Laurent monomial normalization does
not change divisibility. Its exponents p(k-1-j)+k*s_j run through every
class modulo k once. Hence reduction modulo t^k-1 gives
R_k(t)=1+...+t^(k-1), so R_k divides s_w. At tau=2^a*m^b one has
tau^k=2 and tau^p=m modulo N. Therefore

    (tau-1)*R_k(tau)=tau^k-1=1 mod N.

This proves invertibility at the whole modulus, including prime powers.
It does not say that every other cyclotomic factor is a unit.

## Why the full integral ring is needed

For g=2 the ideals (z-1) and (z+1) are not comaximal over Z: their
images coincide modulo 2. Thus the torsion ring is not in general the
integral product of its cyclotomic components. Nor may primes dividing g
be silently inverted: (p,k)=(25,15) has D_3=19205525 and gcd(D_3,g)=5.
The terminal counterexample refuting L9625 destroys the required evaluation
map by choosing only the positive real component.
