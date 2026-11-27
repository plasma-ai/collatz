---
name: theory/models_computation/L11241_integral_quadratic_source_quotient/_proof
title: "Paid quadratic source lowering and the integral formal quotient"
desc: "Quadratic affine images lower to linear endpoints at polynomial cost; a small integral quotient preserves every contact and source image, but its useful minimum remains open."
tags: []
sources: []
created: 2026-10-29T18:09:18Z
updated: 2026-10-29T18:09:18Z
---

# Paid quadratic source lowering and the integral formal quotient

***

All results here have author standing. They sharpen the quadratic
construction in
[[theory/models_computation/L11240_homogeneous_source_images/_index|L11240]],
without supplying its uniform useful coefficient height. The cofinal
native hypotheses remain in the
[[research/models_computation/source_arithmetic_tools/logarithms/homogeneous_contacts|useful-height sketch]].

Let p>q>0 be coprime integers, R=p-q, r=p/q, and let e_i belong to
{0,1}. Put

    q Y_(i+1)(X)=p Y_i(X)+R e_i, Y_0(X)=X,
    phi_i(z)=sum_(k>=0) e_(i+k) z^k.

All formal assertions use only the specified finite jets. For the
native row p=243,q=128,R=115, every evaluated endpoint belongs to one
positive ordinary source. No endpoint is assumed to be a unit.

## Integral affine lowering with only a polynomial coefficient cost

Let Q be an integral homogeneous quadratic in Y_0,...,Y_D satisfying
Q(1,r,...,r^D)=0. There is an explicitly constructible integral linear
form L_Q in the same variables such that

    Q(Y_0(X),...,Y_D(X))=R L_Q(Y_0(X),...,Y_D(X)).

Choose integers a,b with ap+bq=1. The construction satisfies

    ||L_Q||_1 <= C_D ||Q||_1,
    C_D=2(|a|+|b|) floor(D/2)+1/(p-q).

For 243,128 one can take a=59,b=-112, so
C_D=342 floor(D/2)+1/115. This is a uniform integral map; it does
not introduce a determinant, changing source, or growing denominator.

### Construction and proof

Write B_i=qY_(i+1)-pY_i. On the source line B_i=R e_i. For i+1<j
put U_(i,j)=Y_iY_j-Y_(i+1)Y_(j-1). The two exact identities

    q U_(i,j)=B_(j-1)Y_i-B_iY_(j-1),
    p U_(i,j)=B_(j-1)Y_(i+1)-B_iY_j

give

    U_(i,j)|source
      =R[e_(j-1)(aY_(i+1)+bY_i)-e_i(aY_j+bY_(j-1))].

The displayed linear row has norm at most 2(|a|+|b|). The difference
Y_iY_j-M_(i+j), M_k=Y_floor(k/2)Y_ceil(k/2), telescopes into at most
floor(D/2) such exchanges.

Group the coefficients of Q by i+j, obtaining f(T). The remaining
canonical part has f(p/q)=0, so f=(qT-p)c in Z[T]. If c_k are its
coefficients, c_(-1)=0 and

    c_k=(q c_(k-1)-f_k)/p.

Summing this stable recurrence, including its final zero, gives
sum|c_k|<=sum|f_k|/(p-q)<=||Q||_1/(p-q). The canonical generator
qM_(k+1)-pM_k equals B_floor(k/2)Y_ceil(k/2), and thus lowers to
e_floor(k/2)Y_ceil(k/2). Adding these explicit rows proves the claim
and the norm bound.

This result applies to every leading-cancelled Q, before any contact
condition. It improves the endpoint cost from r^(2D) to r^D, up to
the displayed polynomial factor; it is not just an improvement in the
power of the original's size.

## The exact primitive original price after lowering

Use the native chart n=36t_0-5 and y_0=(115n+251)/36. Write

    C_i=115 sum_(k<i) 128^k 243^(i-1-k)e_k,
    128^D L_Q(Y(X))=A X+115 B,  A,B in Z.

The integrality follows directly by expanding the integer linear row.
At the unchanged original define

    F_Q(n)=A(115n+251)+36*115 B,
    g_F=gcd(115A,251A+36*115 B).

For nonzero polynomial image, the old fully cleared quadratic is
exactly

    P_Q(n)=(36*128^D)^2 Q(y_0,...,y_D)
          =(36*115*128^D) F_Q(n).

Its entire content is (36*115*128^D)g_F. Thus its primitive affine
pair is exactly F_Q/g_F, with no remaining quadratic chart penalty.

If Q(phi) has contact K, the complete endpoint identity gives
128^K|Q(y). Since 115 is odd, 128^K|L_Q(y). Therefore

    v2((F_Q/g_F)(n)) >= 7(K+D)+2-v2(g_F),
    |(F_Q/g_F)(n)| <= 36*128^D/g_F *(y_0+1)*H_r(L_Q),
    H_r(L_Q) <= r^D C_D ||Q||_1.

Here all endpoints through D+K come from that one ordinary source.
The growth bound uses y_i+1<=r^i(y_0+1). A sufficient strict price,
in addition to nonzero evaluation, is

    (y_0+1) C_D r^D ||Q||_1 < 128^K odd(g_F)/9.

At D=J+1,K=2J this admits any fixed exponential coefficient rate

    ||Q||_1 <= C(y_0) 2^(epsilon K),
    epsilon < 7-(1/2)log2(243/128)=6.537593748...,

at cofinal J. Polynomial factors are absorbed by the strict slack.
This is a sufficient consumer, not a supplied coefficient bound.
Neither a nonzero polynomial image nor a nonzero coefficient vector
ensures nonzero evaluation at the fixed original.

## The integral quotient by formal zero relations

The apparently quadratic number of independent coefficients is not a
quadratic number of effective contact parameters. The quotient below
retains every integer source image with a polynomial lifting cost.

Assume D>=2 and e_0,...,e_(D-1) are not all zero. Let h be their
first nonzero index and ell=D-h-1. Put F=phi_0 and
P_i(z)=sum_(k<i)e_k z^k. Then phi_i=z^(-i)(F-P_i).

A pure toric form T, whose coefficient sums at each i+j vanish,
has the exact formal shape

    T(phi)=z^(-D)[P(z)F(z)+Q_0(z)],
    deg P<=D-1, deg Q_0<=D-2.

Indeed the pure toric differences telescope into the exchanges U_(i,j),
and their formal images satisfy the elementary identity

    U_(i,j)(phi)=e_i phi_j-e_(j-1)phi_(i+1).

After multiplication by z^D, its F coefficient is
e_i z^(D-j)-e_(j-1)z^(D-i-1). The constant term has degree at most
D-2: its two possible degree-D-1 terms cancel. This proves the
displayed shape with no denominator other than the indicated power
of z.

It is a power series, so Q_0 cancels the coefficients below D-1,
and (PF)_(D-1)=0. Conversely the following norm-two exchanges give
an integer basis of this entire P-space:

    P_k=z^k-e_(D-k-1)z^ell       for 0<=k<ell,
    P_k=z^k                     for ell<k<=D-1.

Their quadratic lifts are U_(h,D-k) in the first case and
-U_(D-k-1,h+1) in the second. The coefficient of P_ell in the
one relation is e_h=1; hence the listed basis is integral and
saturated, with no index refund hidden in the word.

Together with the 2D canonical generators qM_(k+1)-pM_k, these
D-1 exchanges form a set E of 3D-1 effective generators. For every
integral leading-cancelled Q there is an integral Q_eff in their
span with

    Q_eff(phi)=Q(phi),
    Q_eff|source=Q|source,
    ||Q_eff||_1 <= [2D+(p+q)/(p-q)] ||Q||_1.

To construct it, keep the canonical quotient c above. For the toric
part, a difference from M_(i+j) uses at most D/2 exchanges, so the
corresponding P has norm at most D||Q||_1. Lift its free coefficients
in the displayed norm-two basis. The canonical part costs at most
(p+q)||Q||_1/(p-q). This proves the bound. Equality of the formal
images is an identity in the indeterminate F and z, not a test on
one selected continuation. Substituting z=q/p and F=-pX/R gives
Y_i(X)=-(R/p)phi_i(F,q/p); homogeneity therefore proves equality on
every source line with this digit prefix.

### What the Hankel unit does and does not pay

Set D=J+1, K=2J and assume H_J=(e_(i+j))_(0<=i,j<=J) is invertible.
The first J contact rows on the D-1 chosen toric generators form a
square matrix T_J with

    |det T_J|=|det H_J|.

Indeed adjoining the coefficient constraint (PF)_(D-1)=0 gives
the J+1 coefficient equations of PF at orders J,...,2J. Their
matrix is H_J with reversed columns. Eliminating its unit pivot
e_h gives exactly the chosen toric matrix.

Consequently every pure toric Q of contact at least J has P=0,
then Q_0=0, so its entire source-polynomial image is zero. Cheap
toric differences alone cannot be the useful quadratic repair.
The adjacent generators carrying p,q are indispensable.

For the mixed effective generators the K-contact matrix has size
2J by 3J+2 and rank 2J. Its integer kernel has rank J+2, its
source-image rank is two, and its zero-source-image kernel has
rank J. The rank assertions follow from the source-image theorem
and the exact integral quotient. Thus there is no lost integer
image in passing from all quadratic variables to this matrix.

Eliminating the first J contact rows through T_J leaves J equations
on the 2J+2 adjacent-generator coefficients, together with the
integer-lift congruences from T_J inverse. A rational Schur
complement does not waive those congruences. Cramer's rule still
has the growing Hankel cofactors and gives no uniform useful norm
below the required exponential rate.

## Products prove rational survival but lose their extra paid contact

There is a shorter proof of the full-image assertion in
[[theory/models_computation/L11240_homogeneous_source_images/_index|L11240]]. At contact J the linear kernel on D=J+1
has dimension two, and source restriction is an isomorphism onto
affine polynomials. Degree-d products of its two generators have
contact dJ and span every source polynomial of degree at most d.

However this construction alone gains no primitive affine credit.
Choose an integer basis L_0,L_1 of that saturated linear kernel.
The primitive integer combination C=sL_0+tL_1 with zero source
slope restricts to a nonzero constant c. Any integral homogeneous
degree-d polynomial in L_0,L_1 whose source image has degree at
most one is divisible, in the integer polynomial ring, by C^(d-1).
This follows by changing rational coordinates to C and an affine
coordinate, then using Gauss's lemma for the primitive linear
factor. Its remaining factor is an integral linear combination L
of L_0,L_1. On a native ordinary prefix q^J divides c, since C
itself has contact J.

The full original polynomial is therefore

    (36q^D)^d c^(d-1) L(y)
      =[(36q^D)c]^(d-1) [(36q^D)L(y)].

Dividing its entire content leaves exactly the primitive original
pair of L, up to sign. The extra product contact is all spent by
the constant factor and its chart denominators. A useful improvement
must use contacts outside this product subspace. This does not
refute the mixed effective lattice above.

## Exact tests and remaining useful-height input

The symbolic identities were checked on all 119 nonzero binary
prefixes of lengths 2 through 6, with 357 arbitrary integer
combinations of the complete leading-cancellation basis. Every
formal triple, source polynomial, lowering bound, compression bound
and toric determinant was compared exactly. Fourteen affine
product rows had exactly the same primitive pair as their remaining
linear factor.

The complete integral affine-image index need not equal its necessary
native congruence index. For J=2 and e=0110110, H_J has determinant
-2. In coordinates q^D Q/R=A X+R B, the image has basis (B,A)

    (128,11807154548009), (0,17592186044416).

Its determinant is 2^51, whereas the necessary congruence has index
q^(D+K)=2^49. Thus free saturation of the last image loses a factor
four. Among 708 exhaustive guarded words at J=1,2,3 and 400
further guarded random words, 42 had extra index. Full content and
integer lifts remain necessary even after the paid formal quotient.

The reduced matrix was tested through J=64 on complete native
finite sources, period-defect words and the fixed ceiling-3/2
source starting at 7. For J<=8 its integral source image was also
compared with the full quadratic lattice. These are basis upper
bounds, not shortest-vector claims. The native useful basis norms
have log2(norm)/K about 2.06 at K=128; their original values still
have 2123 to 2131 bits against only 1351 to 1353 guaranteed bits.
The original source payment is large, and none is a contradiction.
These finite originals vary with the word.

The fixed ceiling-3/2 control has one useful displayed row at
K=32,64,128, with norm rates about 0.7803,0.7412,0.7181. Two other
nonzero affine images at these horizons vanish at the actual source
7. The lowering bound forces every useful row on this fixed source
to have asymptotic rate at least 1-(1/2)log2(3/2), about 0.70752.
Thus rational image rank and short original-zero rows do not supply
the useful bound. The native target has its different rate 6.53759.

The next precise input is an actual useful integer vector in the
mixed 2J by 3J+2 contact kernel, at cofinal acquired H_J units, of
coefficient norm C(y_0)2^(epsilon*2J), epsilon<6.53759. The formal
quotient is now integrally paid; the remaining J-dimensional
source-zero kernel still cannot be discarded without a bound for
the useful lift. The finite small bases do not prove such a bound.
The separate short-interval integer-intersection method and full
selected-tuple estimate remain open alternatives.

The 3x-1 cycles through 5 and 17 have the opposite-sign fixed-point
chart and zero homogeneous expanding coordinate, so positive-source
cofinal Hankel acquisition does not apply. The 5x+1 cycles through
13 and 17 have full ratio 125/128<1 and periodic words. The total
floor 243/128 control has a larger correction alphabet: its source
lowering price must also pay the digit magnitude. No algebraic rank
or lowering statement alone excludes any of these controls. H1,
other native ratios, arbitrary resets and universal occurrence
remain separate.
