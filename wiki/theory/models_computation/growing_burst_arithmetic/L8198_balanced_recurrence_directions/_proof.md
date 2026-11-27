---
name: theory/models_computation/growing_burst_arithmetic/L8198_balanced_recurrence_directions/_proof
title: "Proof of L8198"
desc: "Balanced directions in the hard recurrence component at its stated scope."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: "2026-10-28T00:00:00Z"
---

# Proof of L8198

***

T^(-1)(a,b,c)=(-b-c,a,b) is integral, and T is unimodular.
Therefore the three initial states form a basis of Z^3. A recurrence
component is uniquely determined by its first three entries, so the
resulting rows form the claimed integral basis.

The root description follows from p's two critical points and direct
substitution at -7/5 and -3/2. Write alpha=-rho and the other roots
beta and conjugate beta. Their product gives |beta|=rho^(-1/2);
the root sum gives Re(beta)=(rho-1)/2. Thus

    |alpha-beta|>8/5,  |beta-conjugate(beta)|>3/2.

Diagonalize T using the matrix V with columns (1,r,r^2). Every entry
has modulus at most 9/4; its determinant has modulus greater than
(8/5)^2(3/2). A cofactor is at most 2(9/4)^2. Consequently
||V||_infinity ||V^(-1)||_infinity<64. For every integer q,

    ||T^q||_infinity<=64 max(rho^q,rho^(-q/2)).

All retained coordinates occur in states T^(j-u)e_l for 0<=j<=t.
The largest exponent in this bound is at most t/3+1, and rho<3/2,
proving H<=96 rho^(t/3).

Let A(X)=sum_(h=0)^(t+2) a_h X^h and D(X)=1+X+X^3. Multiplication
and the recurrence give

    D(X)A(X)=B(X)+X^(t+3)((a_t+a_(t+2))+a_(t+1)X+a_(t+2)X^2),
    B(X)=a_0+(a_0+a_1)X+(a_1+a_2)X^2.

For the three basis rows the numbers P^2 B(lambda) are integers of
gcd one. Indeed their functional on initial states is
(P(P+Q),Q(P+Q),Q^2), a primitive integer vector, and the initial-state
matrix is unimodular. Choose the row maximizing |B(lambda)|; it is
at least P^(-2). The remaining tail is bounded by

    (2+lambda+lambda^2)H lambda^(t+3) < 3H lambda^(t+3).

For t=40,41,42, direct rational substitution checks

    6P^2 [96(3/2)^ceil(t/3)] lambda^(t+3)<1,
    (5(t+1)+1)[96(3/2)^ceil(t/3)]lambda^(6(t+1))<1/(4P^2).

The first left side decreases when t increases by three, by the
factor (3/2)lambda^3<1. For the second, the additional ratio of the
linear factors is at most (5*44+1)/(5*41+1)<2; its other factor is
(3/2)lambda^18, whose product with 2 is less than one. Thus these
inequalities hold for all t>=40. Since D(lambda)<2, they prove the
two strict separation bounds.

For the binary word specified in the statement, row k=N+1+h of its
Toeplitz matrix has ones exactly at columns h,h+2,h+3. Its constraints
are precisely the retained recurrence. Zero extension therefore gives
the desired kernel row.

The norm argument in L8193 also yields a constant times rho^(t/3)
as a lower bound on any nonzero recurrence component. The balanced
construction has that rate up to constants. This comparison is not
needed to prove the upper bound. Nor is a native-source affordability
bound supplied: the word starts with N-2 zero paired digits, so an
integral realization requires 128^(N-2) to divide y_0. No fixed positive
y_0 realizes these words at unbounded t from its initial position.
