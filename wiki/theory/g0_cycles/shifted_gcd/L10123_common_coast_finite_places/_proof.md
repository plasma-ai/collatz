---
name: theory/g0_cycles/shifted_gcd/L10123_common_coast_finite_places/_proof
title: "Complete rational closing controls at finite places"
desc: "Exact seven-adic lifts and a simultaneous finite-place, real-height construction."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Complete rational closing controls at finite places

***

## Conventions and exact valuation

Write a=3^266,b=2^422, alpha=a/b, beta=3a/(2b). For a word, compose
its maps as Z -> (P/Q)Z+K*S/Q with integer P,Q,S, where Q is the
product of the displayed power-of-two denominators. Positive closure
has D=Q-P>0 and Z_0=K*S/D. The raw gcd is gcd(D,S).

D is prime to six. In the cyclic sum for a phase, the unique term
with least two-adic valuation is the product of the denominator of
its next letter with all the other odd numerators. All other terms
include another denominator. Since K is odd, v2(Z_i) is exactly 422
or 423 according to that next letter. Thus each letter is determined
by its rational phase. A primitive word gives a cycle of the same
least period. None of these facts makes its odd denominator one.

## Unbounded cancellation at the selected root seven

For the raw intercept use maps A_0(Z)=alpha*Z+1, B_0(Z)=beta*Z+1.
Exact arithmetic gives

    alpha=4 mod7, beta=6 mod7,
    alpha=32 mod49, beta=48 mod49, alpha^3=36 mod49,
    K=6 mod7.

In particular v7(alpha^3-1)=1. Binomial expansion shows that
alpha has order o_k=3*7^(k-1) modulo 7^k, and alpha^3 generates
the units equal to one modulo seven. Since -beta^(-1)=1 mod7,
there is a unique j_k=3s_k in [0,o_k) satisfying

    alpha^j_k=-beta^(-1) mod7^k.

Construct it by testing the seven lifts s+d*7^(k-2) at each next
precision. The first nonzero binomial coefficient proves uniqueness
and existence. Let j=j_k,o=o_k and take

    A^(j+o) B A^j B.                                (1)

The zero count R=2j+o is odd and the one count is two. They are
coprime, and the word is primitive because the zero runs are unequal
(or only one is nonempty when j=0). Its multiplier is less than one:
R>=3, alpha<4/5, beta<6/5 and (4/5)^3*(6/5)^2<1.

Modulo 7^k its multiplier is one. Under that equality, direct
composition gives the raw intercept T the identity

    (alpha-1)T=(alpha-beta)(beta*alpha^j+1).

The final factor vanishes and alpha-1 is a unit. Thus both D and S
are divisible by 7^k. This is the actual closing root, not another
root seen by a norm. It proves the unbounded common-divisor assertion.

The first ten j-values are

    0,0,126,420,1449,23058,275163,1686951,6628209,23922612.

The first four words have lengths 5,23,401,1871 and exact raw gcds
7,49,343,2401. Only divisibility by 7^k is asserted at every depth;
no fixed statement about the other common primes follows from this sample.

## A real exclusion for the fixed-count family

For any word with at most two B letters and at least three A letters,
each A-count occurs at most three times among the proper backward
partial products at any phase. Hence

    S/Q <= 3*beta^2/(1-alpha),
    P/Q <= alpha^3*beta^2 < 1,
    Z_i <= K*3*beta^2/((1-alpha)*(1-alpha^3*beta^2))
        < (67500/821)K < 100K < 2^422.

The rational constant uses alpha<4/5 and beta<6/5. It contradicts
the ordinary positive integer floor at exact valuation 422 or 423.
This proves unconditional nonintegrality of (1) at every depth.
The restriction to at most two expanding letters is used in the sum.

## Local integrality at any finite prime set

Let P be a finite prime set. Two and three are already harmless
because D is prime to six; at two the exact valuations above hold.
For every selected p>=5, alpha,beta are units and

    alpha-beta=-alpha/2 is a unit modulo p.

Thus at least one of alpha-1,beta-1 is a unit. Choose E divisible
by the orders of both slopes modulo all selected primes. Define

    s_A=v_p(alpha^E-1), s_B=v_p(beta^E-1),
    a0=v_p(alpha-1), b0=v_p(beta-1).

If a0=0, enlarge the B exponent's p-part until
s_B>=s_A+max(1,b0). If a0>0, then b0=0; enlarge the A exponent's
p-part until s_A>=s_B+max(1,a0). The valuation increases are exact:
for an odd prime, expansion of (1+p^s u)^p gives valuation s+1,
and raising to a p-adic unit power keeps valuation s. Extra powers
of other primes do not affect this valuation. Thus all choices can
be made simultaneously, producing base counts r0,n0.

Let M be the product of the selected primes at least five (or one
if there are none). Take

    r=r0*R, n=n0*S, R=S=1 mod M.

At each selected prime one of alpha^r-1,beta^n-1 has strictly smaller
valuation d_p. Its corresponding affine run intercept has valuation
d_p, while the other intercept has valuation at least d_p. Therefore

    v_p(1-alpha^r beta^n)=d_p,
    v_p(beta^n*(alpha^r-1)/(alpha-1)
                   +(beta^n-1)/(beta-1)) >= d_p.

K times the latter expression divided by the former is the exact
closed value of A^r B^n, so it is p-adically integral. Each following
phase stays so, because its slope is a p-adic unit and K is integral.
This is integrality at all powers of each selected prime, not just
a truncated congruence test.

## Simultaneously making every real phase large

Set L_A=422 ln2-266 ln3>0 and L_B=267 ln3-423 ln2>0. Their ratio
is irrational: a rational relation would make ln3/ln2 rational,
since the exponent determinant is 156. Let rho=r0*L_A/(n0*L_B).
For R=1+M*u,S=1+M*v,

    delta/(M*n0*L_B)=(rho-1)/M+rho*u-v,
    delta=r*L_A-n*L_B.

An irrational rotation has dense fractional parts. One elementary
proof uses pigeonhole differences to obtain arbitrarily small nonzero
rotation steps; their successive multiples meet every interval, and
the same holds for every tail. Small positive representatives above
therefore give unbounded positive R,S in the specified progressions
with delta tending to zero from above. No local valuation changes.

The total multiplier is exp(-delta)<1. At the end of the contracting
run the closed minimum is

    w=c_A+(c_A-c_B)*(exp(-delta)-alpha^r)/(1-exp(-delta)),
    c_A=K/(1-alpha)>0, c_B=K/(1-beta)<0.

This follows by composing the two maps around their fixed centers.
It exceeds c_A; the A-run decreases toward c_A and the B-run
increases, so all phases are at least w. As r tends to infinity and
delta to zero, w tends to infinity. More explicitly, delta<1/4 and
alpha^r<1/4 imply w>K/(2*delta). Thus every prescribed H is passed.
The two nonempty constant cyclic runs make the word primitive, and
the forced valuations make its rational phase cycle primitive too.

These existence and local assertions are unconditional. The
[[theory/g0_cycles/shifted_gcd/L10122_common_coast_binary_exclusions/_index|two-run exclusion]]
shows that the resulting cycles are nonordinary with its explicit
published Rhin qualification. No coprime-count condition is asserted
for this simultaneous finite-place construction.

## Compressed exact witness

For P={5,7,11,13}, use E=60,r0=300,n0=8580,M=5005 and

    r=10158534306197328023014840372376095889912683487459544841929707056687810162153758300,
    n=21964476417072487805360160870831886338747309862592029892943154252140896022857563380.

The evidence reads these counts from its retained asset. Rational
intervals for ln2 and ln3 prove 0<delta<2^-200. They use 330 terms
at z=1/3 and 520 at z=1/2 in

    ln((1+z)/(1-z))=2*sum_(j>=0) z^(2j+1)/(2j+1),

with omitted tail at most 2*z^(2J+1)/((2J+1)*(1-z^2)). Since K>2^229
and r>=7 gives alpha^r<(4/5)^7<1/4, every Z_i>2^423.
Modular binary powering of the complete affine runs verifies

    p       v_p(D)    v_p(S)    v_p(K)
    5          2          2          1
    7          1          1          0
    11         1          1          0
    13         1          1          0.

The valuations are those of the full integer closing D,S: the power
of two Q relating them to the rational multiplier and intercept is
a unit at these primes. No enormous power with exponent r or n is
materialized. The counts were obtained by combining consecutive
continued-fraction convergents in the residue classes R=S=1 mod5005;
replaying that discovery is unnecessary because the retained counts
and every required inequality and valuation are checked directly.

The reduced denominator thus avoids 2,3,5,7,11,13, while ordinary
closure is excluded by the qualified theorem. A missing prime must
depend on the word. The construction gives the same conclusion for
any fixed finite prime list, with all local multiplicities retained.

## Scope of the obstruction

This does not refute a divisor test that chooses a prime from the
complete denominator of the current word. It defeats a fixed prime
list, a fixed bound on seven-adic cancellation, and real floors as
substitutes for ordinary integrality. Formal polynomial cancellation
does not explain the finite-place controls: in a two-run word the
geometric identity for a common root would force both X^r=1 and
((3/2)X)^n=1, impossible in absolute value. The exceptional roots
1 and 2/3 are not roots of the closing binomial.

The real bounds use the actual positive K and alpha<1<beta. They
are not transferred to a negative offset or another multiplier.
The complete closing equality is retained throughout; positive rational
closure and selected p-adic integrality are never called ordinary closure.
