---
name: theory/models_computation/burst_compression/L9980_periodic_native_content_supplier/_proof
title: "An integral periodic basis excludes eventual binary periods through nine \u2014 argument"
desc: "Exact author argument, with its mathematical scope and controls."
tags: []
sources: []
created: 2026-10-29T05:10:00Z
updated: 2026-10-29T05:10:00Z
---

# An integral periodic basis excludes eventual binary periods through nine — argument

***

Use the [statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/conventions|the fixed-word conventions]].

Let the binary word have period p>=2 throughout the local window. Put
s equal to the number of ones in one period, choose M>=pn, set d=pn,
and define Phi with this M and the unchanged prefix C. The row equations
are T_(i,k)=Y^Phi(i-k), 1<=i<=n, 0<=k<=d. Write

    a=p(p-1)/2, b=p(p+1)/2, L=a n^2,
    alpha(l,h)=binom(pl+h+1,2)-binom(h+1,2)-ls,
    Z_i=Y^(-pi), e_(i,h)=Phi(i-h)-Phi(i),
    Q(Z)=product_(j=1)^n (1-Y^(pj) Z),
    Q_i(Z)=product_(j!=i) (1-Y^(pj) Z).

The exact periodic increment identity is

    T_(i,pl+h)=T_(i,h) Y^alpha(l,h) Z_i^l.       (PI)

For a row R, define its p vector-polynomial coordinates

    A_h(Z)=sum_l R_(pl+h) Y^alpha(l,h) Z^l.

Then TR=0 is exactly sum_h T_(i,h) A_h(Z_i)=0, for every i.
There are 1+n(p-1) explicit rows:

    R*:     R*_(pl)=Y^(L-alpha(l,0)) [Z^l]Q,
            all other entries zero;

    R^(i,h), 1<=i<=n, 1<=h<=p-1:
            R_(pl)   =-Y^(L+e_(i,h)-alpha(l,0)) [Z^l]Q_i,
            R_(pl+h) = Y^(L-alpha(l,h)) [Z^l]Q_i,
            all other entries zero.

For mixed rows l ranges from 0 to n-1; for R* it ranges from 0 to n.
Thus all rows fit support 0,...,pn. The Laurent notation in these
formulas is only notation: the resulting rows are integral polynomials,
as proved next. No evaluated content is removed.

### Polynomial integrality, degree, and coefficient height

For the coefficient of Z^l in Q or Q_i, every Y-exponent lies between

    p l(l+1)/2 and p l(2n-l+1)/2,

with a possibly stronger bound for the omitted-index polynomial Q_i.
Also

    -nh+h(h-1)/2 <= e_(i,h) <= h(h-1)/2.

For the pure row, the lower exponent after normalization is at least
L-a l^2+sl>=0. For the h-residue part of a mixed row it is at least
L-a l^2+(s-ph)l; since l<=n-1 and h<=p-1, this is at least a.
For its zero-residue part, the lower bound is at least

    a(2n-1)-n(p-1)=(p-1)^2 n-a >=0.

Thus all displayed divisions by powers of Y are exact in Z[Y].

The largest exponent in a coordinate is bounded by

    L+(pn+s)l-b l^2+(p-1)(p-2)/2.

Consequently every row has degree at most

    D_p(n,s)=a n^2+floor((pn+s)^2/(2p(p+1)))
                    +(p-1)(p-2)/2.                 (D)

Each coefficient of Z^l in Q has coefficients of one sign and coefficient
sum binom(n,l); Q_i gives binom(n-1,l). Multiplication by a monomial and
a sign leaves this unchanged. Every coordinate therefore has coefficient
l1 norm at most 2^n. In particular, after using each row's actual degree
D_R,

    r=9^D_R R(8/9) is integral,
    ||r||_infinity <= 9^D_p(n,s) 2^n.                (H_p)

There is no extra factor D+1 in (H_p): the coefficient-sum bound is
stronger than a coefficient-infinity bound. Every row belongs to the
actual full zero-one coefficient kernel for its rectangle. No claim is
made that it belongs to the separate selected dimension-60 module.

### Exact equations and full point span

For R*, (PI) gives Y^L T_(i,0) Q(Z_i)=0. For R^(j,h), the response is

    Y^L [-T_(i,0) Y^e_(j,h)+T_(i,h)] Q_j(Z_i).

It vanishes if i!=j because Q_j(Z_i)=0, and at i=j by the definition of
e_(j,h). This proves every polynomial row equation.

The same construction is independent over Q(Y), and remains independent
at Y=q=8/9. To see this, pass to the vector-polynomial coordinates A_h.
For each i, evaluation at Z_i kills every cardinal row with index j!=i
and kills the pure row. In each residue h>=1 it singles out the
coefficient of R^(i,h), times Q_i(Z_i)!=0. All cardinal coefficients in
a relation are therefore zero. The remaining pure row is nonzero.
At q the nodes q^(-pi) are distinct and none of these factors vanishes.

There are pn+1-n rows, precisely the dimension of the point kernel. Its row rank is n by L9978 whenever pn>=n+2; the remaining case n=1,p=2 has a single nonzero matrix row and hence the same dimension directly.
Thus, once the full point kernel has original-pair rank two, **some two
rows in this already paid family have independent original pairs**.
There is no small-r transversality inference and no rational-point lift
with an omitted denominator.

## Uniform native-content price

For the period-p rows of the preceding construction, keep L=p(p-1)n^2/2 and define

    K=(p-1)n, J=2pn+(p-1)(p-2).

Their coordinate profiles satisfy

    ord_Y R_k >= L-[(p-1)/(2p)]k^2-K,
    ord_Y R_k+Mk >= L-K,
    k^2-k+2 deg R_k <= d^2-d+J.                    (CP)

The first inequality follows by applying the smallest-subset exponent
bound to each of the two residue classes. For k=pl+h the correction to
the quadratic is at least -h l>=-K; for k=pl the term e_(i,h) is at
least -K. The second follows from M>=pn and l<=n or n-1. For the third,
the largest-subset bound gives, on the zero residue,

    k^2-k+2deg R_k
      <=2L+2pn l-p l^2+(2s-p)l+(p-1)(p-2),

and on residue h an additional h^2-h has the same bound. Since
2L+2pn l-p l^2<=d^2 and (2s-p)l<=pn, (CP) follows.

Every coordinate r_k has v3(r_k)>=2(D-deg R_k). Thus (CP) proves
integrality at the **uniform** exponent

    E'_R=E-2D+J.

Taking A'_R=3^E'_R P_r(z), B'_R=3^E'_R Q_r(z) is exact original-pair
native-content division. It gives, by L9979,

    max(|A'_R|,|B'_R|)<=5*2^n*3^(E+J)*q^(L-K).       (PH)

For precision, the first inequality of (CP), inserted into the first
tail coefficient, leaves a quadratic in k with coefficient 3/(2p).
Its minimum on 0<=k<=pn occurs at k=pn. Therefore

    v2(B'_R F_2-A'_R)
       >= V+[3(p-1)^2 n^2-9(p-1)n]/2.              (PV)

This argument keeps the integer row and all original prefix terms. It
does not assign the old V to a truncated polynomial or divide an
unproved lift. The exact per-row formulas (RP) are often stronger than
the uniform inequalities (PH),(PV).

## Cofinal exclusion through period nine

At M=18n, d=pn, the surplus supplied by (PH),(PV) is at least

    c_p n^2+b_p n+a_p,
    c_p=541.5-1.5p-(324+p)log2 3,
    b_p=160.5-1.5p-(106+3p)log2 3,
    a_p=7-log2 5-(p-1)(p-2)log2 3.                 (P9)

For every integer 2<=p<=9, c_p>0. The worst case is p=9, with

    c_9=0.2074872598...,
    b_9=-63.8000125959..., a_9=-84.0798281353....

For example the common lower bound
0.2074n^2-63.801n-84.08 is positive for n>=309 and diverges.
The decimal lower bound can be certified without floating arithmetic: 3^9616<2^15241 and 5^500<2^1161 give log2(3)<15241/9616 and log2(5)<1161/500. Substitution gives c_9>0.2074, b_9>-63.801 and a_9>-84.08. The resulting rational quadratic is positive at 309 and has positive successive differences for all larger integers. Every row in the full point basis is then paid at its true original-pair
price. The original image has rank two by L9978, unchanged by the exact
native-content rescalings. The fixed-rational-source integer argument
therefore proves that **no fixed eventually periodic coefficient word
of period at most nine is an eligible ramp source**. Period one is
included by using period two. For eventual periodicity, the local window
begins at M-d+1>=(18-p)n+1, so it eventually lies beyond the fixed
exceptional prefix, which is still retained in A and B.

This is a restricted source exclusion, not a proof of L528 or of the
original fixed-rectangle polynomial supplier for all these periods.
It is a proved replacement sketch with a fully repriced original
consumer. No rational source, periodic word, or finite prefix changes
between orders.

At multiplier five the same calculation retains q=8/25, 25^D and the full 5^E before exact native-content division. The leading surplus for M=alpha n is -(log2(5)-3/2)alpha^2+3alpha-(log2(5)+3/2)p+3/2. Under alpha>=p>=2 its maximum is 3/2-(log2(5)-3/2)p(p+1)<0. Thus the interpolation and rank are multiplier-independent, while the positive surplus uses the native-three arithmetic. Positive signed-three and quinary cycle controls are not excluded by this restricted binary-ramp source hypothesis.
