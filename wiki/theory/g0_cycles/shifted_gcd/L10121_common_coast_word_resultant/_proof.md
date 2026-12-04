---
name: theory/g0_cycles/shifted_gcd/L10121_common_coast_word_resultant/_proof
title: "Whole-word arithmetic and its exact losses"
desc: "Closing divisibility, the resultant identity, boundary cancellation and explicit controls."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Whole-word arithmetic and its exact losses

***

## Closing equality and integrality

Keep a,b,K,w,m,n,c_j,F,H,P,D from the statement. Write
alpha=a/b and lambda=3/2. Composing the affine maps gives multiplier
lambda^n alpha^m and intercept K*sum_j lambda^c_j alpha^j. Thus

    Z_0=K*F(a/b)/H(a/b)=K*b*P/D.

D is prime to six, so Z_0 is integral exactly when D|K*P. If one phase
is integral, its next phase belongs to Z[1/2], while its rotated closing
expression has denominator dividing D. Their intersection is Z. All
phases are therefore integral. In the integer cyclic sum the unique
term with least two-adic valuation gives exactly 422 or 423 according
to the next letter; arbitrary division by powers of two has not been
substituted for the actual valuation. Positivity follows from D>0 and
K>0. A rational closed value alone does not give D|K*P.

## Resultant and selected root

The Sylvester determinant gives an integer polynomial Bezout identity
U*F+V*H=Res(F,H). Evaluate it at a/b modulo g=gcd(D,P). Since b is a
unit there, both F and H vanish. Consequently g divides the resultant.
If it is nonzero, strip its powers of two and three to obtain R*. Then

    C=gcd(D,R*),  ordinary closure implies D|K*C.

This condition is only necessary. In particular K*C<D is sufficient
for exclusion, but a large resultant by itself says nothing.

If gcd(m,n)=1, H is irreducible over Q. Indeed its positive root
theta=(2/3)^(n/m) generates (2/3)^(1/m): choose rn+sm=1 and use
theta^r*(2/3)^s. The polynomial 3X^m-2 is Eisenstein at two, so this
field has degree m. The nonzero F has degree m-1 and cannot share a
factor with H. This proves the nonvanishing assertion.

## Whole boundary identity

For reversed bits beta_j and their prefix counts c_j, put
G=sum_j lambda^c_j X^j. In the quotient by H, lambda^n X^m=1.
Multiplying G by 1-X leaves only positions with beta_j=1, with factor
(lambda-1)X. Multiplying that sum by 1-lambda X leaves the switches
beta_j-beta_(j-1), including the cyclic wrap. Since F=2^n G and
2(lambda-1)=1, this gives exactly

    (1-X)(2-3X)F=X*B_w modulo H,
    B_w=sum_j(beta_j-beta_(j-1))*2^(n-c_j)*3^c_j*X^j.

Thus g divides the entire homogenized B_w(a/b). A reverse implication
requires the factors 1-a/b and 2-3a/b to be units, or their valuations
to be retained. It does not imply divisibility of individual run gaps.

For w=0011011 the word is primitive, its counts are coprime, D>0 and
g=7. Its zero runs have lengths two and one, while
b^2-a^2=5 mod7 and b-a=2 mod7. Neither gap nor their product is
divisible by seven. This exact original-family control defeats both
termwise and product-of-run-gaps extensions. Even coprime counts do
not force g=1: the smaller word 00011 also has g=7.

## Two-run norm and failure of its size bound

For w=0^r 1^n with gcd(r,n)=1, the stripped resultant is

    R*=(3^(rn)-2^(rn))/((3^r-2^r)*(3^n-2^n)).

To derive this, on a root of H put f=F/2^n and lambda=3/2. Summing the
two geometric runs gives

    f=sum_(j<n)(lambda X)^j+(lambda X)^n*sum_(j<r)X^j,
    (1-X)(1-lambda X)f=(lambda-1)X*(1-(lambda X)^n).

Take products over X^(r+n)=lambda^(-n). Coprimality of r,n reduces
the numerator factor to 1-lambda^(rn), and the denominator factors
to 1-lambda^(-n) and 1-lambda^r. All other factors are powers of two
or three. The displayed quotient is integral: the two denominator
factors are coprime by the Euclidean algorithm for 3^j-2^j, and each
divides 3^(rn)-2^(rn).

At r=500,n=1001, m=1501, the actual closing denominator is

    D=2^634423-3^400267>0.

It has 634423 bits, whereas R* has 790895 bits. Hence the proposed
uniform bound K*R*<D is false. But gcd(D,R*)=1 exactly, so the
intersection with D excludes this same word. This repair is checked
using the formula, without a large Sylvester matrix.

## A norm can select the wrong modular root

This control changes the constants deliberately: take a=9,b=32 and
w=0001111111. Then

    D=144107562478370885, gcd(D,R*)=43, gcd(D,P)=1.

With K'=D/43=3351338662287695 the norm condition D|K'*gcd(D,R*) passes,
but D does not divide K'*P. Over F_43, gcd(F,H)=X+7, while the actual
root a/b is 7 and F(7)=21. The common root is -7. Keeping the actual
root removes the spurious factor; prime powers also require their
multiplicities. This refutes equivalence of the norm criterion and
closure, not its necessary direction or the original-constant target.

The changed-constant positive cycle 176,200 survives: a=3,b=8,K'=101,
w=10 has D=101,P=22 and Z_0=101*8*22/101=176. Its two rows are
176->200->176. No shape-only cycle exclusion follows from the norm.

## Primitive words can have zero resultants

For the primitive word w=01011010, m=8,n=4,

    C(X)=gcd(F,H)=3X^2+2,
    F0=F/C=27X^5+18X^4+8X+8,
    H0=H/C=-27X^6+18X^4-12X^2+8.

Thus Res(F,H)=0 despite word primitivity. The factor comes from the
four two-letter blocks (01)(01)(10)(10): at 3X^2=-2 each has multiplier
minus one, and the identical adjacent blocks cancel.

Cancel C in the exact rational closing function. For
P0=b^5 F0(a/b), D0=b^6 H0(a/b), one still has Z_0=K*b*P0/D0.
The reduced resultant is 17414258688=2^15*3^12. Hence gcd(D0,P0)=1;
the exact comparison D0>K excludes closure. This completes the repair
on the explicit failure rather than treating zero norm as terminal.

In general cancel the primitive integer polynomial gcd of F,H first.
Every factor of H has leading coefficient supported at three and
constant coefficient supported at two. The reduced homogenized
denominator stays prime to six. The resulting rational function keeps
the physical word and full closing value; it does not assert a shorter
physical period. Formal factor removal does not fix the different
loss of the selected modular root.

## Exact remaining obligation

No uniform bound for the factor-reduced, whole-word norm intersection
is proved. A sufficient supplier would make D fail to divide K*C
for every positive-closing coprime-count binary word. When that filter
is inconclusive, a prime power of the actual D must separate K*P at
the actual root. The polynomial coefficients and complete boundary
sum remain available; none of the controls forbids every arithmetic
use of them. Other coast alphabets are outside this statement.

The [evidence](evidence/_index.md) retains all displayed words and exact
constants. Its finite calculations support the written identities and
failures, not a new uniform separation theorem.
