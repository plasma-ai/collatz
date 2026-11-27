---
name: theory/g2_divergence/L4368_full_phase_integral_lattice/_proof
title: "Proof: Integral completion of all phase columns"
desc: "The complete aligned phase-column lattice lies between 3Z^(m+1) and Z^(m+1); adjacent-column differences also bound every r-minor by ceil(9R+4)^r."
tags: []
sources: []
created: 2026-10-26T22:00:00Z
updated: 2026-10-26T22:00:00Z
---

# Proof: Integral completion of all phase columns

***

For R>=1 put rho=log_3(2), K_s=ceil(s rho), H_s=3^K_s/2^s.
For 1<=x<3 define the aligned integer row

```text
N_s(x)=floor(R H_s x)              if H_s x<3,
       3 floor(R H_s x/3)         if H_s x>=3.
```

The phase parameter is x=3^b, 0<=b<1. On an actual clean start t,
x=(1+c_infinity)3^O'(t)/2^t and R=(z_0+c_infinity)/(1+c_infinity).
For a full-phase lattice no actual realization is assumed. Every finite
row set is constant on finitely many half-open phase cells, and each cell
value occurs in its interior.

## The full-phase lattice

The lattice contains all phase cells, before any restriction to original
return columns. Let

    Lambda_m(R) = span_Z {(N_0(x),...,N_m(x)) : 1<=x<3}.

There are finitely many column values. For every R>=1,

    3 Z^(m+1) subset Lambda_m(R) subset Z^(m+1).       (PC)

In particular every Smith invariant factor is 1 or 3. Full-phase target
membership costs a positive multiplier at most three, uniformly in m.
This is not a statement about the target cost in a chosen pd bank, nor a
coefficient-norm bound.

## Lifted step function and non-ternary primes

Define on the real line

    F(b)=3^floor(b) floor(R 3^{b-floor(b)}),
    F(b+1)=3F(b).

For b in [0,1), N_s(3^b)=3^K_s F(b-s rho), with
rho=log_3 2 and K_s=ceil(s rho). The interior jumps of F on (0,1)
occur at beta=log_3(k/R), R<k<3R, and have size one. There is at least
one. Its boundary jump at zero is c/3, where

    c=3 floor(R)-lim_(y upward to 3R) floor(y) in {-2,-1,0,1}.

Fix one interior jump beta. In its rotation orbit, let j_d be the jump of
F at beta+d rho. Only finitely many j_d are nonzero: the unit interval has
finitely many jump points and distinct integer d give distinct phases.
In particular j_0=1. Let J(X)=sum_d j_d X^d, a nonzero Laurent polynomial
over Z[1/3]. For a row combination a_s, the jumps in this orbit are the
coefficients of

    A(X)J(X),   A(X)=sum_(s=0..m) a_s 3^K_s X^s.     (JP)

For a prime ell other than three, reduction modulo ell is legitimate.
If the row combination vanishes at every phase, it also vanishes on every
integer translate since three is invertible. All its jumps vanish. But
J is nonzero modulo ell (j_0=1), and the Laurent polynomial ring over the
field has no zero divisors. Thus all a_s vanish modulo ell. The columns
therefore have full row rank modulo every ell other than three. They have
full rational rank, and their integral index is a power of three.

This argument includes ell=2. It also proves independence of any finite
set of distinct translates of the nonconstant ideal quotient parity.

## The ternary exponent is at most one

Use the ordinary rational 3-adic valuation, and for a nonzero Laurent
polynomial P define

    w(P)=min_d (v_3(P_d)-rho d).

The minimizing exponent is unique because rho is irrational and every
coefficient valuation is integral. Consequently w(PQ)=w(P)+w(Q): the
unique product of the two minimizing coefficients cannot cancel.

Suppose an integral row combination G(b)=sum_s a_s N_s(3^b) is divisible
by 3^k for every phase b in [0,1). On a lift beta+d rho with integer part
n, an interior jump of G has valuation at least k+n. At an integer
boundary its valuation is at least k+n-1, since the left cell has one
less power of three. Hence the jump polynomial in (JP) obeys

    w(AJ) >= k+beta-1.

Since j_0=1, w(J)<=0, and therefore

    min_s (v_3(a_s)+K_s-s rho) >= k+beta-1 > k-1.

Each K_s-s rho belongs to [0,1). Thus every a_s is divisible by 3^(k-1).
If the column lattice had a Smith factor divisible by nine, an integral
dual vector primitive modulo three would annihilate it modulo nine,
contradicting this conclusion with k=2. Together with the non-ternary-prime argument this proves
(PC). No external multiplicative-group theorem is used.

The proof does not use original inverse admissibility. With monodromy
five it gives the analogous multiplier-five conclusion; it must not be
represented as a base-three exclusion of quinary divergence.

## Ordered-column variation

Each branch of the phase row is nondecreasing. At the single changeover the downward
jump is at most two, because floor(3R)-3floor(R) is at most two; exact
endpoints only decrease that downward jump. Also 0<=N_s(x)<9R. For ANY
ordered sample x_1<...<x_n, therefore,

    |N_s(x_1)| + sum_(i=2..n)|N_s(x_i)-N_s(x_(i-1))|
       <= 9R+4 <= C_R,       C_R=ceil(9R+4).                    (TV)

Replace the columns of the value-row matrix by its first column and adjacent
column differences. This is a unimodular integer operation. Every transformed
row has l1 norm at most C_R, and hence at most C_R nonzero entries. It applies
to any selected column subset too. Hadamard's inequality gives

    every r by r minor has absolute value at most C_R^r.       (M)

For the equations N_0=...=N_m=0 this controls cofactor circuits by C_R^r,
r<=m+1. These equations have the same integer kernel as the initial-value
row and the m aligned defect rows: the recurrence
2N_(s+1)=3^(K_(s+1)-K_s)N_s+Delta_s proves equivalence successively.
The determinant estimate has no r^(r/2) loss. Constants may depend on the
fixed seed, since 1<R<=z_0. They cannot be treated as absolute constants when
comparing seeds or finite realizers.

## Scope and controls

The proof uses step-function jumps and the irrationality of log_3(2).
It uses no integer-orbit admissibility. Replacing monodromy three by
five gives a multiplier-five analogue, so this alone cannot distinguish
Collatz from the quinary control. The original-pd application requires
L4367 or another proved phase-coverage statement.
