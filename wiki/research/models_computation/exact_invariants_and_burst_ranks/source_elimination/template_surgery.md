---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/template_surgery
title: Integer and rational template surgeries
desc: Negative-cycle and moving rational-center templates give native smaller sources, while exact progression certificates show the retained families already pay forward.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Integer and rational template surgeries

***

These constructions use the fixed positive original and canonical prices
of [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/word_surgery|native word surgery]]. Negative integers and rational
centers are finite algebraic templates, not substitutes for that original.
Every proposed positive source is tested for complete native integrality
and for Q<R with the original R unchanged.

## Two letters at a negative-five boundary

Let i>=3,h positive odd, and suppose a finite native 3x-1 path B
sends Z=3^i h+1 to 5. Equivalently the same word sends -Z to-5
under 3x+1. Let s=|B|,r=#O(B),K=i+r. Choose positive odd t with

    3^K t=5 mod 32,
    w=2^s t-h>8h,
    3 not dividing w(w-8h).

Set U=3^i w, U'=3^(i-2)(w-8h), R=2^i w and
Q=2^(i-2)(w-8h). The negative anchor gives

    B(U-1)=3^K t-5,
    B(U'-1)=(3^K t-45)/9.

The words B E^5 and B E^3 O^2 merge, with 0<Q<R/4. The full
guard makes their endpoint integral, hence both positive paths native.
This is genuinely a two-edit construction with boundary-5/8, outside
the single-edit negative-one argument. It does not assert that every
negative integer reaches-5 or that every positive original has this guard.

For i=3..12 and every positive odd h<4000, follow the negative
magnitude path to 5, a repeated state, or 1000 steps. Exactly6568
templates reach5 and 13432 enter another cycle; none reaches the cap.
All6568 produce the stated literal source, but every complete
admissible t progression is already forward-paid.

Here is the whole-progression certificate. At a negative prefix j<s
let its positive magnitude be z_j, its odd count r_j, b=v2(z_j)
and z_o=z_j/2^b. If s-j>b, the actual positive odd part is
3^(i+r_j)2^(s-j-b)t-z_o. Put
u=min(i+r_j,v3(z_o-1)), with u=i+r_j if z_o=1.
The shifted odd part has at least u factors of three, so rho is at
most its value times(2/3)^u. After subtraction from R and
multiplication by 3^u, the certificate is C t+D>0, where

    C=3^u 2^(i+s)-2^u 3^(i+r_j)2^(s-j-b),
    D=2^u(z_o-1)-3^u 2^i h.

C>=0 and C t_min+D>0 certify every larger admissible t. This
handles6565 templates. For the remaining three, the final five-even
guard gives rho(B(U-1))<=(3^K t+27)/32; its direct strict linear
comparison with R handles them. The evidence reconstructs a certificate
for every successful input. No conclusion extends to untested h or B.

For example i=3,h=1,B=EEOE,s=4,r=1,t=53 gives
w=847,R=6776,Q=1678 and meeting 134. Its certificate at clock 0
is168t-12>0, so it cannot supply new coverage of an unpaid original.

## Deleting the whole negative cycle

Let B now take -(3^(i+2)h+1) to-5 under 3x+1, with length s
and r odds. For a positive unit t with the required3-free guards set

    w=2^(s+3)t-9h>h,
    U=3^i w, U'=3^(i+2)(2^s t-h).

Then actual B OOE and incoming B merge. The complete incoming
height is i+2 and Q=2^(i-1)(w+h)<R. This changes clocks and
reserve together. For i=2..12 and positive odd h<4000,7209
templates reach5 and 14791 enter another cycle, with no cap reached.
Every successful template has a uniform earlier forward certificate
over its complete admissible t progression. The certificate has the
same form as above, with s replaced by s+3 in the slope and 9h
in the original constant. It decides these tested families, not the
entire negative-five class.

## Moving rational centers

Let C=O^p E^(L-p),p<L,d=3^p-2^L>0 and c=3^p-2^p.
Its formal negative fixed point is-c/d. Track a negative rational
state through its numerator z, with E:z/2 and O:(3z-d)/2.
Suppose a finite word B takes3^(i+p)H+d to c, length s,
odd count r. Choose T=H*2^(-s) mod d and put

    w=(2^(s+L)T-3^p H)/d,
    v=(2^s T-H)/d,
    U=3^i w, U'=3^(i+p)v.

Require positive odd 3-free w,v. If D_B is the shifted physical
carry, the anchor identity is

    dD_B+c2^s=3^(i+p+r)H.

It gives equality between actual B C from U-1 and incoming B
from U'-1. Their exact ranks are R=2^i w and Q=2^(i+p)v,
and Q<R exactly when

    T>(3^p-2^p)H/[2^s(2^L-2^p)].

The tested centers (p,L,d,c) are(3,4,11,19),
(7,11,139,2059) and(12,19,7153,527345), with i=2..10
and positive odd H<1000. Respectively609,27,5 templates reach
their center; none reaches the 2000-clock cap. All641 successful
families already pay forward over their entire admissible T progression.

At a prefix numerator z_j, let b=v2(z_j),z_o=z_j/2^b and
u=min(i+r_j,v3(abs(z_o-d))), taking u=i+r_j if z_o=d.
For s+L-j>b, define

    C0=3^u 2^(i+s+L)-2^u 3^(i+r_j)2^(s+L-j-b),
    D0=2^u(z_o-d)-3^u 2^(i+p)H.

The inequalities C0>=0 and C0 T_min+D0>0 imply rho<R at
that actual prefix for every larger admissible T. This follows by
the same lower ternary-valuation bound as the integer case; extra
valuation only reduces kappa. Every successful family has such a
certificate, reconstructed by the exact finite input enumeration.

## A local unequal-clock repair and its limit

After a common prefix A of length j, r odds and offset D_A,
the replacement actual A EE by incoming A O has

    c=(5D_A+2^(j+1))/3^(i+r),
    v=(w-c)/2, Q=2^(i-1)v.

Integral c and positive odd 3-free v give a native literal merger.
In the structured family A=E^a O E^2, a>=1,
c=(7*2^a-5)/3^i. Put delta=(2^a-3)/2^(a+3)<1/8 and
alpha=3^(i+1)/2^(a+3). The exact relation is
c*alpha=5*delta+2<21/8. Hence for integral c>=1 and i>=2,
the state n=A(U-1) satisfies

    n+1=alpha*w+delta+1 < (21w+9)/8 <= 4w <= R.

Thus its forward canonical rank is already smaller than R. The
i=2,a=1,w=83 fixture has R=332,Q=82 and meeting 35, with
actual state 280<R at clock 3. This rules out additional coverage
from this positive-c structured family; it does not exclude all
unequal-clock replacements.

The selection failure is common to these template-first constructions:
they first choose a negative/rational path and then build a positive
guarded family. That does not select a new payment for a preassigned
unpaid original. [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/word_surgery|Actual block deletion and unrestricted bounded inverse words]] keep that original fixed and have different
success and failure sets. All finite inputs, certificates and changed-map
controls are rerunnable from the
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/word_surgery/_index|shared exact evidence]].
