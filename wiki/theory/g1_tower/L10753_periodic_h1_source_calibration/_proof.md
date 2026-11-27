---
name: theory/g1_tower/L10753_periodic_h1_source_calibration/_proof
desc: Complete periodic tails prove two source irrationalities and expose the exact failure of four completions on a modified word.
tags: []
sources: []
created: 2026-10-28T19:00:00Z
updated: 2026-10-28T19:00:00Z
---

# theory/g1_tower/L10753_periodic_h1_source_calibration/_proof

***

Author-recorded argument. This is a calibration on explicit formal words,
not an irrationality assertion for arbitrary H1 words or a proof of L527.
It consumes [[theory/g1_tower/L10752_complete_complement_content/_index|the complete-content identities of L10752]]
and the endpoint metric comparison of L3899.

## Exact completion and the all-shadow bridge

For the shortcut map with odd branch (ax+eta)/2 set Y=(a-2)x+eta.
After a prefix of length s with m odd steps,

    2^s Y_s=a^m Y_0+A_s.

Initially A_0=0. An odd step multiplies A by a; an even step at
time t adds eta*2^t. A period of length ell, r odd steps and source
B has fixed bank -B/(a^r-2^ell). Its completed original bank is

    rho=(-A_s D-2^s B)/(a^m D), D=a^r-2^ell.             (7)

Always reduce this fraction completely, writing rho=A/b with b>0.
If the period expands in the real metric then D>0; its denominator
is odd. For the compatible 2-adic source theta, a first parity
mismatch at shortcut time E gives exactly

    v_2(A-b theta)=E.                                    (8)

This follows step by step from the oddness of a and a-2; equivalently
the rational x=(rho-eta)/(a-2) has exactly E common parity bits.
If the period bank is first reduced to P/Q, no prime dividing Q
can cancel in a prefix pullback: its numerator is 2^s P-A_s Q,
which is coprime to Q. Since D and a are coprime, the only new
cancellation to check is in the prefix factor a^m.

If (8) holds along completions for which
E-log_2(|A|+b) tends to infinity, theta is irrational. Otherwise
theta=c/e in lowest terms with e odd, and the nonzero integer
eA-bc is divisible by 2^E but has magnitude at most
max(|e|,|c|)(|A|+b), a contradiction.

There is also a quantitative endpoint bridge which must keep
proportional shadows. Suppose S>0, M=2^N, (A,b) is primitive,
b odd, and A=b theta mod M. Write h_rho=|A|+bS. Every
nonproportional shadow (A',b') obeys

    (|A'|+b'S)h_rho >= S |Ab'-A'b| >= SM.

Every proportional integer shadow is a positive integer multiple of
(A,b), after choosing positive denominator, and has height at least
h_rho. Thus the COMPLETE shadow minimum satisfies

    h_min >= min(h_rho,SM/h_rho).                        (9)

L3899, when S<=M and f_0=0, now gives

    lambda_2 <= sqrt(20/3) max(M/h_rho,h_rho/S).          (10)

A small noninteger shadow alone would not justify replacing (9) by
its second term. Both sides of the constructed height are required.

## H1 and bounded source for the whole block class

Let B(d,g)=O^d E O E^g, with d_j>=8, d_j tending to infinity,
d_(j+1)-d_j in {0,1}, and 2<=g_j<=4. For a=3 let t_j be
the starting shortcut time of block j. The deep-anchor scores
3d_j-2t_j strictly decrease. Every shallow odd or even position
is beaten by the next deep anchor. Within a deep run, a
present-dominated position of remaining depth delta must satisfy

    5 delta >= 3d_(j+1)-2g_j-4.

Every deep anchor is itself present-dominated, because all later
deep-anchor scores decrease and each intermediate score is below
the next deep anchor. Therefore present-dominated times recur and
their depths tend to infinity: this is H1, without a vacuous finite
record set. The block multiplier is at least 3^9/2^14>1, and
the bounded even gaps give a uniformly bounded within-block loss.
Thus the formal word also satisfies DIV*.

The real source mass has a separate elementary bound. Put

    R(d,g)=2^(d+g+2)/3^(d+1), c_g=1-2^(-g-2).

The contribution of block j is c_(g_j) R_j times the preceding
product of the R's. Since R_j<=2^14/3^9<1, the whole mass is
bounded by 16384/3299. With g_j<=3 it is below 1; with every
g_j=2 it is at most

    c_*=3840/15587 < 1/4.

Every sufficiently long prefix has S>=c_0=(2/3)^8 from its first
even deposit, and f_0=J_0=0. These bounds apply to each periodic
completion used below as well. In particular its ordinary real
bank has magnitude below the same source bound. None of this
asserts realization by one positive integer.

## Paired logarithmic depths

Take d_j=8+floor(log_2 j), g_j=2, j>=1. At j=2^k, k>=2,
put d=k+8, complete by B(d,2) repeated forever, and write

    m=(k+7)2^k-7, s=(k+10)2^k-10,
    B_d=15*2^d, D_d=3^(d+1)-2^(d+4).

The first mismatch occurs when the depth next rises, at

    E=(2k+22)2^k+k-2.                                    (11)

The FULL gcd in (7) is exactly 3^(d+1). To see its 3-adic part,
the last two prefix blocks have depth d-1. Write L=d+3,
B'=15*2^(d-1), and A_old for the preceding prefix source. Then

    A_s D_d+2^s B_d
      =3^(2d) A_old D_d
       +2^(s-2L) B' 3^d (3^(d+1)+2^L).

The second summand has 3-valuation d+1, and the first at least
2d>d+1. No other prime divides the complete gcd: modulo D_d
the numerator is 2^s B_d, and D_d is coprime to 3 and 5.
For 5 this follows from
D_d=2^(d+1)[(-1)^(d+1)-3] modulo 5. Consequently

    b=3^(m-d-1)D_d=3^m(1-R(d,2)).                        (12)

The real bank is in (-c_*,0), so |A|+b is within fixed factors
of 3^m. Equations (11)--(12) give
E-log_2(|A|+b)=(2-log_2 3)k2^k+O(2^k), which tends to
infinity. By (8), theta is irrational.

For an explicit paid supplier, take N=2 floor(E/2), n=N/2.
Here N is the odd-index contact size, selected using the shortcut-time
precision E; the two indices are not identified. The complete infinite
source supplies S_(N-1), which obeys the same uniform bounds.
The bounds c_0<=S<=c_* and (12) imply

    3^m/64 <= h_rho <= 3^m,
    h_rho/S <= 8*3^m.

Equations (9)--(10) therefore give the convenient safe bound

    lambda_2 <=256 max(2^N/3^m,3^m) < 3^n.              (13)

For the strict inequality, direct substitution in (11) gives
n-m=4*2^k+7+floor((k-2)/2)>=23 and
3m-n=(2k+10)2^k-21-floor((k-2)/2)>=35 for k>=2.
Using log_2 3>3/2,
both terms on the left of (13) are strictly below 3^n.
This is the fully paid endpoint base, since J_0=0.

## A Thue--Morse gap family

Let t_j be the parity of the number of ones in the binary expansion
of j, starting at j=0. Take

    d_j=8+floor(log_4 j), g_j=2+t_j, j>=1.

At stage j=p=4^k, the next 3p gap bits are
bar(T_(2k)), bar(T_(2k)), T_(2k), where T_l is the first
2^l bits t_0,t_1,... and bar denotes complement. Set d=k+8.
Complete at the stage beginning with bar(T_(2k)) repeated.

The prefix and period counts are

    m=((3k+23)p-23)/3, s=m+7p/2-3,
    r=(k+9)p, ell=(k+25/2)p,
    E=s+2ell+d+4=((18k+217)p+6k+8)/6.                  (14)

The exact E comes from the first differing gap at the start of
the third period; its first d+4 parity bits still agree.
Put h=p/4, u=3^(d+1), U=u^2, v=2^(d+4), V=2v^2.
The complete period gcd is the preceding content theorem with
level 2k. There is no prefix 3-cancellation: the previous actual
gap is g=2 whereas the last period gap is g=3. The terminal bank
of a periodic word modulo 3 is 1-2^(-g); these residues are 0
and 2 respectively. Hence the reduced denominator is exactly

    b=3^m (U-V)(U^h+V^h)/(gcd(Sigma,U-V)gcd(Xi,U^h+V^h)).

Because U>2V and the product of the residual gcds is at most
511*3^(d+1), if K=m+(d+1)(p/2+2), then

    3^(K-d-1)/1022 <= b <=2*3^K.                         (15)

Thus log_2 h_rho=K log_2 3+O(d), and the ordinary height has
the same estimate. Since E=3kp+O(p) and K=3kp/2+O(p),

    E-log_2(|A|+b)=(3-(3/2)log_2 3)kp+O(p),

which tends to infinity. This theta is irrational too. For
N=2 floor(E/2), n=N/2, (10) gives

    log_2(lambda_2/3^n)
       <=max(N-K log_2 3,K log_2 3)-n log_2 3+O(d).

The maximum is the second term for all sufficiently large k.
An exact subtraction gives

    K-n=-71p/12+3k/2+29/3+(E mod 2)/2.

Thus lambda_2<3^n for all sufficiently large k, with paid rate
approaching zero from below along these particular cuts. For both
families, the stronger full-source liminf 1-log_2 3 follows from
L3899 after irrationality has been proved.

## A defect and its first repairs

Keep d_j=8+floor(log_4 j). The initial three gap bits are 110.
For every stage k>=1 put p=4^k, T=T_(2k), and let A be bar(T)
with its first two bits swapped. Use the stage word A,A,T.
It has exactly the same gap counts, H1 and bounded source as above.

Completing at its stage beginning by A repeated gives, exactly,

    E_def=E+2d+9=((18k+217)p+18k+158)/6.                 (16)

Indeed A and T share the first two gap bits and differ at the
third; those first two whole blocks take 2d+9 shortcut steps.
There is again no prefix 3-cancellation. For stage k>=2, apply the
swap bound (6) with h=p/4 and d=k+8. The logarithm of the complete
period gcd is O(p sqrt(k)+k)=o(kp). The numerator-to-denominator real ratio
is bounded, and therefore the ordinary reduced height H obeys

    log_2 H=(2 log_2 3+o(1))kp,
    (E_def-log_2 H)/(kp) -> 3-2log_2 3 < 0.              (17)

The complete content has been removed in (17). Finite positive
excesses at small k do not contradict this eventual failure.

Three direct repairs also fail at the same asymptotic scale. After
the swapped first pair in the first or second A, complete with the
cyclically shifted CLEAN period bar(T). Alternatively complete at
the start of the final T with T repeated. The relevant triples are

    repair                         E/(kp)   log_2 H/(kp)
    clean after first swapped pair    2       (3/2)log_2 3
    clean after second swapped pair   3       (5/2)log_2 3
    clean at final T                  4       (7/2)log_2 3.

All three excess limits are negative. To justify the heights,
cyclic rotation preserves the prime-to-3 reduced period denominator:
the shift map multiplies by a power of 3 and divides by a power of
2, and its inverse gives the reverse divisibility. Formula (15)
therefore still controls its logarithm up to O(d). At the first
two cuts the actual preceding gap is 3 and the clean period's
preceding gap is 2; at the third cut these are reversed. The same
modulo-3 test proves that no prefix power of 3 cancels. Their
prefix odd counts have respective leading coefficients 1,2,3 times
kp; the clean period contributes another kp/2. Directly comparing
the next mismatching gap gives the precisions in the table.
Moving the start inside the repeated A while retaining its cyclic
period yields the same rational origin as (16), so it adds no repair.

These statements concern these four specified completions, not all
periods, all starting positions, nonperiodic rational approximants,
or the complete endpoint lattice. Irrationality of the defective
word is not decided by the present argument. Uniform arithmetic
selection for arbitrary H1 sources remains open.

## Controls, roots and integrality

Changing eta to -1 changes all banks and numerators by a sign; all
gcd and height formulas remain. The H1 families are aperiodic, so
this does not exclude signed-three cycles. At a=5, the general
completion formula and balanced content identities remain valid,
but the leading positive excesses become respectively
2-log_2 5 and 3-(3/2)log_2 5, both negative. These tests do not
assert irrationality for the five map. Small positive finite margins
in that control cannot replace the asymptotic sign.

For completeness, the paired five-map content is exactly
5^d gcd(17,D_d), now D_d=5^(d+1)-2^(d+4). In the two-block
calculation its last summand becomes
2^(s-2L) (17*2^(d-1)) 5^d (5^(d+1)+3*2^L), of exact
5-valuation d. Modulo D_d the only additional factor is 17.
Thus its height is within fixed factors of 5^m. For the clean
gap family, (5) with M_5 and the same unequal terminal gap
residues modulo 5 proves the stated control exponent.

Actual cyclic bank checks retain the roots: the ordinary-three
seed 1 has bank 2 and period OE; signed-three seed 1 has bank 0
and period O; five seed 1 has bank 4 and period OOEEE. Completing
the actual seed-seven prefix into OE returns bank 8. This is the
admissible root in Delta(s)=9(s-7)/4096, at s=7, M=1, Y=8.
An indefinitely matching cyclic completion has zero error and cannot
be used in (8) as a nonzero integer irrationality certificate.

For the whole L527 sketch, the missing statement remains: every
formal H1 source satisfying the needed growth condition has an
irrational compatible origin (or a directly sufficient all-shadow
height supplier). One actual positive integer orbit would instead
have the same fixed integer bank at every precision. These examples
prove exclusion only for their fixed complete words. A collection
of finite integer realizers is not one orbit and is not a substitute
for that missing universal statement.
