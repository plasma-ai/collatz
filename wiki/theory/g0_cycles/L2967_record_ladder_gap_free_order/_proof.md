---
name: theory/g0_cycles/L2967_record_ladder_gap_free_order/_proof
desc: "Closed-source record identities, their logarithmic domain, and the reversed label order at gap-free total pairs."
tags: []
sources: []
created: 2026-10-28T00:58:36Z
updated: 2026-11-26T21:53:56Z
---

# theory/g0_cycles/L2967_record_ladder_gap_free_order/_proof

***

**Verification record.** This is a complete author-recorded argument,
tier 0, with finite author checks. No independent review, formal proof,
claim of priority or proof of L526 is asserted. The
[[research/g0_cycles/cyclic_lag_minors/closed_source_units/evidence/_index|portable exact evidence]]
reconstructs its stated controls. The general deductions use the written
proof; numerical experiments are not a universal premise.

Write mu*x_i+c=2^{e_i}x_{i+1} for one closed odd cycle,
with positive exponents, K phases, A=sum e_i, B_0=0 and
B_{t+1}=B_t+e_t. Extend x periodically and B by B_{t+K}=B_t+A.
Put D=2^A-mu^K and S_t=sum_{0<=u<t}mu^{t-1-u}2^{B_u}; S=S_K.
Then D*x_0=cS. For positive forcing and positive labels, D>0;
rotate to the minimum m=x_0. The target uses mu=3,c=1.
All signed and multiplier-five controls keep their native mu and c.
N_{2,3}(z)=|z|_infinity |z|_2 |z|_3 for nonzero rational z;
core_6(n) removes all factors two and three from |n|.

## Closed-source records

Let mu>=3 be odd, c>0, and take a primitive positive rational cycle.
Set P(t)=B_t log 2-t log mu and Lambda=P(K)>0. Iterating from an
earlier phase u to t and then letting u tend to minus infinity gives

    x_t=(c/mu) sum_{u<t} exp(P(u)-P(t)).

Indeed the homogeneous term exp(P(u)-P(t))*x_u tends to zero:
the periodic labels are bounded and P(u+K)=P(u)+Lambda.
Splitting the sum at zero gives, for t>=0,

    x_t=exp(-P(t))*m+(c/mu)*N_t,
    N_t=sum_{0<=u<t} exp(P(u)-P(t)).

A rung is a strict positive record of P after zero. At a rung each
summand is less than one, so N_t<t. Minimality and P(t)>0 give
0<=x_t-m<c*N_t/mu. For mu=3 put kappa_t=(x_t-m)/2. Then

    D_t*m=c*S_t-2^{B_t+1}*kappa_t,
    D_t=2^{B_t}-3^t>0,
    0<=kappa_t<c*N_t/6,
    m<=c*S_t/D_t.

The last equality holds exactly when kappa_t=0. For an ordinary
odd source kappa_t is integral; primitivity makes it zero only at
multiples of K. An interior unit rung therefore has kappa_t>=1,
N_t>6 and (1-exp(-P(t)))*m<=N_t/3-2.

For consecutive rungs t<t', write l=t'-t, b=B_{t'}-B_t and
S_block=sum_{t<=u<t'}3^{t'-1-u}2^{B_u-B_t}. The actual block row gives

    (2^b-3^l)*m=c*S_block+2*3^l*kappa_t-2^{b+1}*kappa_{t'}.

Summing the normalized rows around the complete rung cycle yields
sum (1-rho_i)y_i=sum drift_i, where rho_i=3^{l_i}/2^{b_i}.
This is exact balance, not a strict positive circulation.

If gcd(c,6)=1, ordinary odd cycle labels are prime to three, since
every label is a predecessor's (3x+c)/2^e. For T<K, rung labels are
distinct members of (m,m+cT/3), odd and prime to three. The two
allowable residue classes modulo six give at most cT/9+2 rungs.

## The logarithmic domain and collinearity

Always exp(-P(t))>=1-c*N_t/(3m). Only when c*N_t<3m may one define
the finite real beta_t=-log(1-c*N_t/(3m)) and infer P(t)<=beta_t.
Otherwise set beta_t=+infinity. Equality in the finite bound holds
exactly when x_t=m. The ordinary offset word (1,1,2,4,3), c=19,
m=5, has at t=4 the mass N_t=219/256 and logarithm argument
-107/1280. Thus an unconditional finite logarithm would be false.

For rungs t_1<t_2 with finite beta_i, the condition
max(beta_1*t_2,beta_2*t_1)<log 2 implies
B_{t_1}t_2=B_{t_2}t_1. This follows from

    (B_{t_1}t_2-B_{t_2}t_1)log 2=P(t_1)t_2-P(t_2)t_1:

both positive terms on the right are below log 2, so the integer
on the left has absolute value below one. The approximation
c*t/(3m) is not an upper bound for -log(1-c*t/(3m)) and cannot
replace beta in this criterion.

## Gap-free total pairs fix the entire label order

Assume the explicit gap-free condition

    no integers 0<l<K,b satisfy
    0<b log 2-l log mu<Lambda.                         (GF)

Choose s maximizing P over one period. Distinct times have distinct
P values because a nontrivial power of two is not a power of odd mu.
A proper future prefix from s exceeding P(s) must wrap to some u<s.
It would give 0<P(s)-P(u)<Lambda, contrary to GF. Equality at an
endpoint also forces an impossible power equality. Thus the rotation
at s is ballot: every proper prefix increment is negative. Its affine
blocks all expand and have positive forcing, so x_s is the minimum.
For this rotation the only rungs are the positive multiples of K.

For arbitrary i<j<i+K put delta=P(j)-P(i). If delta<0, the direct
block expands with positive forcing, so x_j>x_i. If delta>0, GF
forces delta>Lambda: equality with Lambda would force an impossible
power equality on the proper complementary block. That complementary
block has increment Lambda-delta<0 and expands from x_j to x_i.
Thus x_j<x_i. On any chosen period, the strict order of the labels
is exactly the reverse of the order of P.

Consequently every proper first-crossing edge, the first later phase
where P exceeds its starting value, strictly decreases its label.
The minimum's length-K edge returns to the same label. This conclusion
uses positive forcing, not ordinary integrality. It applies equally
to rational unit sources, their literal offset clearings, and the
native 5x+1 controls when their totals satisfy GF. No exclusion of
those existing cycles follows.

## Coupled interior charge residues

For mu=3, at an interior ordinary rung the identity above gives

    kappa_t=c*S_t*2^{-B_t-1} mod D_t,
    1<=kappa_t<c*S_t/2^{B_t+1}.

All inverses exist since D_t is prime to six. Two rungs t<u must
have the same minimum, hence

    D_u(c*S_t-2^{B_t+1}kappa_t)
      =D_t(c*S_u-2^{B_u+1}kappa_u).

Put E=B_t*u-B_u*t and g=gcd(D_t,D_u). If E!=0, crossing powers
of the congruences 2^{B_t}=3^t and 2^{B_u}=3^u modulo g gives
g|gcd(2^{|E|}-1,3^{|E|}-1). If E=0, write
(B_t,t)=a(p,q), (B_u,u)=b(p,q), gcd(p,q)=1. The Euclidean
identity for differences of powers gives
g=2^{p*gcd(a,b)}-3^{q*gcd(a,b)}.
These are compatibility identities. No uniform incompatibility of the
unit charge intervals is proved.
