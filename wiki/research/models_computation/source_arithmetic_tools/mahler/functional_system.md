---
name: research/models_computation/source_arithmetic_tools/mahler/functional_system
title: "The full Thue system and the denominator obstruction"
desc: "Exact dyadic decimation is retained with the full source combination; quadratic ternary poles prevent finite regular one-variable recovery."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# The full Thue system and the denominator obstruction

***

Let epsilon_k be the parity of the binary digit sum of k,
E_k=sum_(i<=k)epsilon_i and r=2/3. Define formal functions in Q,Z:

```text
F(Q,Z)=sum_(k>=0)r^E_k*Q^binom(k,2)*Z^k,
Theta(Q,Z)=sum_(k>=0)Q^binom(k,2)*Z^k,
D(Q,Z)=sum_(k>=0)(-1)^epsilon_k*Q^binom(k,2)*Z^k.
```

The full tail source sum is c0*F(q,z0)+c1*F(q,z1), with all
constants from
[[theory/models_computation/L11178_quadratic_source_odd_conductor/_index|the source definition]].
The exact system, also recorded as L10751, is

```text
Theta(Q,Z)=Theta(Q^4,Q*Z^2)+Z*Theta(Q^4,Q^3*Z^2),
D(Q,Z)=D(Q^4,Q*Z^2)-Z*D(Q^4,Q^3*Z^2),
F(Q,Z)=((1+r)/2)*Theta(Q^4,r*Q*Z^2)
       +((1-r)/2)*D(Q^4,r*Q*Z^2)
       +r*Z*Theta(Q^4,r*Q^3*Z^2).
```

This is proved coefficientwise from epsilon_(2m)=epsilon_m,
epsilon_(2m+1)=1-epsilon_m, E_(2m)=m+epsilon_m and
E_(2m+1)=m+1, together with the two binomial identities. The
evidence checks the coefficients and argument maps directly.

After ell>=1 iterations of the two maps (Q^4,Q*Z^2) and
(Q^4,Q^3*Z^2), the arguments are exactly

```text
(Q^(4^ell), Q^[2^(ell-1)(2^ell-1+2j)]*Z^(2^ell)),
0<=j<2^ell.
```

They are distinct at the stated rational q. This defeats only the
finite evaluated-orbit closure obtained by listing these arguments.
It does not defeat nonlinear value identities or a method retaining
both variables.

## Regular nonlinear recovery at fixed q

The fixed-q complete source has coefficients f_k with exact
v3(f_k)=-8binom(k,2)-30k-E_k-15. The fixed-q F, Theta and D
also have quadratic negative ternary valuations; multiplying their
argument by a fixed nonzero rational adds only a linear term.
[[theory/models_computation/L11180_regular_mahler_denominators/_index|The finite-system denominator theorem]]
therefore excludes their occurrence in a regular algebraic finite
system with shifts alpha*z^d, d>=2. The necessary failed hypothesis
for applying such a value theorem is existence of the stipulated
functional system itself, before specialization or degree inequalities.

For a scalar relation P(z,f(z),f(z^d))=0, a nonzero unshifted
derivative can always be chosen in characteristic zero. If f is
algebraic, use its separable minimal polynomial. Otherwise f(z^d)
is transcendental over Q(z), and a relation of minimum positive
degree in the unshifted variable has nonzero derivative on the
solution; a vanishing derivative would give a relation of smaller
degree. Thus the scalar case is included without a degree bound.

The obstruction has precise boundaries. Singular systems can encode
an arbitrary repeated series. The degree-one identity
Theta(q,z)=1+z*Theta(q,qz) is compatible with quadratic denominators.
A relation among values alone is not a formal system. The original
two-variable branching system is not a fixed-q monomial-shift system.
All these possibilities remain open for useful value arithmetic.

## The real sparse expansion

The full rational deposit can also be written f_k=B_k/3^A_k, where

```text
A_k=8binom(k,2)+30k+E_k+15,
B_k=(-51*3^(3k+15)*2^[10binom(k,2)+38k+E_k]
     +7*2^[10binom(k,2)+43k+E_k+28])/5.
```

The numerator is divisible by 5, and B_k is a positive integer.
The sequence s_(A_k)=B_k, zero at other positions, has a convergent
real expansion at 1/3: it is the positive real sum of f_k. Its
support gaps are 8k+30+epsilon_(k+1), so it is not ultimately
periodic. Its tails U_l=sum_(i>=0)s_(l+i)3^(-i) satisfy
U_l-(1/3)U_(l+1)=s_l. In particular U_(A_k)>=B_k.

This already proves large real tails directly. It does not give a
nonzero value of 27UM+35U+cV in Q_2 or reduce any denominator bill.
Nor do these growing gaps belong to a {1,2} gap alphabet. Thus a
real automatic-word tail estimate cannot be transplanted without
an additional arithmetic transfer. No source theorem is used here
to claim such a transfer.
