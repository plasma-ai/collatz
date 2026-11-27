---
name: theory/g0_cycles/shifted_gcd/L2777_two_run_return_exclusion/_proof
title: "Qualified exclusion of all two-run closing words"
desc: "Whole-divisor cancellation, ordinary phase floors, a qualified infinite tail and a complete finite base."
tags: []
sources: []
created: 2026-10-28T03:26:10Z
updated: 2026-10-28T03:33:19Z
---

# Qualified exclusion of all two-run closing words

***

## Statement and scope

Let R_t(u)=3^t*u/2^(t+8)+1/8, t>=11, with the full ordinary cylinders of
L2759. No positive ordinary integral closing word has at most two maximal
constant runs when read cyclically. In the mixed case this means every

    R_a^h R_b^k, a in {11,12,13}, b>=14, h,k>=1,

is excluded, at every run length and every expanding letter b. Rotation of
the starting phase is allowed. A word with more switches is outside the
statement. This closes an unbounded subfamily of L2761, not L2761 itself
and not the global shifted-gcd bound.

All-contracting words decrease each ordinary u>=1 and all-expanding words
increase every positive u, so only the displayed mixed case needs work.

## 1. Closing-divisor cancellation

Put p=3^a, q=2^(a+8), P=3^b, Q=2^(b+8),

    X=q^h-p^h>0, Y=P^k-Q^k>0,
    D=q^h Q^k-p^h P^k>0,
    C=3^(b-a)-2^(b-a)>0.

The composite return has multiplier p^h P^k/(q^h Q^k) and fixed point N/D.
Summing each run's geometric series gives the exact integer numerator

    8N = q P^k X/(q-p) + Q q^h (Q^k-P^k)/(Q-P).

Reducing after multiplication by the two displayed constant denominators,

    8(q-p)(Q-P)N
       = P^k (Qp-qP)X modulo D.                         (1)

Here Qp-qP=-2^(a+8)*3^a*C, and D is prime to six. Consequently if D|N,
then D|C X. Also D=X Q^k-p^h Y, so D|C Y. These are necessary consequences
of the **whole closing equation**, not assumed divisibility of individual
summands. More generally, if g0=gcd(D,N), then

    g0/gcd(g0,C) divides both X and Y.                  (2)

For a=13,b=14, C=1. This special case gives D|X and D|Y directly.

## 2. The ordinary phase supplies the parameter bounds

Let

    A=3^a/2^(a+8)<1, B=3^b/2^(b+8)>1,
    c_a=1/[8(1-A)], c_b=1/[8(1-B)],
    lambda=A^h B^k=e^(-delta),
    T=ah+bk, E=(a+8)h+(b+8)k, delta=E ln2-T ln3>0.

The fixed centers obey 0<c_a<1 and -1<c_b<0 for every allowed a,b.
The value w at the end of the contracting run, immediately before R_b, is

    w=c_a+(c_a-c_b)(lambda-A^h)/(1-lambda)
      <1+2/(exp(delta)-1)<1+2/delta.                   (3)

If the cycle is ordinary, L2760's exact adjacent rows give v2(w)=b+5.
In particular w>=2^(b+5), and therefore

    delta < 2/(2^(b+5)-1) < 1/8.                      (4)

This is the indispensable ordinary-integrality input. A rational or 2-adic
closing sequence has the same valuation but does not satisfy this real floor.

Write A_a=(a+8)ln2-a ln3 and B_b=b ln3-(b+8)ln2. The elementary inequality
ln x>2(x-1)/(x+1) for x>1 gives

    A_a>=A_13 > 2(2^21-3^13)/(2^21+3^13)>1/4.

Since ln(3/2)<1/2, B_b<b/2. Now h A_a=k B_b+delta and (4) imply

    h<2bk+1/2, hence h<=2bk and T<=27bk.               (5)

## 3. The single qualified infinite-range input

L328 gives, for every integer T>=1 and every integer E,

    |E-T log2(3)|>1/(360 T^(133/10)).

Its source is Rhin's published Proposition (7), p. 160, retained as
`library/rhin_1987_pade_effective_measures/proposition.md` and transcribed in
the same folder. The source's proof is not re-derived here; this is precisely
the same published-source qualification as L2733 and L2762. The normalization
to L328 is the named consumed interface, not a new claim of source verification.
Using ln2>9/13, the needed consequence is

    delta>1/(520 T^(133/10)).                          (6)

No other infinite-range Diophantine input is used.

## 4. Two expanding returns or more: bk<1024

Assume k>=2 and put n=bk. From (1), ordinary closure gives

    D/(q^h Q^k) <= C X/(q^h Q^k) < C/Q^k
      < 2^(8b/5-(b+8)k) <= 2^(-n/5-8k),

using 3^5<2^8 and 8b/5<=4n/5. The last bound is less than one half, so
-ln(1-x)<2x yields

    delta < 2^(-n/5-15).

Combining with (5)-(6) requires

    2^(n/5+15)<520(27n)^(133/10).                     (7)

But the exact integer comparisons

    2^(10*1024+750)>520^50*(27*1024)^665,
    1025^665<2^10*1024^665

contradict (7) at n=1024 and prove the contradiction persists for every
larger integer n: the polynomial step ratio decreases with n. Thus n<1024.

## 5. One expanding return: b<256

Now k=1. It suffices to treat b>=25 in the infinite tail. The elementary
bounds ln2<7/10 and ln(3/2)>2/5 imply

    A_a<=A_11<6/5, B_b>(2b-28)/5,
    h>(b-14)/3.

The second divisibility D|C Y from (1) gives

    D/(q^h Q) < C/3^(ah)
      < 3^((121-8b)/3) <= 3^(-b),

where a>=11 and b>=25 are used. It follows that

    delta<2*3^(-b)<2^(1-b).

Together with (5)-(6), this requires 2^(b-1)<520(27b)^(133/10).
The exact comparisons

    2^(10*256-10)>520^10*(27*256)^133,
    257^133<2^10*256^133

exclude every b>=256, again by the decreasing polynomial step ratio.
The remaining values b<25 are already included in the finite base.

## 6. Complete finite base, by two exact routes

The remaining parameters are

    a=11,12,13;
    k=1: 14<=b<=255;
    k>=2: b>=14 and bk<=1023.

For fixed a,b,k, let h0 be the least positive h with D>0. Increasing h
by one increases delta by A_a>1/4, whereas an ordinary cycle needs delta<1/8.
Only h=h0 can therefore survive. The bound h<=2bk supplies a finite exact
search interval for h0.

`evidence/util/two_run_checks.py` under the research owner checks all 9705 resulting triples. First it finds h0 by
integer comparisons q^h Q^k>p^h P^k. It composes the two integer geometric
numerators, evaluates w exactly, and finds w<2^(b+5) in every case.

The second route uses 40 positive terms of

    ln((1+z)/(1-z))=2 sum_(j>=0) z^(2j+1)/(2j+1),

with rational tail bound 2*z^81/[81(1-z^2)], at z=1/3 and z=1/2.
The interval for k B_b/A_a has a unique floor, independently giving the
same h0. Its lower bound for delta is greater than 2/(2^(b+5)-1) in every
case, contradicting (4). The smallest ratio of these bounds exceeds 256.
Both methods' closest case is (a,b,h,k)=(13,14,23,48).
The greatest checked h0 is 1472 and the greatest T is 20158.

All inequality checks use integers or rational arithmetic and remain active
under Python -O. The finite base is unconditional. The conclusion at all
parameters retains the source qualification of section 3.

## 7. Why this is not an arbitrary-switch proof

There is also an elementary restriction in the adjacent-letter case
a=13,b=14 that uses no Rhin input. Here C=1, so D|N forces D|X.
Write A=3^13/2^21 and B=3^14/2^22. Exact arithmetic gives
AB^2<1<AB^3. If k>=3h the total multiplier is greater than one, so
positive closing forces k<3h. If k<=2h, formula (3) gives

    w <= c_a+(c_a-c_b)*AB^2/(1-AB^2) < 2^19.

The final inequality is a single rational comparison. It contradicts
the ordinary floor before R_14; hence 2h<k<3h.
If g=gcd(h,k)>=2, write h=gr,k=gs. Positivity gives
2^(21r+22s)>3^(13r+14s), and factorization yields

    D >= 2^((21r+22s)(g-1)) > 2^(21h) > X,

where s>2r and g>=2 give the strict middle inequality. If h is even,
both E=21h+22k and T=13h+14k are even. Difference of squares gives
D>2^(E/2)>2^(21h)>X, again using k>2h. Both cases contradict D|X.
Thus any ordinary candidate in this adjacent-letter subclass would need
gcd(h,k)=1 and h odd. The qualified tail excludes those remaining
candidates as well. These elementary restrictions do not control
arbitrary switching.

The two-run cancellation (1) is load-bearing. For more switches it becomes
a boundary sum, and a common divisor can cancel across that sum without
dividing each run gap. The primitive return word

    (13,13,13,14,13,14,14,14,14,14,14)

has T=150, E=238, D>0, and gcd(D,N)=5. Its contracting run gaps have
residues 1 and 4 modulo five. Thus extending (2) to termwise common-factor
divisibility for all runs is false, even for a primitive positive closing
word. This is a genuine positive rational literal-unit cycle control:
`evidence/util/run_gap_control_checks.py` under the research owner replays its 300 distinct physical phases with exact
valuations, common reduced denominator

    q=14344656231893821894224718546806596954079574765836353143043429004281339,

shifted gcd G=6, and minimum greater than one. It satisfies the shifted-gcd bound.
It is not an ordinary countercycle and does not refute an as-yet-unproved
integer-specific way to control the full boundary sum.

The remaining input is a uniform restriction on cancellation among arbitrarily
many run boundaries, or a different argument using their single shared
ordinary cyclic sequence. This proof does not supply that restriction.
