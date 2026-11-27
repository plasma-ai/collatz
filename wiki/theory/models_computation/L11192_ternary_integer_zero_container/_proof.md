---
name: theory/models_computation/L11192_ternary_integer_zero_container/_proof
title: "Proof: A ternary container for all integer-source zero forms"
desc: "An exact cyclic character contains every integer-root relation; escape gives a primitive ternary root guard with its full original price."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Proof: A ternary container for all integer-source zero forms

***

Write L_j=binom(j,2)+Jj. Since W_j=3^(8L_j)/2^(10L_j), U is
3-integral. If 27MU+y=0 with M an integer, then v3(y)>=3.
This also covers U=y=0 and uses no identification of real and dyadic sums.

By [[theory/models_computation/L11178_quadratic_source_odd_conductor/_index|the exact image denominators]],
3^D3 y is 3-integral on Gamma and takes a 3-adic unit value there.
Reduction modulo N=3^(D3+3) is well defined: invert its dyadic
denominators modulo N. A unit value generates Z/NZ, and its kernel is
exactly Gamma3. Thus [Gamma:Gamma3]=N.

For an escaping lambda, v3(27U)>=3>v3(y). Clearing both rational
coefficients and dividing their entire gcd therefore gives
v3(a)>v3(b)=0. Hence aM+b is a 3-adic unit for every M in Z.
Under xi=M the complete source identity is

```text
27UM+y=-c(SU-V).
```

The conductor v2(SU-V)>=nu gives the stated K after full clearing
and primitive division. Both |a| and |b| are strictly less than 2^H.
Consequently |aM+b|<2^H(|M|+1)<=2^K. A nonzero integer divisible
by 2^K cannot obey this inequality. No part of D, g or M is omitted.

For use in duality, the integral character is
Phi=2^D2*3^D3*y, not merely 3^D3*y. Multiplication by 2^D2 is
invertible modulo N, so it defines the same kernel. If f_Phi is the
linear functional representing Phi on the real span of W Gamma, then

```text
(W Gamma3)*=(W Gamma)*+Z*(f_Phi/N).
```

Indeed the right side pairs integrally with W Gamma3, and its quotient
by (W Gamma)* has order N by surjectivity. The dual-index formula
then identifies the whole dual. A fractional character without its
dyadic clearing does not justify this formula.
