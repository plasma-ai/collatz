---
name: research/models_computation/native_source_modules/source_kernel_price
title: "Full source prices in a minimal recurrence kernel"
desc: "A complete integer-kernel test pays source values and every affine refund; a determinant bound and dyadic unit approximation distinguish native contact precision from selected endpoint valuation."
tags: []
sources: []
created: 2026-10-30T03:40:00Z
updated: 2026-10-30T04:06:36Z
---

# Full source prices in a minimal recurrence kernel

This author-recorded argument tests the full kernel left by
[[theory/models_computation/L11248_primitive_bm_height_bound/_index|the failure of a selected primitive recurrence bound]].
It retains that example's original positive source, including its full
193-sign realization. A shorter positive lift is not substituted.
The two small replacement rows span the entire integer kernel at the
119-sign, degree-60 cut. Nevertheless, every primitive row in that
kernel has fully refunded price at least 2^837 times the divisibility
supplied by that contact. This is a finite statement about the whole
kernel, not just about the displayed rows or a reduction algorithm.

A different repair succeeds at its stated scope: rational combinations
can impose a primitive dyadic endpoint and approach the complete real
price minimum. The quantitative proof below keeps every coefficient
and original affine refund. Its large selected endpoint valuation is
distinct from the precision supplied by the contact. Neither result
gives a cofinal source-sensitive bound or an independent verification
tier. The native propagation problem in [face_transport.md](face_transport.md)
remains open.

## The complete source and its saturated kernel

Put p=243, q=128, R=115. The same positive source t_0 and all signs
are retained with L11248's evidence. Set

```text
n=36t_0-5, b_i=230t_i-17,
q b_(i+1)=p b_i+R h_i, h_i in {-1,1},
b_i=A_i n+B_i, A_0=115/18, B_0=269/18,
A_(i+1)=p A_i/q, B_(i+1)=(p B_i+R h_i)/q.
```

Every one of the 193 transitions has an integer positive t_i, and
b_i>1, b_i=213 modulo 230. Both A_i and B_i are positive. The
original n has 1355 binary digits. The ceiling-three-halves sequence
used to specify these signs is only a finite word generator; it is not
identified with this native source or an infinite Collatz orbit.

At D=60, K=59, define H_(j,i)=h_(j+i) for 0<=j<K, 0<=i<=D.
Its rank is 59. The preceding 60-by-60 contact matrix has rank 60,
which excludes recurrence degree at most 59 on these 119 signs.
Let U,V be the two displayed replacement rows in L11248's evidence.
Their norms are 509310636989818 and 909400966472774. All their
2-by-2 coordinate minors have gcd one. Thus

```text
ker(H) intersect Z^61 = Z U + Z V.                 (P1)
```

Indeed, rank gives the rational span. For an integral vector xU+yV,
every coordinate minor times x or y is integral. A Bezout combination
of the minors makes x and y integral. The same argument shows that
xU+yV is primitive precisely when gcd(x,y)=1. This proves saturation;
two independent primitive rows alone would not prove it.

For a rational contact row W define its full source image and norm by

```text
E(W)=sum_i w_i b_i/2 = a(W)n+b(W),
B_n(W)=sum_i |w_i| b_i/2.
```

Here B_n is also the complete sum of the individual original-coordinate
prices, since A_i,B_i>0. It is larger than or equal to the price of
the affine pair after its terms have been combined. Both quantities
are retained; replacing the row price by the pair price can lose a
large cost.

For an integral contact row, sum w_i is even because all h_i are odd.
Consequently every E_j=sum_i w_i b_(i+j)/2 is integral. The K sign
equations give q E_(j+1)=p E_j. Since p and q are coprime,
q^K divides E_0. The evidence checks the complete image at the same
n; no terminal value is discarded.

## A bound for every primitive row, including content

First make the coefficient row primitive. Use the common denominator
m=36q^D and let the integer two-by-two matrix C have columns

```text
(m a(U), m b(U))^t, (m a(V), m b(V))^t.
Delta=det C != 0.
```

For W=xU+yV primitive, let G=gcd(C(x,y)^t). The primitive original
pair is C(x,y)^t/G. Its value is mE(W)/G, and its full row price is
m B_n(W)/G. The contact supplies the precision

```text
k_c=7K+v2(m)-v2(G) <= 7(D+K)+2.                  (P2)
```

The formula uses the entire common denominator and the entire content.
Using a least denominator gives exactly the same number. It is a
guaranteed precision, not a claim that the actual endpoint has valuation
exactly k_c. Arbitrary rational rows must be made primitive before (P2)
is applied, so rescaling does not manufacture precision.

The adjugate identity gives G dividing Delta*x and Delta*y. By
gcd(x,y)=1, G divides Delta. Writing odd(c)=|c|/2^v2(c) yields

```text
[m B_n(W)/G]/2^k_c
  = 9 B_n(W)/(q^K odd(G))
  >= 9 min_(0<=i<=D)b_i/(2 q^K odd(Delta)).        (P3)
```

The last step uses the nonzero primitive integer row, whose coefficient
norm is at least one. It includes source-zero rows, whose original
values are zero and therefore unusable for a nonvanishing argument.

For this exact source, v2(Delta)=835 and the right side of (P3) lies
in [2^837,2^838). Thus every primitive row in the entire kernel is
expensive when charged against its native contact precision. Its
contact-only ceiling is 835. No search over this kernel, nor selection
of a different basis, avoids that conclusion.

The rank-two hypothesis matters. In rank three, the map
(x,y,z) to (x,y) has a unit image minor, but the primitive vectors
(r,r,1) have image content r. A zero-image direction defeats the
content-divides-determinant argument. The evidence retains this
control. A theorem for growing contact spaces needs a new argument.

This repair is also tested inside the same native word. At D=61,K=58,
the complete contact kernel has dimension four, and adding both
original affine constraints leaves dimension two. A primitive
zero-image row Z and the old U padded by zero have coordinate-minor
gcd one. Hence rU+Z is primitive for every integer r, while its
affine image is r times that of U. Its image content is unbounded;
the rank-two determinant bound genuinely fails in this native
enlargement. The replay checks all constraints and the scales 1,3,17.
No small representative or extra native precision follows.

There is still a simpler full-source lower at the unchanged 119-sign
horizon. Any primitive nonconstant original pair has price at least
|a|n+|b|>=n, whereas (P2) gives k_c<=835 at any degree with K>=1 and D+K=119.
Its price divided by the guaranteed divisor is therefore at least
2^519. A primitive constant pair has value +1 or -1 and cannot have
positive guaranteed precision. Thus degree enlargement alone at this
horizon does not supply an affordable filter. Growing native contact
at one fixed source is the unresolved repair.

## Least image, complete real price and their different costs

Write e_0=E(U), e_1=E(V). Direct exact evaluation gives
gcd(e_0,e_1)=q^59. Choose a Bezout row W_0 with this image and put

```text
Z=(e_1/q^59)U-(e_0/q^59)V.
{W integral : E(W)=q^59} = {W_0+jZ : j in Z}.     (P4)
```

The function B_n(W_0+jZ) is convex and piecewise linear. Its integer
minimum is obtained by checking the floor and ceiling of every
coordinate breakpoint, -W_(0,i)/Z_i, and then checking its two
neighbors. This certifies a global minimum in the entire fixed-image
coset. It does not assert that the same row minimizes every price
after all possible image contents have been refunded.

The complete real quotient has a different minimum:

```text
rho=min_(W in span_R(U,V), E(W)!=0) B_n(W)/|E(W)|
    = 1.148441475699208... .                       (P5)
```

The evidence enumerates all coefficient-zero rays, then supplies a
full rational dual sigma with |sigma_i|<=1 and
sum_i sigma_i b_i U_i/2=rho e_0, and the same identity for V.
It verifies equality at a retained row. These identities prove (P5)
for every row in the real kernel, independently of the enumeration.

The following entries are exact binary brackets. A price exponent f
means the full primitive row price divided by its actual dyadic
divisor is in [2^f,2^(f+1)); endpoint digits count the odd part of
the primitive value.

| Row | Guaranteed k_c | Actual valuation | Odd endpoint digits | Price exponent |
| --- | ---: | ---: | ---: | ---: |
| U | 835 | 835 | 1046 | 1046 |
| V | 835 | 836 | 1038 | 1043 |
| Minimum in (P4) | 833 | 833 | 4 | 2085 |
| Retained real minimizer | 834 | 834 | 1091 | 1091 |

The minimum in (P4) has odd primitive endpoint exactly 9; its row
norm has binary exponent 1089. Its combined pair price has exponent
622, which is far below the complete row's 2085. The real minimizer
has a small ratio to its value but a huge odd endpoint. These two
minimizations therefore address distinct costs.

## Primitive unit endpoints approximate the real minimum

There is a precise repair of the odd-endpoint problem at a fixed
contact space. The construction also works in higher dimension if
the two original affine images have full rank and a rational
real minimizer has been supplied.

Normalize such a minimizer to E(W_*)=1. Let its original slope be
a_*. Choose a rational contact Z_n with original affine image
(1,-n), so E(Z_n)=0, and put Zcost=B_n(Z_n). For H>=1 choose an
odd integer a_H nearest 2^H a_*. Define

```text
W_H=2^H W_*+(a_H-2^H a_*)Z_n.
(a(W_H),b(W_H))=(a_H,2^H-a_H n).
```

This original pair is primitive because a_H is odd. Clearing the
entire row and refunding its entire affine content preserves this
pair, its exact value 2^H, and its actual valuation H. The triangle
inequality and the complete real dual give

```text
rho <= B_n(W_H)/2^H <= rho+Zcost/2^H.             (P6)
```

All coefficients in the source-zero correction are paid. In particular,
the infimum of the fully refunded price divided by the actual dyadic
divisor over rational rows with E(W)!=0 is rho: any odd endpoint is
at least one, and (P6) approaches rho with odd endpoint exactly one.
This is an infimum statement, not attainment or an effective uniform
bound on Zcost. It complements the native-width requirement in
[endpoint_refresh.md](endpoint_refresh.md).

Here the affine map on span(U,V) is invertible, so Z_n is unique;
its complete norm lies in [2^2818,2^2819). Seven exact unit repairs
give the following prices. All have guaranteed k_c=835 and actual
valuation H.

| H | Full price exponent after division by 2^H |
| ---: | ---: |
| 835 | 1983 |
| 1355 | 1463 |
| 2085 | 731 |
| 2500 | 318 |
| 2838 | 0 |
| 3000 | 0 |
| 3500 | 0 |

At H=2838 the ratio is approximately 1.148441508870564; at H=3000
it differs from rho by less than 2^-181. The exact upper follows
from (P6), rather than floating comparison. These are valid nonzero
primitive endpoints at the same original n. Their extra valuation
is explicitly imposed using n in their coefficients; it is not
additional contact supplied by the 119 signs. Their price against
the guaranteed precision still satisfies (P3). No admissible
universal occurrence or longer native word is created by this
construction.

## Consequence, controls and remaining link

Source-aware integer reduction is a necessary improvement over
choosing one large recurrence row, but this full-kernel test defeats
an inference from small coefficients to an affordable native filter.
The smallest source image does not repair the price. A primitive
unit endpoint does repair the normalized real infimum, with an
explicit source-zero correction cost and a distinct precision bill.

For the logarithmic approach the next supplier must therefore control
the useful image and its full coefficient cost at growing native
contacts of one fixed source. Possible degree enlargement must pay
the new zero-image space, every original affine refund and the
precision actually guaranteed. For native head propagation, the
required bound q_(M,D)-1=o(1/X_D), or the sufficient
o((2/3)^D), remains exactly as in [first_odd.md](first_odd.md).
The finite determinant bound supplies no such upper. The general
dyadic construction supplies no rate for the real minimum.

The methods here are finite rational and integer algebra. They do
not exclude the positive 3x-1 cycles at 5 and 17 or the positive
5x+1 cycles at 13 and 17. They assume the stated native chart to
derive q^K divisibility, and use positivity only for a norm; no
orbit divergence or universal occurrence follows. A source-zero
row remains unusable, consistent with the three positive zero
fixtures. The [common controls](quotient_metric.md) retain all
8190 GE words, both other ratios, mixed words and the entire growing
reset with its nonunit endpoint. None is replaced by this single
finite-source calculation.

All seven application suppliers remain open: GE root credit, the
three native ratios, cumulative mixed-block phase, the full Thue
reset, ordinary fixed-source residue stabilization, originally paid
re-entry and the common-endpoint population bound. For a universal
primitive form, admissible generation, nonvanishing, strict size
below its guaranteed divisor and universal occurrence still have
to be supplied. This finite rank-two tool does not settle a pillar
or establish a weaker keystone.

Run `evidence/main.py --part source_kernel_price` from this owner's
[evidence entry point](evidence/_index.md). It reconstructs the
complete original source, saturated kernel, affine matrix, contents,
coset minimum, real dual and dyadic repairs from the retained L11248
inputs. It reads no cached conclusion or private file.
