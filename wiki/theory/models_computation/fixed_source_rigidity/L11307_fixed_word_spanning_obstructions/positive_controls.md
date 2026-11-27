---
name: theory/models_computation/fixed_source_rigidity/L11307_fixed_word_spanning_obstructions/positive_controls
title: "Positive integer-state controls for L11307"
desc: "Quadratic and quartic carry systems refute the half-, quarter- and fifth-order word-only repairs."
tags: []
sources: []
created: 2026-10-29T19:00:00Z
updated: 2026-10-29T19:00:00Z
---

# Positive integer-state controls for L11307

***

These controls keep one positive ordinary initial state, but their
higher-order recurrences are not native scalar paths. WB_kappa denotes
the proposed word-only subexponential spanning assertion at
k/N tending to kappa along cofinally many odd normal orders.

## Quadratic system

Start z0=z1=1 and, for n>=0, define

    e_n=z_(n+1) mod 2,
    z_(n+2)=z_n+(z_(n+1)+e_n)/2.

Every state is a positive ordinary integer at this one fixed source;
every digit is binary. Let

    P(X)=2X^2-X-2,
    rho=(1+sqrt(17))/4, tau=(1-sqrt(17))/4=-1/rho,
    Q(a,b)=2b^2-ab-2a^2.

If lambda is a relation for k consecutive digit columns, put
A_i=sum_r lambda_r z_(m+r+i). Then

    2A_(i+2)=A_(i+1)+2A_i, 0<=i<k.                 (Q1)

**Conductor lemma.** Integer states in (Q1) through A_(k+1) imply
2^k divides Q(A0,A1).

Proof: P has a root alpha in 2 Z_2 (derivative at 0 is -1), with other
root gamma=1/2-alpha of valuation -1. Put V_i=A_(i+1)-alpha A_i.
Then V_(i+1)=gamma V_i. Since V_k is integral, v2(V0)>=k. The other
factor A1-gamma A0 has valuation at least -1. The identity

    Q(A0,A1)=2(A1-alpha A0)(A1-gamma A0)

gives v2(Q)>=k. P is irreducible over Q, so Q(a,b)=0 for rational a,b
only when a=b=0. This proves every asserted arithmetic implication.

## Nonperiodicity

If e had a period d from some index onward, the integer differences
A_i=z_(n+d+i)-z_(n+i) would satisfy (Q1) for every k. Thus their fixed
Q(A0,A1) would be divisible by every power of 2 and would be zero.
Irreducibility gives A0=A1=0, hence a periodic state tail. But this
positive recurrence is unbounded (both coordinates increase after a
bounded number of steps), contradiction. Thus there are cofinally many
odd Hankel indices at every fixed shift.

## A forced nonzero norm

For the actual z sequence put V_n=z_(n+1)-alpha z_n. It satisfies

    V_(n+1)=gamma V_n+e_n/2.

Write b=gamma^(-1), so v2(b)=1. For N steps,

    V_n=-(b/2) sum_(i<N) b^i e_(n+i)+b^N V_(n+N).

If D_N(m) is odd, multiplication by M^(-1) shows that its i-th coordinate
has valuation i, for every i<N: the main term has that valuation and the
error has valuation at least N. Therefore V^(m) does not lie in the first
k digit columns whenever k<N. In any integral Q-spanning set of L,
some row has sum lambda_r V_(m+r) nonzero. Since alpha is irrational over
Q, that row has (A0,A1) nonzero, and its Q is a nonzero multiple of 2^k.

## Quadratic real price

Set U_n=z_(n+1)-tau z_n and W_n=z_(n+1)-rho z_n. Then

    U_(n+1)=rho U_n+e_n/2,
    W_(n+1)=tau W_n+e_n/2.

For the source (1,1), 0<U_n<4rho^n and |W_n|<3. Hence

    |Q(A0,A1)|
      =2 |sum lambda_r U_(m+r)| |sum lambda_r W_(m+r)|
      <=24 rho^(m+N-1) ||lambda||_1^2.             (Q2)

Combining the forced nonzero norm direction with (Q1)-(Q2), **every**
Q-spanning set has a row satisfying

    ||lambda||_1 >= [2^k/(24rho^(m+N-1))]^(1/2).    (Q3)

Thus Gamma has that lower bound at every odd normal N. At k=floor(N/2)
it grows exponentially, since rho<sqrt(2). More generally it refutes
WB_kappa for every kappa>log2 rho=0.3570186... . This holds at every odd normal order and every fixed shift m.

## Positive quartic system

Start z0=z1=z2=z3=1 and define

    e_n=z_n mod 2,
    z_(n+4)=z_(n+1)+(z_n+e_n)/2.                   (F1)

The characteristic polynomial of the homogeneous part is
P(X)=2X^4-2X-1. Its reciprocal polynomial

    B(T)=T^4+2T^3-2

is Eisenstein at 2, hence irreducible. Let beta be a root. Every
2-adic conjugate has v2(beta)=1/4: equivalently, in an extension of Q_2,
beta^4=2(1-beta^3) forces that valuation (or use the single Newton edge).
For an integer 4-tuple A=(A0,A1,A2,A3), put

    T(A)=beta^3 A0+2 A1+2beta A2+2beta^2 A3,
    Q4(A)=Norm_(Q(beta)/Q)(T(A))/8.

The norm is an integer. Each 2-adic conjugate of T(A) has valuation
at least 3/4, so the norm is divisible by 8. Thus Q4 is an integer.
Also Q4(A)=0 iff A=0, because B is irreducible and T(A) has degree at
most 3 in beta.

For lambda in the k-column relation lattice, define A_i=sum lambda_r
z_(m+r+i). Its first k carry sums vanish. For
T_i=T(A_i,A_(i+1),A_(i+2),A_(i+3)), (F1) gives

    T_(i+1)=beta^(-1)T_i, 0<=i<k.

The terminal T_k has valuation at least 3/4 at all four conjugates.
Therefore T_0 has valuation at least (k+3)/4 there and

    2^k divides Q4(A0,A1,A2,A3).                  (F2)

For the actual forced sequence,

    T_(n+1)=beta^(-1)T_n+beta^2 e_n,
    T_n=-sum_(i<N) beta^(i+3)e_(n+i)+beta^N T_(n+N). (F3)

At an odd Hankel index, M^(-1)T^(m) has i-th coordinate of valuation
(i+3)/4; its error has valuation at least (N+3)/4. Thus T^(m) is outside
the first k columns for k<N. Every Q-spanning integral set therefore
contains a row with Q4 nonzero, and (F2) applies to it.

The binary word is not eventually periodic. Otherwise differences of
states separated by its eventual period would be homogeneous for every
k. Their fixed Q4 would be divisible by all 2^k, so all four initial
differences would vanish. That would make a state tail periodic, contrary
to unboundedness of this positive recurrence. Normal indices are cofinal.

## Quartic real price

P has one positive real root rho4 in (1,8/7), one negative root -b,
and one nonreal conjugate pair. The derivative 8X^3-2 shows exactly the
two real roots. To see that the nonreal pair is inside the unit circle,
b is the positive zero of 2b^4+2b-1. At b=1/(2rho4), multiplying that
polynomial by 8rho4^4 gives

    1+8rho4^3-8rho4^4=8rho4^3-8rho4-3<0.

The last expression is increasing for rho4>=1 and is already -69/343
at 8/7. Thus b>1/(2rho4). The product of the four root moduli is 1/2,
so the squared modulus of the nonreal pair is 1/(2rho4 b)<1. Also b<1.
Consequently the product of expanding moduli is exactly rho4.

For each real/complex embedding, (F3)'s recurrence bounds T_n by a
constant times max(1,|gamma|)^n, where gamma is the corresponding root
of P. No root is on the unit circle. Taking the four factors of the
norm gives a fixed constant C>0, depending only on the initial four
ones, such that

    |Q4(A)| <= C rho4^(m+N-1) ||lambda||_1^4.

The forced nonzero norm direction yields

    Gamma_k(m,N) >= [2^k/(C rho4^(m+N-1))]^(1/4)   (F4)

at every odd normal N. In particular, WB_(1/5) is false:

    rho4<8/7,   (8/7)^5=32768/16807<2.

The same proof refutes every kappa>log2 rho4=0.1761960... . Hence the
quarter-order repair is false as well. No numerical root estimate is
used in the rigorous fifth-order conclusion.

Cofinality follows from nonperiodicity and [[theory/models_computation/fixed_source_rigidity/L11292_effective_odd_order_gaps/_index|the first-discrepancy construction]]. The positive recurrences are unbounded: their state sequences are nondecreasing from the stated initial conditions, and a bounded integer sequence would be eventually constant; substituting a positive constant in either recurrence is impossible.
