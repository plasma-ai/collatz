---
name: theory/g2_divergence/L4849_original_endpoint_curvature_controls/_proof
title: "Proof of L4849"
desc: "Persistent cycle errors, certified original-source signs and their exact limitations."
tags: []
sources: []
created: 2026-10-28T04:45:00Z
updated: 2026-10-28T04:45:00Z
---

# Proof of L4849

***

The definitions are those on the card. Full pd at k means
d_(k+h)<=d_k+floor(2h/3) for all h>=0, where d_t=v2(x_t+1).
All integrals are normalized Haar integrals on the original time and
spatial tori. No independent phases replace an original source.

## A persistent error from commuting the weight with an average

For the fixed source1, at N=2K,

    F_(2K)=(u+s u^2)D_K(s^2), D_K(z)=sum_(j<K)z^j.

Let a=|D_K(s^2)|^2, s=exp(i theta),u=exp(i phi). Then
Y=2a+R, R=2a cos(theta+phi), and C_2Y=2a. Convexity of alpha gives
C_2 alpha(Y)-alpha(C_2Y)>=0 pointwise.

Each of the sets sin^2(theta)>=1/4 and sin^2(K theta)>=1/4 has measure
2/3, so their intersection has measure at least1/3. On this set
1/4<=a<=4. The conditional u-set |cos(theta+phi)|>=1/2 has measure
2/3 and |R|>=a. In the symmetric second-difference formula for alpha,
restrict the integration to 0<=t<=a/2. Then
3/8<=2a-t<=2a+t<=10. L4848's derivative formula gives

    alpha''>= (9/4)/(11^3*13^2)>1/100000.

The symmetric deficit is at least alpha''_min*a^2/4>=1/6400000.
Multiplying the two measure bounds proves1/28800000. The even cuts
are full pd of depth1 because this source is the cycle1,2. Thus a
summable L1 commutator fails for one fixed source, even on those cuts.
The signed numerator and its weight can still be estimated jointly.

A positive Stieltjes or Laplace mixture is not a representation of this
weight: its local series is
alpha(y)=1/2-y/8+y^3/128-y^5/1024+..., so alpha'''(0)=3/64>0.
A positive mixture of (y+t)^-1 or exp(-ty) has nonpositive third
derivative where finite. This rejects that particular representation;
the rational Catalan expansion in L4848 remains available.

## Why unsigned harmonic absorption loses necessary cancellation

Put r=|beta| and d=alpha-r^2. The defining quadratic implies

    r^2=alpha(1-2alpha)/(1-alpha),
    d=alpha^2/(1-alpha),
    g(Y)=log(1/(alpha(1+Y)))=-log(1-d)>=d>=r^4.

Since r<5/12, the tail after the third endpoint harmonic is bounded by

    r^4[1/2+2r/(5(1-r))]<=11g(Y)/14.                  (1)

Indeed isolate the k=4 term and use1/k<=1/5 for k>=5. Let T_N be
the integrated signed tail. Then
M_(N+1)-M_N=G_N+C3_N+T_N and |T_N|<=11G_N/14. It follows that

    C3_N+13G_N/7-(M_(N+1)-M_N)>=G_N/14.             (2)

For the source1 cycle, F_N has denominator1-s^2 and a numerator of
at most four distinct unit monomials, with any coincidences cancelling.
The elementary circle integral log|1-s^2| is zero. Jensen's inequality
applied to the sum of the numerator and denominator squared moduli
therefore gives M_N<=log6. On |1-s^2|>=1, a set of measure2/3,
|F_N|<=5. For every Y>=0,

    g(Y)=log(1+2/[(Y+1)(sqrt(Y^2+4)+Y)])
          >=1/[2(Y+1)^2].                            (3)

Use log(1+t)>=t/(1+t), sqrt(Y^2+4)<=Y+2 and (Y+1)^2>=1.
Thus G_N>=1/2028. Summing(2) proves the stated lower bound
-log6+(B-A)/28392. The coarser tail allowance6G_N/7 leads precisely
to the false supplier C3_N+13G_N/7; the sharper(1) exhibits its excess.
This is an unrestricted shallow-source obstruction, not a disproof of
a bound whose extra divergence hypothesis is used essentially.

## Curvature persists even on the bounded cycle

Use the same s-set of measure at least1/3, with1/4<=a<=4. There
|F_(2K)|<=4 and |F_(2K+1)|<=5. Along the density segment in L4848's
curvature integral, 0<=v<=25 and

    1/[sqrt(v^2+4)(sqrt(v^2+4)+2)]>=1/(26*28).

For fixed s, delta=Y_(2K+1)-Y_(2K) has a first spatial Fourier
coefficient of modulus sqrt(a), since m_(2K)=s^(2K)u.
Parseval gives the u-average of delta^2 at least2a>=1/2. The
curvature integral also has factor integral_0^1(1-t)dt=1/2. Hence

    D_(2K)^Phi>=1/(3*2*2*26*28)=1/8736.

The exact telescope is sum(A_N+2Re H1_N)=P_B-P_A+sum D_N^Phi.
Because0<=P_N<=M_N<=log6 on this source, discarding the curvature
leaves an unbounded cumulative gradient. The full signed expression
retains the cancellation and remains bounded on the cycle.

## The original source9 window

The states through time6 are

    (9,14,7,11,17,26,13).

All states after time4 have depth at most1, so cuts4 and6 are full pd
of depth1. Their odd/even counts are(3,1) and(4,2), respectively;
each satisfies10o>17e and n<2^N. Define Hk and Xi as on the card.
The certificate below establishes

    Xi_4+Xi_5>1/125,
    Re(H1_4+H1_5)>1/250,
    Re(H2_4+H2_5)<-1/4000,
    Re(H3_4+H3_5)<-1/50000,
    C3_4+C3_5>1/128, P_6-P_4>1/5.                    (4)

Thus the first old-weight terminal harmonic itself can be positive on
a qualifying window; the sign cannot be blamed only on a discarded
tail. The potential need not decrease on that window either. Exactly

    sigma_4=272/27, sigma_6=832/81,
    log(sigma_6/sigma_4)=log(52/51)<=1/51<1/5.

This refutes the unit log-sigma charge. A single permanent allowance
C(n,V) can absorb this finite window, so(4) does not refute it.

There is also a rational weak-scale certificate. Let
A_j(N)=integral Y_N^j and B_j(N)=sum_(l=0)^j binom(j,l)^2 A_l(N).
The latter is the independent endpoint-phase moment, retaining all old
correlations. Its difference eta_j=A_j(N+1)-B_j counts balanced tuples
with unequal new-terminal multiplicities and is nonnegative. For N4,

    A(4)=(1,4,28,256,2716), A(5)=(1,5,45,563,8653),
    B(4)=(1,5,45,545,7885), eta=(0,0,0,18,768).

The relation(0,0,4) against(1,1,2) has time sum4 and spatial sum35.
The finite remainder0<=z-z^2/2+z^3/3-log(1+z)<=z^4/4 gives, at
lambda=4^-6,

    Xi_4(lambda)>=89651/1125899906842624>0,
    Xi_4(lambda)+Xi_5(lambda)>=70289/1125899906842624>0.

For the window, sum eta_3=18 and sum A_4(N+1)=28015. This proof
uses no infinite moment series or numerical quadrature.

## Analytic quadrature errors for(4)

Apply the Haar shear s to s u^-3 and remove the common monomial u.
The six spatial exponents become(8,10,0,1,4,10). Use a512 by1024
tensor rule; the time/spatial degrees are at most5 and10.

For P with at most six unit monomials, extend Y=|P|^2 as the Laurent
polynomial P P^*, with exponent reversal in P^*. In one angular strip
of width1/(8d), other angles real, pairing reversed terms gives

    Re(1+P P^*)>=1-36(cosh(1/8)-1)>=91/127>1/2,
    |1+P P^*|<43.

Here cosh(1/8)-1<=1/127 and exp(1/8)<=8/7 suffice. The principal
logarithm is analytic and has modulus less than6. Contour shifting and
summing the nonzero multiples of the grid size L give error
12/(exp(L/(8d))-1). Telescoping tensor averaging adds the two errors.

The endpoint correction is M_5+M_6-J_4-J_5, where
J_N=integral log((Y_N+2+sqrt(Y_N^2+4))/2). Each J integrand is the
auxiliary real-phase average of the preceding logarithm and inherits
its strip bound. The total analytic error is therefore

    96/(exp(64/5)-1)<1/3000.                          (5)

For Hk, the kth auxiliary-phase Fourier coefficient of that logarithm
is (-1)^(k+1)(m beta)^k/k. Its continued integrand has modulus at
most6k, without needing a separate algebraic square-root continuation.
For the two times and two angular variables the error is

    E_k=48k/(exp(64/5)-1).                            (6)

For Phi, center the exponent interval in the continued variable. Each
factor changes by at most6(exp(1/16)-1)<=2/5. Write the continued
density Y=(z+e)(conjugate(z)+f), with |z|<=6 and |e|,|f|<=2/5.
Then |Y|<41. If ReY<=0, the bound ReY>=|z|^2-4|z|/5-4/25 gives
|z|<1 and hence |ImY|<24/25. Thus Y^2+4 avoids the nonpositive real
axis. Its principal square root D is analytic, ReD>0 and |D|<42.
The logarithm in Phi is analytic because2<|D+2|<44 and Re(D+2)>0.
The explicit formula then has |Phi|<50. Two endpoints and two variables
give total analytic error

    E_Phi=400/(exp(64/5)-1)<1105/10^6.                 (7)

## Phase enclosure and arithmetic model

All monomial phases are exact integers modulo1024. Machin's identity
pi=16 atan(1/5)-4 atan(1/239), evaluated by60-term alternating
rational series, gives a dyadic pi enclosure of width2^-100. The first
quadrant uses20-term rational sine/cosine series, with their alternating
remainders; quadrant symmetry covers the entire grid. The code checks
each binary64 component has total error at most epsilon=2^-52.

For positive real logarithms, exact dyadic range reduction puts the
argument in[1,2]. With v=(z-1)/(z+1)<=1/3, use
2sum_(j<24)v^(2j+1)/(2j+1), with remainder at most
2*3^-49/[49(1-1/9)]. A separate40-term rational enclosure supplies
log2. No library logarithm is a premise.

The declared arithmetic model is binary64 round to nearest, including
square root. Six-term polynomial sums have component error at most
32epsilon and density error below1024epsilon. Alpha has denominators
at least4 and |alpha'|<=1/8. Its products through the third power
have error below4096epsilon per point. Phi's square root is at least2
on the real grid, and its log argument is at least1; the complete
real evaluation has error below2^-35. The sequential-summation bound
n epsilon/(1-n epsilon), n=2^19, covers the bounded grid values and
also covers pairwise summation. Allowing10^-7 for each final integral
combination dominates root, evaluation, summation and subtraction errors.

An80-term rational exponential lower sum certifies(5)-(7). The
recomputed grid G_Xi exceeds43/5000, so
G_Xi-1/3000-10^-7>1/125. For the three modes, the driver checks
exact Fraction conversions of the computed means against intervals
[G_k-E_k-10^-7,G_k+E_k+10^-7]. Their approximate grid values are
0.00416736149, -0.00057417439, -0.00042121427. The respective
intervals imply the first three harmonic signs in(4). Combining their
lower or upper endpoints with coefficients2,-1,2/3 proves C3>1/128.
The potential grid difference is approximately0.26036395073;
subtracting(7) and10^-7 leaves more than1/5. The checker performs all
these comparisons rationally. These are author certificates under the
stated arithmetic model, not independently examined bounds.

## A positive joining for the corrected potential

Group F_61 by the original parity labels. Define Z_F as the sum of
the two squared moduli. Apply the exact successor map to each monomial,
keeping its original parity group, and call the corresponding sum Z_Q.
Multiplication by a common time or spatial unit does not change it.
The source27 moments from L4845, recomputed here, are

    integral Z_F=integral Z_Q=61,
    integral Z_F^2=5709, integral Z_Q^2=5705,
    0<=Z_F<=22^2+39^2=2005.

The cut61 has terminal53, depth1 and full pd; its counts39,22 satisfy
10o>17e and27<2^61. L4848's scalar formula gives

    alpha(y)-1/2+y/8=y^3/[8(sqrt(y^2+4)+2)^2],
    0<=Phi(y)-y/2+y^2/16<=y^4/512.

At lambda=4^-8 the linear terms cancel and the remainder yields

    integral[Phi(lambda Z_Q)-Phi(lambda Z_F)]
      >=lambda^2/4-lambda^4*2005^2*5709/512
       =526805491163/9444732965739290427392>lambda^2/5.

This is a weak-scale control, with no assertion of the joining sign
at lambda=1. It refutes a universal nonpositive joining for Phi.

## Original-source and formal controls

The finite evidence checks the forced grid identity and both endpoint
time identities in Q(sqrt(-3)), at three spatial phases and a nontrivial
unit time phase. It also checks the actual two-parity rational weights
and common three-root denominator. Ternary inputs are(27,61),(9,6),
((4^j-1)/3,2j+2) for j=2,4,8, (256,16) and(1,12); every chosen
cut is full pd. The signed positive cycles beginning5 and17 and a
finite quinary source7 prefix also satisfy the identities.

The shallow polynomial tape4(t+5)^2+1 fails exact forcing at101 to145,
whose true ternary successor is152. Such a formal tape can satisfy the
generic scalar identities without supplying the original arithmetic.
The identities alone distinguish neither three from five nor an integer
orbit from that tape. L4848 retains the3/4 versus5/4 quadrature factors
as resolution estimates only. Signed positive cycles remain allowed,
and no infinite quinary behavior or permanent mass bound is inferred.
