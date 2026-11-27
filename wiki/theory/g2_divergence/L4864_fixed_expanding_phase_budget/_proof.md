---
name: theory/g2_divergence/L4864_fixed_expanding_phase_budget/_proof
title: "An original-source budget for finitely many expanding phases — proof"
desc: "Complete argument, hypotheses and limitations."
tags: []
sources: []
created: 2026-10-27T17:10:00Z
updated: 2026-10-27T17:10:00Z
---

# An original-source budget for finitely many expanding phases — proof

***

## Imported input and standing

The proof is conditional on the published
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].
For fixed independent rational forms at each of infinity, two and three,
it confines integer vectors with product of form norms at most a negative
power of their maximum real coordinate to finitely many proper rational
subspaces. Primitivity is not required. This classical theorem is imported;
the application, its integer vectors and its exceptional-plane argument are
derived below. No effective threshold or new verification standing for that
source is asserted.

## Fixed expanding phases

Fix m positive rational numbers c_1,...,c_m and a positive integer Q.
Starting from one positive ordinary n=x_0, suppose x_j belongs to (1/Q)Z
and satisfies

    x_j+c_j = (3^p_j/2^a_j)(x_(j-1)+c_j),
    0<=p_j<=a_j,  3^p_j>2^a_j,  1<=j<=m.                (P3)

The multipliers are allowed to vary; the c_j, Q, and number m are fixed.
Identity phases may be omitted. For every epsilon>0 there is a constant
C depending only on these fixed data and epsilon such that

    A=sum a_j <= (1+epsilon)log2(n+1)+C.                 (P4)

Here -c_j is the negative affine fixed point of a phase. A fixed expanding
Collatz word repeated any number of times is an instance of (P3), with
a_j=k_j |W_j|, p_j=k_j s(W_j). In particular the number of complete odd
runs in one phase may tend to infinity. The theorem also allows several
different multipliers with one fixed negative center after merging.

## Ordinary lattice and height bounds

Choose a fixed positive integer K clearing Q and all denominators of c_j.
The positive integer K(x_(j-1)+c_j) is divisible by 2^a_j, by (P3) and
ordinary endpoint integrality. Thus

    2^a_j <= K(x_(j-1)+c_j),
    x_j+c_j <= K^(log2(3/2))
                    (x_(j-1)+c_j)^(log2 3).            (P5)

The second estimate uses p_j<=a_j. For fixed m this bounds every a_j,p_j
by O(log(n+1)), and all coordinates used below by a fixed power of n+1.
It also proves that bounded n admits only finitely many exponent tuples.
Every phase expands a positive state, so x_j>=n. This excludes hiding an
unbounded repeat at an ordinary positive fixed point.

## Whole-prefix vector and form product

Write A_j=sum_(i<=j) a_i, P=sum p_i, B_j=sum_(i>j) p_i, and set

    X=K 3^P(n+c_1),
    U_j=K(c_(j+1)-c_j) 2^A_j 3^B_j,  1<=j<m.

These are integers, and their complete sum is

    S=X+sum U_j = K 2^A_m (x_m+c_m)>0.                  (P6)

The intermediate sums retain the actual path:

    S_j=X+sum_(h<=j) U_h
       =K 2^A_j 3^B_j (x_j+c_(j+1)),
    2^A_(j+1) divides S_j,  1<=j<m.                   (P7)

The last divisibility uses the next actual phase and the same lattice K.
The offsets U_j may have either sign. Their signs are not discarded, and
positivity is required of the complete sum rather than of every coordinate.

First suppose adjacent centers differ. At infinity and at three use the
coordinate forms on (X,U_1,...,U_(m-1)). At two replace the X form by
the sum S and retain the other coordinate forms. All three systems are
independent. Directly cancelling the powers of two and three gives

    product of the absolute values <= C_0(n+c_1) 2^(-A_m),              (P8)

where C_0 is fixed. Indeed each U_j's archimedean factor 2^A_j is
cancelled by its binary coordinate norm; its ternary power is cancelled
by its ternary norm. The X coordinate leaves at most K(n+c_1), and
the sum form contributes at most 2^(-A_m). Fixed coefficient valuations
enter only C_0. This calculation works for signed offsets.

If (P4) failed, choose tuples with A-(1+epsilon)log2(n+1) tending
to infinity. Bounded n has only finitely many tuples by (P5), so n tends
to infinity along a subsequence. The product in (P8) is then at most
(n+1)^(-epsilon/2). If the maximum coordinate is at most (n+1)^K_0
for a fixed K_0>0, this is at most that height to the power
-epsilon/(2K_0). Thus, after the reduction below, the imported theorem
places an infinite subsequence in one fixed proper rational hyperplane.

## Removing bounded phases and zero offsets

Before making that application, refine a hypothetical violating subsequence
so every a_j is either fixed or tends to infinity. Fixed a_j has only finitely
many p_j; refine again to fix p_j. A bounded phase is then a fixed positive
affine map F(x)=u x+v with u>0,v>=0. Move such maps outside the variable
composition. Conjugation replaces a variable map with center c by

    F^(-1) [(3^p/2^a)(F(x)+c)-c]
      = (3^p/2^a)(x+c')-c',  c'=(v+c)/u>0.             (P9)

Thus centers and denominators are changed only by fixed rational constants;
the transformed intermediate points still lie in one fixed ordinary rational
lattice. The variable multipliers, lengths and positivity are unchanged.
The removed total length is constant on the subsequence, so a proportional
violation persists with, for example, epsilon/2. There are still at most m
variable phases, all now having lengths tending to infinity.
If none remains, the total length is fixed and cannot give the hypothetical
unbounded excess. This disposes of that case directly.

Merge adjacent equal centers by adding their binary and ternary exponents.
Equation (P3), p<=a and strict expansion survive this merge. The result has
nonzero fixed offsets. If only one phase remains, binary divisibility in
(P5) proves A<=log2(n+1)+O(1) directly. Otherwise use the vector above.
This procedure avoids assuming that a grouped signed offset is nonzero.
The explicit positive-center example 2,3,15/8 with an internal multiplier
9/8 gives a zero grouped coefficient 9*1+8*(-9/8)=0; dropping or merging
that case is necessary. It is not an exception to the theorem.

## Excluding the exceptional hyperplanes

Write a fixed proper hyperplane as

    b_X X+sum b_j U_j=0,

with integer coefficients. Reduce modulo 2^A_2 and use (P7). All U_j
with j>=2 vanish at that precision; X+U_1 does too. Consequently
(b_1-b_X)U_1 is divisible by 2^A_2. But

    v2(U_1)=A_1+v2(K(c_2-c_1)),

and a_2=A_2-A_1 tends to infinity, while the coefficients are fixed.
Therefore b_1=b_X. Combine this first prefix and repeat at the next
precision. At the last coordinate use the final sum (P6). This forces every
b_j=b_X. The hyperplane becomes b_X S=0, impossible unless every
coefficient is zero. This is not a proper hyperplane.

No unbounded-original violating subsequence exists. Bounded originals admit
only finitely many exponent tuples by (P5), so their excesses are absorbed
in C. This proves (P4) at the stated conditional standing. The argument is
not effective because the imported theorem supplies no effective constants.

## Fixed connecting words

The same conclusion covers a fixed finite list of expanding words with
arbitrary repeat counts, separated by fixed Collatz words. A fixed connecting
word is F(x)=u x+v, u>0,v>=0. Pull it outside the variable composition
using (P9). All transformed expanding maps have positive rational centers
and their intermediate states have a fixed common denominator. The theorem
therefore applies at the original n, not at the value after a connecting word.
The fixed connectors contribute only O(1) to total time and odd count.

## Effective fixed-period estimate

Let a fixed input word W have length L, weight s, and branch

    F_W(x)=(3^s x+C)/2^L,  lambda=3^s/2^L>1.

Put D=3^s-2^L>0. If one actual positive integer x follows W^k, then

    z=Dx+C>0,  2^(Lk) divides z,
    D F_W^k(x)+C=lambda^k z.                             (P1)

The divisibility follows by clearing the displayed affine identity and
using that 3 is a binary unit. Consequently 2^(Lk)<=z. Since s<=L and
3^5<2^8,

    D F_W^k(x)<z^(8/5).                                 (P2)

For a fixed original prefix x=A n+B, this gives a computable constant times
(n+1)^(8/5), uniformly in k. If 3s<=2L, the sharper 3^17<2^27 gives
the exponent 18/17 instead. This condition holds for every U_q and for C.
A contracting fixed word instead bounds all its iterates by the larger of
its starting point and its positive affine fixed point.

A complete common odd run from a positive value y has length at most
log2(y+1), and its endpoint plus one is at most (y+1)^(log2 3).
For the later-price applications in L4865, an ensuing full-valuation center from X=3^bY-1 has
a=b+v2(Y)-1; from X=3^bY+2 its exit has a<=b+v2(Y)/2.
Combining these facts with (P2) proves effective sublinear original-price
bounds for several growing-repeat families. For example a fixed U_q period,
fixed connecting words, an unrestricted common run, and a full-valuation
exit have sufficient exponent

    (18/17)(27/17)(10/17)=4860/4913<1.

Two such periodic phases followed by a common run and a half-valuation exit
have sufficient exponent 43740/83521<1. Constants depend on the fixed words
and fixed original prefix. This elementary proof is effective and does not use the imported theorem. It does not by itself control arbitrary changes of the return word,
or remove all parameter dependence. The fixed-phase argument above removes several of these parameter restrictions, at the cost of ineffective constants.

## Exact complete-return arithmetic

The words supplied by
[[theory/g2_divergence/L4860_half_source_return_mergers/_index|L4860 as comparison examples]]
are E=000111110, C=110 and F=0101000, with U_q=EC^qF.
Direct affine multiplication, checked here with exact arithmetic, gives

    s_q=7+2q, L_q=16+3q, lambda_q=3^s_q/2^L_q,
    U_q(x)=lambda_q(x+472/27)-31/128,
    C(U_q)=472*3^(s_q-3)-31*2^(L_q-7).

For actual positive endpoints x,x', this yields

    2^(3q+9)(128x'+31)=3^(2q+4)(27x+472),
    v2(27x+472)=3q+9, v3(128x'+31)=2q+4,
    128(27x+472)-27(128x+31)=59579.

The valuation equalities follow because the first bracket is odd and the
second is prime to three. The common affine formula follows either by
composing E,C^q,F, or by induction using C(x)+5=9(x+5)/8.
For q>=29 its negative fixed point has positive magnitude

    c_q=472/27+(472/27-31/128)/(lambda_q-1).

Changing q changes this center. Unboundedly many changes are outside the
fixed-dimension theorem. For q<=28 the maps contract toward the positive
fixed point (lambda_q*472/27-31/128)/(1-lambda_q). This increases with
lambda_q, and lambda_q increases with q; its maximum is at q=28 and is

    19701617576159273750571989663320 /
      123089326797391906610753508949 < 161.

Thus any composition using only q<=28 has endpoints bounded by the larger
of its initial endpoint and 161. No conclusion about the expanding returns
or the occurrence of return words follows from this observation.

## Integrality and controls

The binary divisibility of a positive integer K(x+c), the fixed lattice,
and the fixed number of coordinates are essential. A formal parity tape
or a 2-adic source does not pay this real size bound.

For the 3x-1 control, the word 110 has affine numerator 9x-5 and
denominator 8. It repeats on the positive cycle 5,7,10. Its putative
positive fixed-point numerator (9-8)*5-5 equals zero, so the argument
2^(3k)<=z fails exactly there. The form-product calculation also has an
analogue for 5x+1. That analogue is not a convergence assertion and its
anchor-height exponent is not the ternary sublinear exponent. Neither
control is excluded by this theorem.
