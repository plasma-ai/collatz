---
name: theory/g1_tower/L3305_full_source_odd_fiber_lift/_proof
desc: Smith reduction and odd rational approximation in the full source kernel prove the quotient-cost identity.
created: 2026-10-27T20:02:51Z
updated: 2026-10-27T20:02:51Z
---

# theory/g1_tower/L3305_full_source_odd_fiber_lift/_proof

All coordinates refer to the same integral source basis. Write row vectors
on the left, so the image of x is xI. The graph G is injective over the
reals, and C(x)=||xG||_1 is a norm. The dyadic bank value is a linear
functional on this source, extended to coefficients in Z_2.

## Odd particular sections and the full kernel

Integer Smith reduction of I shows that

$$
  (\mathbb Z_2^r I)\cap\mathbb Z^k
    =(\mathbb Z_{(2)}^r I)\cap\mathbb Z^k,
$$

where Z_(2) denotes rational numbers with odd denominators. Indeed each
nonzero Smith factor imposes only its power-of-two divisibility condition
on an integral target h over Z_2. Dividing the transformed target by the
Smith factors therefore gives rational coordinates with odd denominators.
Undoing the integral unimodular changes gives x0 in Z_(2)^r with x0 I=h.

The affine real fiber xI=h is closed and nonempty. The norm C is coercive,
so it has a minimizer x*. Choose an integral row matrix N whose rows form
a rational basis of ker(I). They span the real kernel too. Thus
x*=x0+tN for a real vector t.

Vectors with a common odd denominator are dense in the real coordinate
space: for arbitrarily large odd q, round each qt_j to an integer.
Choose such t' with

$$
  \|(t'-t)NG\|_1<\epsilon.
$$

Then x=x0+t'N has only odd denominators, xI=h, and
C(x)<C_R(h)+epsilon. Clear a positive common odd denominator d. The
actual integral source s=dx has image dh and C(s)/d=C(x). Conversely any
integral s with sI=dh gives a real point s/d in the fiber, so
C(s)/d >= C_R(h). These inequalities prove the asserted infimum.

## Precision and actual content

Suppose each basis row has bank value in 2^V0 Z_2. Every coefficient of x
lies in Z_2, so x and s=dx retain that value order. Let g=gcd(h), with
the gcd positive. The full image gcd of s is exactly dg. Dividing by it
gives primitive precision at least V0-v2(g), because d is odd, and cost
C(x)/g. No common factor is estimated or omitted in this argument.

The conclusion concerns one nonzero image. It does not assert that its
affine form is nonzero at a specified integer. It also does not permit
infinite raw source height when a separate problem imposes a raw height
cap. All coefficient cost in G remains charged before division.

Exact attainment can fail. Let E(x,y)=x and
C(x,y)=|x|+|x-2y|. The real minimum over E=1 is 1, attained only at
(1,1/2). This point is not in Z_(2)^2. For every positive odd d, the
actual integral row (d,(d-1)/2) has image d and normalized cost 1+1/d.
Thus the infimum is 1 but no odd lift attains it.

## Two-row specialization and finite-index restrictions

For a nonsingular two-row image I, choose an integer basis H of
M=(Z_2^2 I) intersect Z^2. The rational matrix R=HI^(-1) has only odd
denominators. If d clears them, S=dR is integral and

$$
  SI=dH,\qquad SG=dRG.
$$

These are actual source combinations, and the entire inverse graph RG
is paid. Subsequent unimodular row reduction must act on the source,
image and graph together. When the source has higher rank, restricting
to such a section can miss improvements along ker(I).

More generally, let a homogeneous row precision satisfy
V(as)=V(s)+v2(a), and let Gamma' be a finite-index sublattice of Gamma.
Some positive integer a sends all Gamma into Gamma'. Multiplication by a
preserves each primitive image, C(s)/gcd(E(s)), and
V(s)-v2(gcd(E(s))). Thus finite homogeneous congruence filters do not
change the possible normalized primitive data. This conclusion does not
cover exact equations, primitive-unit conditions, or raw height caps.

## An exact two-dimensional norm coordinate

For two independent source rows, let r,s be the rows of I^(-1)G. Choose
a weighted median alpha of r_j/s_j, with weights |s_j| and the zero
s_j terms omitted. The one-sided derivatives of the sum of absolute
values show that alpha minimizes ||r-alpha s||_1. Put
A=||s||_1 and B=||r-alpha s||_1>0. Then

$$
 \frac{B|u|+A|v+\alpha u|}{3}
 \leq\|ur+vs\|_1\leq B|u|+A|v+\alpha u|.
$$

The upper bound is the triangle inequality. Minimality gives the lower
bound B|u|; the reverse triangle inequality gives
A|v+alpha u|-B|u|. For x,y nonnegative,
max(x,y-x)>=(x+y)/3. Rational r,s admit a rational median. Its ordinary
height and dyadic source denominators still have to be paid.

These arguments use no sign or multiplier restriction. Their application
to a literal source must retain its actual bank, original prefix and
every cyclic root. Ordinary positive integrality enters only at the
subsequent nonzero-value comparison.
