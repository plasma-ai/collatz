---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_cores
title: Complete reset cores and their primitive price
desc: "Complete interval cofactors, two exact prefix collapses, growing arrowhead content and genuinely coupled crossing tests."
tags: []
sources: []
created: 2026-10-29T07:08:33Z
updated: 2026-10-29T07:08:33Z
---

# Complete reset cores and their primitive price

The target is [[theory/spine_potential/L527_g1_tower_kill/_index|L527]], with
checkpoint depths tending to infinity along present-dominated times.
The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/current_value|current-value determinant calculation]] identifies the
literal valuation and primitive-price requirements. The calculations here
retain complete reset intervals, determine two exact prefix collapses,
and isolate the remaining content in growing or coupled repairs.

## Complete original-source pencil

For the complete even-letter source F=sum c_k z^k, put

    q=2/3, y_k=c_k q^k, S_k=sum_(l<=k)y_l,
    M_k(X)=3^k(X+S_k).

At the SAME original integer C=x0+1, these are the original-prefix
numerators, not independently chosen banks. If I and J are increasing
n-tuples, the complete affine pencil is

    D_(I,J)(X)=det(M_(I_i+J_j)(X)).

Its X-part has rank one. After its entire coefficient gcd is divided,
write the primitive pencil as p(X)=A X+B and set

    e=v2(p(C)), G=e-log2(|A|+|B|),

whenever p(C) is nonzero. Integer size gives G<=log2(C+1). The literal
matching formula in current_value.md supplies a lower bound for e;
complete-word source residues can give its exact value. Both are distinct
from a claim that p(C) is nonzero. The whole actual-H1 assertion that these
or another paid original family supply unbounded gain is target-equivalent
by the integer consumer and converse vacuity. The particular sparse
subfamilies tested below have no claimed necessity, equivalence or K status.

The missing estimate is a joint signed norm/content bound. Formal rank,
integer saturation and cofinal nonvanishing are distinct requirements.

## Exact interval reduction and forced-row elimination

Factor 3^I_i from each row and 3^J_j from each column. Starting with the
last column and moving left, subtract the previous original column. Then

    D_(I,J)(X)=3^(sum I+sum J) det[ H | V ],
    H_i=X+S_(I_i+J_0),
    V_(i,j)=S_(I_i+J_j)-S_(I_i+J_(j-1)), 1<=j<n.

Thus every entry of V is the sum of ALL deposits in its literal interval.
There is no approximation or deletion of shallow resets. Put

    u_i=(-1)^i det(V with row i deleted).

Expansion at H proves

    det[H|V]=(sum u_i)X+sum u_i S_(I_i+J_0), u^t V=0.       (R1)

If one column of V has exactly one nonzero entry, in row r, expansion
there extracts that entry, with its determinant sign, and deletes row r
and that column. In particular u_r=0, also directly from u^t V=0. Repeating
this operation is exact. All extracted factors must be kept until the
FULL affine coefficient gcd is divided. Pinning the original row I_0=0
does not imply u_0!=0. A later prefix still contains the same source C,
so deleting that row is not a change of original source; it only defeats
the proposed reason that the pinned row supplies additional structure.

These formulas hold for arbitrary literal sources. Their scalar algebra
also holds at odd multiplier p and sign eta after replacing q by 2/p
and y_k by eta*c_k q^k. No multiplier-three-specific bound has yet entered.

## Two-prefix core

For the unit ramp, take a complete even step followed by k+2 odd steps
at block k>=0. Its reset ordinals, deposits and prefix numerators are

    R_k=k(k+3)/2, z_k=y_(R_k)=2^k q^R_k,
    U_k=3^R_k S_(R_k)=sum_(l=0..k)2^(R_l+l)3^(R_k-R_l).

This is a formal source calibration. Its compatible two-adic C is denoted
xi; an ordinary positive integer realizing the infinite word is NOT assumed.

For b>=4 choose

    I=(R_b,R_(b+1)-1,R_(b+2)-2,R_(b+3)-3),
    J=(0,1,2b+4,2b+5).

The exact interval matrix V is

    [ 0,        z_(b+1),          z_(b+2) ]
    [ z_(b+1),  z_(b+2),          0       ]
    [ 0,        z_(b+2)+z_(b+3),  0       ]
    [ 0,        z_(b+3)+z_(b+4),  0       ].

The first and last columns extract rows 1 and 0. The surviving determinant
is

    -z_(b+1) z_(b+2)^2 K_b(X),
    K_b(X)=(1-t)(X+S_(R_(b+1)))+z_(b+2)+z_(b+3),
    t=z_(b+4)/z_(b+2)=4q^(2b+9).

The omitted outside factor is exactly the previously displayed
3^(sum I+sum J). This proves the complete determinant identity, not just
an equality at the source.

Put d=b+4, H=R_(b+3)+2 and A0=3^(2d+1)-2^(2d+3). Clearing K_b by 3^H
gives

    A=3^R_(b+1) A0,
    B=A0 U_(b+1)
      +9*2^(R_(b+2)+b+2)(3^d+2^(d+1)).                 (R2)

This pair is already primitive. Indeed 3 does not divide B, because U is
a ternary unit. A0 is odd and prime to three. If H0=3^d+2^(d+1), then

    A0 = 2^(2d+2) modulo H0,

so gcd(A0,H0)=1. Any prime dividing A and B would therefore have to
divide a power of two while dividing the odd A0, which is impossible.
This pays all remaining-prime content, as well as the binary and ternary
factors extracted from the raw minor. Both A and B are positive.

At xi=-sum z_k, the first two tail deposits give

    K_b(xi)=t z_(b+3)+t z_(b+4)
            -(1-t)sum_(k>=b+5)z_k.

The first term has binary order

    e_b=R_(b+3)+3b+14.

The first negative tail term has order e_b+2 and every other term has
larger order. Hence this is the exact valuation of K_b(xi), and also of
the primitive integer pencil (3 is a binary unit). In particular the
nonzero-value assertion at this formal source is proved, not inferred
from the matching minimum.

The real sum sum z_k is finite, since z_(k+1)/z_k=2q^(k+2). Therefore

    log2(A+B)=log2(3)(R_(b+3)+2)+O(1),
    G_b=-(log2(3)-1)b^2/2+O(b) -> -infinity.           (R3)

This is an all-order failure of this exact reset family. It is not an
upper bound for arbitrary minors. At b=10 it recovers exactly the
designated I=(65,76,88,101), J=(0,1,24,25): matching lower order 146,
exact order 148, and complete gain about -21.88936. At b=4 its gain is
positive (about 0.47888); that finite exception is retained.

**Post-mortem.** The proposed nontriangular repair did not leave a growing
coupled core. It left a two-prefix formula whose remaining-prime content
is exactly one. Moving it farther along the word increases the original
prefix price quadratically. A successor has to alter the surviving core,
not attach more forced rows or extrapolate the one positive small example.

## Pinned initial row

For b>=6 take

    I=(0,R_(b+1)-1,R_(b+2)-2,R_(b+3)-3), J=(0,1,8,9).

Now V has rows

    [0, z_1+z_2, z_3], [z_(b+1),0,0],
    [0,z_(b+2),0], [0,z_(b+3),0].

The initial row is again forced out, this time by the last interval
column. The normalized determinant is

    -z_3 z_(b+1) z_(b+2) L_b(X),
    L_b(X)=(1-t)(X+S_(R_(b+1)))+z_(b+2),
    t=z_(b+3)/z_(b+2)=2q^(b+4).

With H=R_(b+2)+1 and A0=3^(b+4)-2^(b+5), the complete primitive pair is

    A=3^R_(b+1) A0,
    B=A0 U_(b+1)+3*2^(R_(b+2)+b+2).                  (R4)

Here gcd(A,B)=1 directly: a common prime away from three must divide A0
and a power of two, while B is a ternary unit. All coefficients are
positive. At the source the two leading tail terms cancel exactly, leaving

    L_b(xi)=t z_(b+3)-(1-t)sum_(k>=b+4)z_k,
    v2(L_b(xi))=R_(b+3)+2b+8.                       (R5)

The first negative term is one bit above the displayed order, so the
valuation is exact. The gain again tends to minus infinity with quadratic
leading coefficient -(log2(3)-1)/2. At b=15 this is precisely
I=(0,151,168,186), J=(0,1,8,9), exact order 227 and gain about -45.91067.
The complete original prefixes in (R4) remain present; the calculation
does not declare the early resets absent.

**Post-mortem.** Moving the first row back to zero fixes no price by itself.
What must survive is a useful cofactor involving that row, with its complete
norm and common content. This motivates a growing construction in which
the first row has a nonzero cofactor by design.

## Growing fixed-head repair and its exact remaining content requirement

For n>=4 and b>=n choose

    I=(0,1,...,n-1), J_0=0, J_j=R_(b+j)-j for 1<=j<n.

Subtract each preceding original row from the next, working upwards from
the last row. Every column j>0 contains just one reset in its n-row
window, at row j. The resulting matrix has top row

    X+S_0, X+S_(R_b), ..., X+S_(R_(b+n-2)),

and lower rows with first-column entries y_i and diagonal entries
z_(b+i). Its determinant is exactly prod_(i=1..n-1)z_(b+i) times

    P_(n,b)(X)=X+S_0
       -sum_(i=1..n-1)(y_i/z_(b+i))(X+S_(R_(b+i-1))).       (R6)

This retains the complete initial head with coefficient one before the
other terms are combined. It is an arrowhead formula, so no large
determinant evaluation is needed for its price.

Let r=R_k<n<=R_(k+1) be the last early reset ordinal, and set

    D=R_(b+r)+b-k,
    D_s=R_(b+s)+b-l for s=R_l<n, l>=1.

The important denominator cancellation is exact: although S is a rational
prefix with a power-of-three denominator, y_s/z_(b+s) cancels it. In
particular 2^D P_(n,b)=A0 X+B0, where

    A0=2^D-sum_(s=R_l<n,l>=1)2^(D-D_s)3^(R_(b+s)-s),
    B0=2^D-sum_(s=R_l<n,l>=1)2^(D-D_s)3^(b+1)U_(b+s-1).

No additional 3^r is charged. Both A0 and B0 are odd and prime to three:
the final term is the unique odd summand modulo two, and every term
apart from 2^D has a factor three. Let g=gcd(A0,B0); the primitive pair
is -A0/g,-B0/g. For this ramp y_2/z_(b+2)>1 and all prefix sums are at
least S_0=1, so A0,B0<0. Thus the primitive polynomial has positive
coefficients and cannot vanish at a positive integer.

The source residual has the exact useful decomposition

    P_(n,b)(xi)=-sum_(R_l>=n)z_l
       +sum_(s=R_l<n,l>=1)y_s
          sum_(a>=1) z_(b+s+a)/z_(b+s).                (R7)

For b=n and n>=45, k>=8. The first positive summand (s=2,a=1) has
order n+8. The negative tail has order R_(k+1)+k+1>=n+9, and all other
positive terms have higher order. Therefore

    v2(primitive P_(n,n)(xi))=D+n+8.                  (R8)

Since the last term of |A0| exceeds 2^(D+1),

    log2(|A0|+|B0|)>=alpha(R_(n+r)-r)-1, alpha=log2(3).

The displayed domination holds directly for n>=45: using
3/2<alpha<8/5 in the logarithm of y_r/z_(n+r) already gives a lower
bound greater than one. Consequently the COMPLETE gain obeys

    G_(n,n)<=-(alpha-1)R_(n+r)+2n-k+alpha*r+9+log2(g).       (R9)

The exact failure point is now quantitative. This family needs remaining-prime
content whose logarithm pays the quadratic term in (R9). No such
lower bound is proved. Conversely, no all-order small-gcd theorem is
proved, so finite negative tests are not promoted to a universal failure.

The first tests use n=4,6,8,12,16,24,32,48,64,96,128, with b=n and,
when distinct, b=max(n,R_(k+1)+k-7). The latter aligns the first positive
and negative orders in (R7), testing a genuine leading-residual repair.
All 18 complete primitive gains are negative. The full contents in these
tests are 1,5 or7. Examples: (n,b)=(16,17) has g=7, exact order566,
norm bit length813; (128,128) has g=1, exact order31125, norm bit length
48749. The alignment gives extra cancellation but does not pay the norm.
It does not rule out another alignment or a different family.

**Post-mortem.** This repair really retains the initial head, but the
new support remains diagonally separable after row differences. It trades
a large determinant for a growing weighted source sum with the same
unpaid arithmetic content. More contact at the same separated windows
does not remove (R9). A genuinely coupled crossing is a distinct next test.

## Coupled crossings and their complete finite tests

Use I_0=0, I_j=R_(b+2j) for j>0 and initially J_j=j*d_b, where d_b
is the b-th odd-run length. The first interval is shorter than all the
later row gaps in the unit ramp. It therefore has a unique nonzero
entry in row zero, forcing u_0=0. The same cancellation is seen in the
declared binary and mixed-ramp tests. Adjusting later columns by j(j-1)/2
does not repair that first interval. The complete prefix is retained in
every later row, but the proposed initial-row cofactor is absent.

The repaired selection is J_j=j*L with L=d_(b+2(n-1))+1. This first
interval crosses late resets as well. It has no forced columns in any
of the 12 tests and EVERY u_i is nonzero. These genuinely coupled cores
cannot be dismissed using either (R2), (R4) or the arrowhead identity.

The smallest unit-ramp fixture has I=(0,65,90), J=(0,15,30). Its V is

    [ z_1+z_2+z_3+z_4, z_5+z_6 ]
    [ z_11,             z_12    ]
    [ z_13,             z_14    ].

In particular

    u_0=z_11*z_14-z_12*z_13=-(5/9)z_12*z_13.          (R10)

All three cofactors have a factor five over Z[1/6]. To check the whole
factor, not only u_0, note z_k modulo5 is 1 for even k and2 for odd k.
The three rows of V modulo5 are (1,3),(2,1),(2,1), all proportional.
Thus (R10) is a genuine common arithmetic factor. The full raw affine
odd content is 45 in this fixture; both powers of three and the factor
five are included. After COMPLETE normalization its primitive polynomial
has exact source order148 and norm bit length168, so it still loses.

The coupled test domain consists of n,b=(3,8),(4,10),(6,12),(8,16) on
three literal schedules: r_k=1,d_k=k+2; r_k=1,d_k=k+2+popcount(k);
and r_k=1+(k mod3),d_k=k+2. It keeps every earlier reset. All 12
repaired gains are negative, by exact comparison with 2^e. The narrower
and shifted variants include one positive binary-ramp example, whose
gain is about2.106 bits; it is not discarded or made cofinal. In all,
30 nonzero complete minors are retained. The binary and mixed formal
schedules are controls for the proposed construction; no infinite
ordinary realization or blanket positional-H1 classification is asserted.

**Post-mortem and precise remaining link.** A coupled cycle can provide
common content: (R10) proves that, and the wider columns repair the
specific disappearing-cofactor defect. Neither connectivity nor nonzero
cofactors supplies the needed rate. For an arbitrary literal source,
the corresponding curvature is a difference of two products

    y_a*y_d-y_b*y_c,

with all even counts and ordinal exponents retained. Its factor need
not divide every cofactor or both final coefficients. A usable theorem
must select a growing collection of such crossings on ONE actual H1
source and bound the full primitive original image at the SAME orders
as its nonzero value and binary precision. No such joint estimate follows
from the source envelope, rational normality, or the finite modular factor.

The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/coupled_cores|complete coupled-value calculation]] carries out that
source-conditioned elimination on the three-row ramp family. It gives
an exact source valuation and a bounded common cofactor factor, but
leaves a different final-image content. Its sign and root-kernel tests
identify the remaining quantitative selection problem. A larger
uncoupled grid or an unpriced modular factor supplies no such estimate.

## Controls and standing

Complete ordinary sources use C=(p-2)x0+eta at multiplier p and sign eta.
The positive 3x+1 seeds7,27,871, signed-three cycle seed10 and quinary
cycle seed8 are tested without changing their original source. Every
nonzero primitive value obeys the integer height ceiling; the signed
and quinary roots X-9 and X-25 remain present and cannot serve as
nonzero certificates. The separate seed-seven bank check is
Delta(M)=9(M-7)/4096; its original C=8 is a different coordinate.

A formal ramp, a compatible two-adic source, a rational limit or a
changing sequence of finite realizers is not an ordinary infinite orbit.
The all-order failures proved here concern the two displayed prefix
families. The growing arrowhead and coupled-content requirements remain
open. Their finite negative gains do not exclude arbitrary minors or
supply the full tending-pd hypothesis.

**Current verification record.** These are author-recorded complete
arguments, without independent review or a change to any claim tier.
The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/evidence/_index|runnable evidence]] regenerates52 two-prefix/pinned cases,
18 growing and aligned arrowhead prices,30 complete coupled/narrow/shifted
minors, and20 ordinary-source controls. Raw determinants independently
check the arrowhead formula through n=16; larger arrowhead cases use the
proved closed formula. All precision claims use literal residues long
enough to distinguish a nonzero value from a capped zero. Gain signs
use exact integer comparisons; floating logarithms are diagnostic only.
The positive small prefix example and the positive narrow binary example
are retained. No computation supplies an infinite ordinary H1 realizer
or a cofinal selected-height theorem.
