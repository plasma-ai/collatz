---
name: theory/models_computation/tao_power_rate/L1164_height_transfer_countermodel/_proof
title: Proof of the height-transfer countermodel
desc: Geometric-height congruences give all split inequalities exactly; damping gives superpolynomial but nonexponential peaks with linear energy.
tags: []
sources: []
created: 2026-10-24T17:53:25Z
updated: 2026-10-24T17:53:25Z
---

# Proof of the height-transfer countermodel

***

Let U_n be the units modulo 3^n, and let A_n be the sum of n independent
positive geometric variables of parameter one half. Define

    p_n(xi)=P(2^(A_n)=xi mod 3^n),    xi in U_n.

For N=n-k>=1, independence and reduction of congruences give

    E p_N(xi 2^(-A_k))
      =P(2^(A_k+A'_N)=xi mod 3^N)
      =P(2^(A_n)=xi mod 3^N)
      >=p_n(xi).                                      (1)

Here A'_N is independent of A_k. The argument includes every wrapping
of the multiplicative periods. Also sum_(U_n) p_n=1, so sum p_n^2<=1,
while

    p_n(2^(2n))>=P(A_n=2n)
       =binom(2n-1,n-1)4^(-n)
       ~1/(2 sqrt(pi n)).                              (2)

Symmetrize and damp:

    ptilde_n(xi)=(p_n(xi)+p_n(-xi))/2,
    a_n=exp(-sqrt(n)),    b_n=3^(-n/2),
    F_n(xi)=(a_n ptilde_n(xi)+b_n)/2.                   (3)

Both the symmetrized law and a constant function satisfy (1); a_n and
b_n decrease with n. Thus (3) satisfies the claimed inequality at every
split. It is real, invariant under xi -> -xi, and in [0,1].
Its supremum is O_B(n^(-B)) for every B>0. Nevertheless (2) gives

    sup F_n >= (a_n/4) binom(2n-1,n-1)4^(-n),

which cannot be O(exp(-c n)) for any c>0.

Since |U_n|=2*3^(n-1) and sum ptilde_n=1,

    sum_(U_n) F_n^2
      =1/6+(a_n^2/4)sum_(U_n)ptilde_n^2+a_n b_n/2.    (4)

The error after 1/6 is nonnegative and summable over n. Assign F_j to
each frequency of exact conductor 3^j in Z/3^n, for 1<=j<=n, and
assign coefficient one at zero. The sum of the squared formal
coefficients is 1+n/6+O(1). This is a statement about an array; positivity
of its inverse Fourier transform is not part of the construction.

## A compact plateau fails the split inequality

An alternative prescription puts
F_n(2^(2n+s))=n^(-1/2) for |s|<=n, and zero off that interval.
At n=20, k=N=10 and xi=2^60, the left side is 1/sqrt(20).
When A_10<30 the reduced exponent 60-A_10 is between 31 and 50,
outside the support [10,30] at level ten and below its period 2*3^9.
Therefore

    E F_10(xi 2^(-A_10))<=P(A_10>=30)/sqrt(10),
    P(A_10>=30)=2^(-29)sum_(j=0)^9 binom(29,j)
               =8244773/268435456 < 1/2.

The proposed inequality fails. Construction (3) avoids this edge problem
by using an exact height distribution instead of a compact plateau.

## Scope and controls

The construction uses finite integer congruences, not one integer orbit.
It is an obstruction to the listed transport and energy inputs, and
cannot refute the actual joint Fourier hypothesis.
Sign reversal leaves it unchanged. The same formal height construction
also exists with modulus 5^n, without implying a density statement for
5x+1; downward size drift is absent there.
