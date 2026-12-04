---
name: theory/models_computation/sparse_transport/L8080_saturated_window_deflation/_proof
title: "Saturated window deflation and polynomial short primitive images \u2014 proof"
desc: "Complete author proof with its exact scope."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: "2026-10-27T00:00:00Z"
---

# Saturated window deflation and polynomial short primitive images — proof

**Scope.** The proof is elementary over the integers and uses no external result or unproved selector. Native-source applications retain their separate original-height hypotheses.

## Definitions and the affine evaluation

K(N,w,t) consists of c in Z^N satisfying

    sum_(m<N) c_m epsilon_(t+m+j)=0, 0<=j<w.

For D=N-1 set

    U_m=A^m B^(D-m),
    V_m=sum_(0<=j<m) A^(m-1-j)B^(D-m+j)epsilon_(t+j),
    Phi(c)=(U(c),V(c))=(sum c_m U_m, sum c_m V_m).

For any sequence obeying B Y_(i+1)=A Y_i+Md epsilon_i, direct
iteration gives the identity

    B^D sum c_m Y_(t+m)=U(c)Y_t+Md V(c).                (1)

The image therefore has rank at most two. If the Y_i are integers
and c lies in K, B^w divides its evaluation. If Md is odd and B is
a power of two, a rank-two image has index in Z^2 divisible by
B^(D+w): it lies in the kernel of the surjective congruence
UY_t+Md V=0 modulo B^(D+w). Equality is not needed or asserted.

## Full integer deflation

Identify c with C(X)=sum c_m X^m. U(c)=B^D C(A/B)=0 implies

    C(X)=(BX-A)H(X), H in Z[X].                         (2)

This follows because BX-A is primitive and gcd(A,B)=1. Alternatively,
reduce the cleared root equation modulo A to obtain A|c_0, then
recursively divide all subsequent coefficients by A; the last
coefficient is B times the last quotient coefficient.

Write h for the coefficients of H and
b_j=sum h_m epsilon_(t+m+j). The forward equations for c become

    B b_(j+1)-A b_j=0, 0<=j<w.

From (1), or directly by telescoping (2), U(c)=0 and
V(c)=B^D b_0. Thus Phi(c)=0 gives b_0=0 and then
b_1=...=b_w=0. This proves inclusion in the deflated smaller kernel.
Conversely those w+1 zeros imply all forward equations and Phi(c)=0.
It is an equality of integer lattices, with no saturation gap.

Extend h by zero before and after its support. The triangle and reverse
triangle inequalities applied to B X H-A H give

    (A-B)||h||_1 <= ||(BX-A)h||_1 <= (A+B)||h||_1.        (3)

## Polynomial short relation with nonzero image

Take N=2w. Map x in {0,...,N}^N to its w window sums. There are
(N+1)^N inputs and at most (N^2+1)^w outputs. The strict inequality
(N+1)^2>N^2+1 gives a collision. Its nonzero difference c satisfies

    c in K(2w,w,t), ||c||_1<=4w^2.                      (4)

While Phi(c)=0, use (2) and the full-lattice identity to divide by
BX-A, reducing N by one and increasing w by one. The process must
stop: its polynomial degree decreases, and a nonzero constant has
nonzero U. After s divisions, (3)--(4) give

    c' in K(2w-s,w+s,t), 1<=||c'||_1<=4w^2/M^s.

The largest digit index used by the window equations is unchanged,
since N+w is unchanged. This proves all asserted bounds. For an
alphabet {0,...,E}, E>=1, coefficients in {0,...,EN} instead give
the same construction with 4w^2 replaced by 4Ew^2.

## The actual source line remains

This result removes only forms whose two affine coordinates vanish.
For the native original coordinates Y_i=M y_i+c0 and t>=1, let
v_t=Y_t/d. Integrality and the native congruence give v_t in Z and gcd(v_t,M)=1. A form evaluates to
zero precisely when

    Phi(c)=k(M,-v_t), k in Z.                           (5)

A nonzero point of this line is not divisible by BX-A in the manner
proved above. Thus the conclusion Phi(c')!=0 is weaker than actual
nonvanishing. The research sketch and exact evidence retain the norm-four
same-constant enlarged-alphabet example on (5). No property of an
unbounded positive source orbit is inferred from the pigeonhole count.
