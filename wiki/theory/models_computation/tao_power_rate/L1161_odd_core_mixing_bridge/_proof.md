---
name: theory/models_computation/tao_power_rate/L1161_odd_core_mixing_bridge/_proof
title: Proof of the odd-core mixing bridge
desc: Geometric memorylessness gives the conditional exponent; coefficient telescopes give exact column and inverse-dyadic identities.
tags: []
sources: []
created: '2026-10-24T15:42:17Z'
updated: '2026-10-24T15:42:17Z'
---

# Proof of the odd-core mixing bridge

***

All residues of a rational with a power-of-two denominator are
interpreted modulo the relevant odd modulus. Write `e(x)=exp(2 pi i x)`.

## First crossing with the size twist retained

Let `k>=0`, let `u` be an integer prime to three, and put
`T=min{j:A_j>k}`. On `T=t<=n`, condition on the prefix through `t-1`,
with height `s<=k`. The probability that the next increment exceeds
`k-s` is `2^(-(k-s))`; its excess is a fresh geometric variable.
The remaining word, including that excess, has length `ell=n-t+1`.
The total height is exactly `k+A'_ell`. Define the integer prefix

    C_(t-1)=u sum_(j<t) 3^(j-1)2^(k-A_j),
    w_(n,k,t)(u)
       =E[e(-C_(t-1)/3^n)1_(A_(t-1)<=k)2^(-(k-A_(t-1)))].

The modular offset splits into this prefix and `3^(t-1)` times an
independent level-`ell` offset at frequency `u`. Therefore

    Phi_n(2^k u,tau)
      =E[e(-u2^k X_n/3^n) exp(i tau A_n); A_n<=k]
        +exp(i tau k) sum_(t=1)^n w_(n,k,t)(u)
                                      Phi_(n-t+1)(u,tau).              (1)

Every sum is justified by absolute probabilities. The partial heights
are the success locations of independent Bernoulli trials. Thus, for
`B` with distribution `Binomial(k,1/2)`,

    |w_(n,k,t)(u)|<=P(B=t-1),       P(A_n<=k)=P(B>=n). (2)

At `k=0`, (1) is an identity at the same unreduced core. It is not an
induction step proving decay there.

## Exponent transfer

Represent a primitive frequency by a nonzero centered integer and write
its absolute value as `2^k u`, with `u` positive odd. Put `lambda=log_2 3`.
Then `k<=lambda n` and `u<=3^n 2^(-k)`. A negative frequency is handled
by complex conjugation and reversal of `tau`.

For an admissible `r,kappa`, put `s=log((1+r)/(2r))>0`. Chernoff gives

    P(B>=n)<=r^n E[r^(-B)]=r^n exp(sk).

Using the assumed core bound on the remaining terms in (1), and extending
the binomial sum by nonnegative terms, gives a warm-term bound

    C u^kappa r^n exp(sk)
      <= C exp(n(log r+kappa log 3)+k(s-kappa log 2)). (3)

The maximum of this affine exponent for `0<=k<=lambda n` occurs at an
endpoint. Its two values divided by `n` are `log r+kappa log 3`
and `log r+lambda s=-I(r)`. The cold term is at most `exp(-I(r)n)`.
Consequently

    |Phi_n(xi,tau)|<=(1+C)exp(-gamma n).

Here `I(1/3)=I(1)=0` and
`I'(r)=(lambda-1-r)/(r(1+r))`, so `I(r)>0` on `(1/3,1)`.
The other endpoint is strictly negative by the core-growth hypothesis.
This proves the stated exponent uniformly in `tau`.

At `rho=lambda-1`, the maximal value of `I` is approximately `0.05498`,
and the admissible growth threshold is
`kappa_0=-log(rho)/log(3)`, approximately `0.48808`.
These are constants in a conditional theorem, not an assertion of the
actual optimal decay rate or of extremality of powers of two.

## Exact doubling and column cancellation

For `|z|<=1` set

    F_n(v,z)=E[e(-v X_n/3^n)z^A_n]
            =sum_(A>=n)c_n(A;v)z^A,        F_0(v,z)=1.

Separating `a_1=1` from `a_1>=2`, with the same memoryless reset, gives

    F_n(2v,z)=(z/2)F_n(v,z)
                 +(z/2)e(-v/3^n)F_(n-1)(v,z).       (4)

For odd integer `u`, define
`E_n(u)=e(-u(1-3^(-n))/4)`, `E_0(u)=1`.
Since `(3^n+u)/2` represents `u/2`,
`-e(-(u/2)/3^n)=e(-u/(2*3^n))`. Solving (4) successively yields

    F_n(u/2,z)/E_n(u)
       =1+2z^(-1)sum_(j=1)^n F_j(u,z)/E_j(u).        (5)

The negative power of `z` is removable. For each fixed height `A`,
choose `n>A+1`; the left side has no coefficient below degree `n`.
Equating coefficients in (5) gives the unconditional finite identity

    sum_(j=1)^A E_j(u)^(-1)c_j(A;u)
       =-1/2 if A=1, and 0 if A>=2.                  (6)

This is cancellation across depths at a fixed height, not within a
depth. For `|z|<1`, the bound
`|F_j(v,z)|<=(|z|/(2-|z|))^j` also gives the analytic identity

    sum_(j>=1) F_j(u,z)/E_j(u)=-z/2.                 (7)

On the unit circle, (7) follows whenever that series is absolutely
summable. The finite identity (6) needs no boundary limit.

## Exact inverse-dyadic tail

For `v=u/2^h` put `Q_0(v)=1` and
`Q_n(v)=product_(j=1)^n[-e(-v/3^j)]`.
The same telescope, followed coefficientwise to a depth exceeding `A+1`,
gives, for `n>=1` and `A>=0`,

    c_n(A;v)=-2Q_n(v)
                   sum_(j=n+1)^(A+1)c_j(A+1;2v)/Q_j(v).               (8)

An empty sum is zero. If `H_j(2v):=sum_A|c_j(A;2v)|<=D r^j`,
Tonelli applied to (8) gives

    H_n(v)<=2sum_(j>n)H_j(2v)
           <=D [2r/(1-r)]r^n.                       (9)

Iterating proves
`H_n(u/2^h)<=C u^kappa[2r/(1-r)]^h r^n`
from the corresponding coefficient bound at `u`.
The all-twist version follows from the all-twist core bound alone:
inside the disk the telescope gives the tail series; the maximum
modulus principle bounds its summands by `D r^j` throughout the disk.
Uniform convergence then extends the identity to the unit circle.
This avoids assuming a limiting value for the reciprocal-core sequence.

For fixed `u` and `r=rho`, the bound is exponential when `h/n` stays
strictly below `(-log rho)/log(2rho/(1-rho))`, approximately `0.51741`.
A fixed finite set of cores with only linearly many positive or negative
dyadic exponents still covers only linearly many residues per core.
It does not cover the exponentially large primitive frequency group.

## Controls and scope

The sign change for 3x-1 conjugates the character and reverses the twist.
For base five the same algebra has `lambda_5=log_2 5>2`;
`I_5'(r)=(lambda_5-1-r)/(r(1+r))>0` on `(0,1)`, with `I_5(1)=0`.
Thus `I_5(r)<0`, and the cold-probability bound supplies no exponential
rate there. No statement concerns a single positive Collatz orbit.
The required uniform core estimate is not proved by these identities.
