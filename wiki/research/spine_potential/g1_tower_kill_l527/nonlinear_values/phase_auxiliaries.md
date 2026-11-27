---
name: research/spine_potential/g1_tower_kill_l527/nonlinear_values/phase_auxiliaries
title: Complementary phases, unbalanced q-Pade, and evaluation quotients
desc: |
  A precise content obstruction to shared phase elimination, an explicit
  unsigned theta value theorem, failed signed and full-K extensions, and
  exact finite gains from reducing the integer evaluation image directly.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# Complementary phases, unbalanced q-Pade, and evaluation quotients

The
[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/_index|whole-target argument]]
still needs cofinal nonzero certificates with a growing primitive bound.
The following constructions keep that requirement explicit. Their mathematical
standing is author-recorded. No result here solves the strict calibration or
the arbitrary-H1 supplier.

## Shared sum and product

Let f=K and let g be its complementary ramp: both initial depths are 2,
and the subsequent increments are respectively 1+tau(j) and 2-tau(j).
Their exponent sequences differ by at most one. The sum U=f+g cancels the
signed phases, while V=fg gives the exact identity

    f^2-Uf+V=0.

In the four-phase notation this sum is explicitly

    U=2Q_5+4q^2 Q_11+4q^5(1+q)Q_17+8q^10(1+q)Q_23.

One can seek a shared polynomial A with AU=B_U+O(q^(M+1)) and
AV=B_V+O(q^(M+1)), where all polynomial degrees are at most L. Then

    A*f^2-B_U*f+B_V = f*(AU-B_U)-(AV-B_V).

This is a genuine quadratic auxiliary. Imposing A(2/3)=0 leaves the linear
evaluation pair a=-3^L B_U(2/3), b=-3^L B_V(2/3).

**Exact failure.**
[[theory/g1_tower/L3481_complement_phase_precision/_index|L3481]]
proves sigma_D(m)=E_m on every nondecreasing gap ramp and proves that the
displayed pair is divisible by 2^(T-1), where T=M+1+E_(M-L).
Consequently its primitive same-sign statistic is at most 2 for every L,M.
The common evaluated content removes the advertised precision. This is an
all-order obstruction to this construction using this bound, not to other
nonlinear auxiliaries or to a separately proved excess valuation.

The exact first tests used (L,M)=(40,57),(80,115),(120,173). Each gives nonzero
pairs as well as pairs whose two evaluations vanish. Six nonzero examples are
retained in the [evidence](evidence/_index.md). The underlying phase identity
also holds on the length-2^h normalized blocks for h=3,4,5; it supplies no
global phase identity for arbitrary shifted tails or arbitrary H1 words.

**Repair.** Remove the evaluation-section condition and seek auxiliaries whose
entire evaluated polynomial has no negative integer root. Unbalanced q-Pade
provides an explicit useful construction for one unsigned state, but the
signed and full-value extensions below have different costs.

## A positive unsigned result

Write F(X,Y)=sum X^(n^2)Y^n. For r>=m define

    a_j(X)=(-1)^j X^((2r+1)j) [m choose j]_(X^2),
    A=sum_(j=0)^m a_j(X)Y^j,
    B=[AF]_(Y-degree<=r).

The product identity

    sum_j a_j(X)X^(j^2)t^j=product_(i=1)^m(1-X^(2(r+i))t)

annihilates the coefficients r<n<=r+m. After X=q^12,Y=16q^e, every
denominator is cleared by 3^L, with

    L=12(r^2+m^2+m)+er,
    T=12((r+1)^2+(2r+1)m)+(e+4)(r+m+1).

The residual at q=2/3 has exact dyadic order T. At the real value q=2/3,
A tends to 1 and B to the positive real series along r=3k,m=2k. Thus their
cleared evaluations give a nonzero certificate against any fixed nonpositive
rational 2-adic value. The leading surplus is positive because 2^21>3^13.
This proves
[[theory/g1_tower/L3482_unsigned_theta_value/_index|L3482's negative-rational exclusion for each Q_e]].
The multiplier-five comparison is negative, and the negative-offset identity
would require the opposite value sign. No cycle is discarded.

This theorem is a tool for a component, not a value theorem for K. The latter
uses four Q_e and two signed states with rational coefficients. A directional
value exclusion is not closed under addition: for irrational alpha in Q_2,
both alpha and -1-alpha are nonrational, while their sum is -1. A simultaneous
construction controlling the actual combination remains necessary.

## Signed extension and its exact loss

For Psi(X,Y)=sum (-1)^tau(n)X^(n^2)Y^n, solve instead the exact polynomial
window

    [A Psi]_n=0,       r<n<=r+m,
    A=sum_(j=0)^m a_j(X)Y^j,
    B=[A Psi]_(Y-degree<=r).

The retained coefficient vectors are obtained by polynomial elimination and
division by their common polynomial content. Specialization and the greatest
common divisor of the cleared integer evaluations remove all available
integer coefficient content. The following table uses e=5. The displayed
precision is the exact 2-adic residual order, checked by a bounded-tail modular
calculation, not just the first formal degree. The floor is for a hypothetical
negative integer value -N, N>=1.

| r | m | q-degree L | exact order T | log2 primitive floor for N |
|---|---|---|---|---|
|3|2|195|414|106.27|
|6|4|846|1311|-30.87|
|13|8|4517|5142|-2009.43|
|15|8|4023|6264|-113.29|
|31|16|21095|24816|-8615.69|

All listed pairs have the needed same sign. Nonvanishing is not the failure
in these tests. The primitive degree and height cost is. Alignment with a
binary block improves some degrees, but does not make the last two examples
useful. These finite examples do not prove failure for every sequence of
windows or every signed auxiliary.

## A quadratic construction for the whole calibration

To avoid assuming any value of an unrelated shifted state, introduce
F(q,Y)=sum q^S_j Y^j, so F(q,2)=K(q). Choose

    P(q,Y,z)=A_1(q,Y)z+A_2(q,Y)z^2,
    deg_Y A_i<=m,
    [P(q,Y,F)]_n=0 for r<n<=r+2m+1,
    B=[P(q,Y,F)]_(Y-degree<=r).

The coefficient equations are over Z[q]. At Y=2, clear every q denominator
and every integer coefficient content. The resulting polynomial at -N is
tested exactly for positive integer roots in N, by its discriminant and
divisibility. Each retained example passes that test. If C_N is nonzero and
its residual has order T, then, for N>=1,

    N >= (2^T G_odd/sum_i |c_i|)^(1/2),

where c_i are all three coefficients of C_N. This follows from
|C_N|<=N^2 sum_i|c_i| and the coprime divisors 2^T and G_odd.

| r | m | q-degree | exact residual order | log2 primitive floor for N |
|---|---|---|---|---|
|2|1|17|31|1.57|
|3|2|48|62|-7.94|
|5|3|123|110|-44.28|
|6|4|222|156|-98.52|

This directly tests growing degree-two auxiliaries for K, rather than
inferring a conclusion from its individual phase states. The tested family
loses to coefficient degree after the smallest example. The data do not rule
out other weights, degrees, windows, or a construction using the actual orbit.

## Reduce the evaluation image directly

The finite orbit theorem constrains the certificate through its evaluated
coefficients. For the quadratic section A_2(2/3)=0, let Gamma_(L,M) be the
integer image of the full coefficient kernel under

    (A_1,A_2) -> (3^L A_1(2/3), 3^L [A_1 f+A_2 f^2]_(<=L)(2/3)).

Large coefficients in a preimage need not make its evaluation pair large.
Taking integer combinations in this two-dimensional image gives the following
exact witnesses. The floor uses the original finite orbit order
T=M+1+sigma_2(M-L), together with all evaluated coefficient content.

| tape | L | M | log2 primitive floor for N |
|---|---|---|---|
|strict Thue-Morse|60|175|87.58|
|strict Thue-Morse|90|262|131.38|
|strict Thue-Morse|120|349|174.78|
|shallow-burst H1 control|20|57|32.67|
|shallow-burst H1 control|40|113|60.49|
|shallow-burst H1 control|60|169|93.42|

The shallow-burst tape is the concatenation of
1^(4s)0(10)^(3s-ceil(sqrt(s))), s>=1. No integer realization of this formal
tape is asserted. It has shallow non-pd bursts and is not a subexponential
coefficient calibration. The retained evidence contains the full coefficient
preimage of each displayed pair, so its order and nonvanishing can be checked
without trusting the lattice search.

One must retain the full evaluation index. At (L,M)=(20,57) on this tape,
the section kernel has rank four and is saturated, but

    [Z^2 : Gamma_(20,57)] = 5*2^75.

The exact coefficient matrix rank, Smith form of the four kernel vectors, and
greatest common divisor of the evaluation minors verify this value. Thus a
power-of-two-only assertion for arbitrary H1 evaluation images is false.

**Live gap.** Prove cofinal growth of a same-sign primitive pair in these
evaluation images, retaining odd index and dyadic content, or construct
another family with no common positive integer root in N. The construction
of Gamma uses any actual word prefix and therefore needs no automatic-block
transfer. No bound on its persistent long direction is proved here; a fixed
integer bank could force precisely such a direction. The finite gains select
this arithmetic image as a place to attack, not as an established supplier.

For the calibration N=8M_bank-1 is still the single fixed original bank
parameter. It is never replaced by a least finite residue, a new tail value,
or a real series value. The arbitrary-H1 part of the whole-target argument
remains open. Delta(s)=9(s-7)/4096 and its admissible root 7 are unchanged.
