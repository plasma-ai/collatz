---
name: research/models_computation/nonlinear_divisibility_reserves/finite_windows/real_bands
title: "Real binary bands and the missing ordinary-integer condition"
desc: "Every binary word has a bounded real error sequence; periodic positive rationals and one-way equal-growth bands do not settle integer compatibility."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T02:54:22Z
---

# Real binary bands and the missing ordinary-integer condition

***

For coprime p>q>=2 put a=q/p. For any binary word e_j define

```text
phi_j=(1-a)*sum_(k>=0) e_(j+k)*a^k,
z_j=(phi_(j+1)-e_j)/p.
```

The real series converges absolutely, 0<=phi_j<=1, and substitution gives
p*z_j-q*z_(j+1)=e_(j+1)-e_j with |z_j|<=1/p. It is the unique bounded
real solution: the difference of two bounded solutions grows by p/q at
each step and must vanish. If both binary digits occur infinitely often,
the errors have the required strict nonzero sign bands. Eventually
constant words need their boundary cases treated separately.

This construction forbids no aperiodic binary word. It does not impose
the simultaneous ordinary-integer equation
q*K_(j+1)=p*K_j+e_(j+1)-e_j. In particular it is not a realization of
all these errors as nearest-integer errors of one positive eta*(p/q)^j.
The [[theory/models_computation/L9918_native_arc_dictionary/_index|native arc dictionary]]
keeps those additional integer and coset requirements explicit.

The corresponding bounded arc point is M_j=-z_j, satisfying
q*M_(j+1)=p*M_j+e_(j+1)-e_j. For p=9,q=8, periodic labels 1,0,1,0,... give the rational cycle
M_0=1/17,M_1=-1/17:

```text
8*(-1/17)=9*(1/17)-1,
8*(1/17)=9*(-1/17)+1.
```

Thus a rational periodic point can be positive. It is not a positive
integer. Every eventually periodic binary word yields a rational bounded
point in [-1/p,1/p], by a finite geometric sum and a finite affine prefix;
it cannot be a positive integer. The converse rational-implies-periodic
classification has not been established here and would already exclude
the positive integers at issue. No general obstruction to arithmetic
band methods follows from the real identity alone.

For a general native equal-length, equal-odd-count block family, write
x_(n+1)=(p*x_n+c_n)/q, with p=3^j>q=2^ell and c_n>0. Iteration gives

```text
xi=x_0+sum_(n>=0) c_n*q^n/p^(n+1)>0,
x_n=xi*(p/q)^n-D_n,
c_min/(p-q)<=D_n<=c_max/(p-q).
```

Together with the source residue mod q this is a necessary circular
fractional-part band condition. A converse for an arbitrary union of
such intervals has not been proved. The three particular converses in
L9918 use their own sign, coset and boundary arguments. These distinctions
preserve the original ordinary positive source and do not replace it
by a free real sequence or an arbitrary 2-adic point.
