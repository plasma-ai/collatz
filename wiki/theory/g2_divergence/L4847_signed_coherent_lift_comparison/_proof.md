---
name: theory/g2_divergence/L4847_signed_coherent_lift_comparison/_proof
title: "Proof of L4847"
desc: "Author proof of L4847 with its exact quantifiers and limitations."
tags: []
sources: []
created: 2026-10-28T02:51:41Z
updated: 2026-10-28T02:51:41Z
---

# Proof of L4847

***

For source9,N6 the augmented slopes are

    b=(64,96,48,72,108,162).

The ordered tuple multisets(0,0,4) and(1,1,2) have time sum4 and spatial
sum35, but b sums236 and240. Exact enumeration with multinomial
multiplicities gives A_2=B_2=66 and A_3-B_3=18. Full pd follows directly
from the terminal13: all future depths are at most1. The other finite
hypotheses follow from the displayed prefix and its count4 odd,2 even.

Put Y=|F|^2 and Y^sharp=|F^sharp|^2. The finite identity

    z/(1+z)=z-z^2+z^3-z^4/(1+z)

and 0<=Y,Y^sharp<=N^2 imply, when rho_2=0,

    W_lambda(Y)-L_(N,lambda)
      >=lambda^3 rho_3-lambda^4 N^2 A_3.                  (1)

At lambda4^-6 this is4653/35184372088832>0. For source27,N26,
the complete-orbit check gives terminal167 of depth3 and full pd,
the packet counts18,7,1, and the moments stated on the card. Formula(1)
at lambda4^-8 gives38147543/2305843009213693952>0. This finite identity
requires no infinite-series rearrangement.

## The useful-scale integral

In F_6^sharp set w=u v^6,z=v^2,h=s w^3 and remove the common monomial
w v^6. The map of the two spatial tori has integer determinant2 and is
surjective, hence preserves Haar measure; the time shear does too. The
resulting polynomial is

    P(h,w,z)=w^8 z^2+h w^10 z^3+h^2+h^3 w+h^4 w^4+h^5 w^10.

Setting z=1 gives the original two-torus polynomial, after the same
time/space shear. The three angular degrees are5,10,3. To bound a tensor
trapezoid rule, extend D=|P|^2 as the Laurent polynomial P P^*, where the
star reverses its exponents and conjugates coefficients. When one angular
variable is shifted by iy, the real part of each paired Fourier term
acquires a factor cosh(delta y). With degree d and |y|<=3/(10d),

    Re D>=-36[cosh(3/10)-1],
    Re(1+D/4)>=1-9[cosh(3/10)-1]>=110/191>1/2.

The last inequality follows from
cosh(3/10)-1<=sum_(j>=1)[(3/10)^2/2]^j=9/191.
Thus H=1/(1+D/4) is analytic with modulus at most2 in each such strip,
uniformly in the other real angular variables. Contour shifting bounds
its kth Fourier coefficient by2 exp(-|k|3/(10d)). Summing the nonzero
multiples of the grid size L bounds the one-variable trapezoid error by

    4/(exp(3L/(10d))-1).                                (2)

The same estimate applies to1-H, whose constant is integrated exactly.
Telescope the tensor averaging operators to add the three errors. The
comparison uses a256 by512 by128 grid, and the original uses its z=1
two-dimensional slice. Finite rational Taylor sums bound the exponential
in(2) from below. The resulting errors satisfy

    E_original<171/10^8,
    E_comparison<1276/10^8.

## Phase and arithmetic enclosures

All three grid sizes divide512. Each monomial value is consequently a
lookup of one512th root, with its phase index computed exactly using
integers. The root table is enclosed without a transcendental library:
Machin's identity pi=16 atan(1/5)-4 atan(1/239), with60-term alternating
rational series, gives a dyadic interval of width2^-100 for pi. On the
first quadrant,20-term alternating rational sine/cosine series enclose
each phase; quadrant symmetry gives the entire table. The code checks
that rounding each component to binary64 incurs absolute error at most
epsilon=2^-52, including the phase enclosure.

Five additions give each component of P an error at most32epsilon.
Since each true component has magnitude at most6, the squared-modulus
error, including its three arithmetic operations, is below1024epsilon.
The real integrand y/(4+y) has derivative at most1/4. Its pointwise
binary64 evaluation error is below2^-40. Even a sequential summation of
all2^24 nonnegative grid values contributes less than2^-28 to a mean;
pairwise summation is covered by the same larger bound. All intermediate
quantities are bounded and all denominators are at least1. The declared
model is ordinary IEEE754 binary64 arithmetic, with rounding to nearest.

A further allowance10^-7 covers both grid means and their subtraction.
The computed grid difference G satisfies the exact rational comparison

    G>17159/10^7.

Combining it with the two analytic errors and the arithmetic allowance
yields

    W_(1/4)(Y)-L_(6,1/4)
      >17159/10^7-171/10^8-1276/10^8-1/10^7
      =170133/10^8>1/600.

The checker recomputes the root enclosures, tensor means and all error
bounds. No cached quadrature value or statistical sample supplies the
sign. This is an author certificate; the mathematical bridge and its
arithmetic model have not received an independent examination.

## Scope

Since lambda N=3/2, the counterexample also defeats the repair that asks
for favorable comparison only at lambda N>=1. It does not exclude one
source-dependent allowance across infinitely many cuts. The original
initial monomial and every successor are fixed. The extra phase remains
only a comparison whose signed difference is retained. The wrong sign
must be amortized jointly with the packet reset and joining; it is not
evidence that the analytic construction is exhausted.
