---
name: theory/g2_divergence/L4789_paid_auxiliary_values/_proof
title: "Paid polynomial values at one ordinary source: proof"
desc: "Complete author argument with its scope and coefficient costs."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Paid polynomial values at one ordinary source: proof

***

Put x=b/a. All polynomial values at x are two-adic integers because a
is odd. The formal order condition gives
P(x,F_m(x))=0 modulo b^m in Z_2. Homogenize the Y-variable:

    R(X,Z)=sum_j P_j(X) Z^j M^(k-j).

The source assumption says -A_0=M F_m(x) modulo b^m. Polynomial
substitution therefore gives

    R(x,-A_0)=R(x,M F_m(x))=M^k P(x,F_m(x))=0 modulo b^m.

Multiplication by the odd number a^d preserves divisibility. Each
a^d P_j(b/a) is an ordinary integer, so J is an ordinary integer
divisible by b^m. This proof does not divide by M and remains valid
when M is even.

Since 0<x<1, |P_j(x)|<=||P_j||_1. Thus

    |J| <= a^d sum_j ||P_j||_1 A_0^j M^(k-j)
         <= a^d C sum_j A_0^j M^(k-j)
         <= a^d C(A_0+M)^k.

The last inequality uses the binomial coefficients, each at least one.
The linear functional on the evaluated coefficient vector has coordinates
(M^k,-A_0 M^(k-1),...,(-A_0)^k), and is nonzero. It cannot vanish
on k+1 independent vectors. Any nonzero J has |J|>=b^m.

For a pair (A,B), use P=-A+BY. Its J equals minus
I=A_0 q+Mp, where p=a^d A(x) and q=a^d B(x). Two independent
pairs cannot both have I=0. This proves the stated sign-free bound.
At unbounded m, the sufficient window d<=rho*m+O(1),
1/2<rho<t/log_2(a), log_2(C)=o(m) would contradict one fixed source.
The theorem supplies the implication, not these coefficient bounds.

For a single row with (A_0+M)max(|p|,|q|)<b^m, divisibility instead
forces I=0. The primitive polynomial aX-b then divides A_0 B+M A
in Z[X], by Gauss's lemma. If an infinite integer recurrence supplies

    A_0+MF(X)=(b-aX)W(X),

the integer quotient G=(A_0 B+M A)/(b-aX) satisfies G=BW modulo X^m.
The source-zero sublattice has codimension one only when this value
functional is nonzero on the full lattice. Coefficient rank alone does
not ensure this.

All source heights are paid: growing Y-degree k multiplies the
logarithmic price by k. The proof is algebraic and also applies to
complete-digit, signed and quinary recurrences when its hypotheses
hold. Their exclusion requires a separate coefficient supplier. A
two-adic initial state without an ordinary integral A_0 does not
provide this integer-height argument.
