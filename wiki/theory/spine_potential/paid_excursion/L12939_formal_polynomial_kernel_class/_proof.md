---
name: theory/spine_potential/paid_excursion/L12939_formal_polynomial_kernel_class/_proof
title: "L12939: Proof"
desc: "Formal polynomial transport has the linear source image."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# L12939: Proof

***

For shortcut T(x)=x/2 at even x and (3x+1)/2 at odd x, fix one
positive integer m. Put X_n=T^(4n)(m), O_n equal to the number of odd steps
before time 4n, p_n=3^(O_(n+1)-O_n), and

    16X_(n+1)=p_n X_n+b_n,  Y_n=X_n/3^O_n,  g_n=b_n/3^O_(n+1).

The full linear carry matrix at height h and width K has raw entries

    Araw_(i,j)=b_(i+j)3^(O_(i+K+1)+O_j-O_(i+j+1)), i<h, j<=K.

Dividing each row by its full nonzero integer gcd gives A(h,K); a zero row
remains zero. These equations are equivalent to sum_j c_j3^O_j g_(i+j)=0.
The original linear value is phi(c)=sum_j c_jX_j, with endpoint X_(h+K).

The coefficient stopping time sigma(m) is the first u>=1 with 3^o_u<2^u.
A positive coefficient survivor means sigma(m)=infinity. Every local word,
state and endpoint below belongs to this same original.

Put

    Z_j(i)=3^O_j Y_(i+j), d_(i,j)=3^O_j g_(i+j),
    16 Z(i+1)=Z(i)+d_i.

For arbitrary rational translations d_i, let A denote any integer row
clearing of their row matrix; the following linear algebra does not require
the Collatz specialization.

Let P be a homogeneous polynomial of degree d with integer coefficients.
If P(z+d_i)=P(z) as a polynomial identity for every i<h, then P is a
polynomial in the linear forms of Lambda=ker_Z A. Indeed invariance under
one translation implies invariance under its integer multiples; polynomial
identity in that multiple gives invariance under the rational line. Repeat
for all rows. Since Lambda is saturated, a Z-basis of its row forms extends
to a unimodular coordinate system. In those coordinates P depends only on
the Lambda coordinates and still has integer coefficients.

Consequently:

- In degree2 the formal space is Sym^2(Lambda_Q), of dimension r(r+1)/2
  when rank Lambda=r.
- If phi(Lambda)=N Z, the additive group of original values of degree-d
  formal invariants is exactly N^d Z. Every value is a multiple of N^d;
  a linear form of source N exists by Bezout, and its dth power attains N^d.
- The existence of this invariant space supplies no source-nonzero height
  bound. Combinations can improve a chosen height, but do not introduce
  a new original image or a new independent transport mechanism.
A saturated subgroup of Z^(K+1) is a direct summand: Smith normal form
has all its nonzero invariant factors equal to 1. Thus the unimodular extension
used in the argument is integral. After this coordinate change, translations
span precisely the complementary rational coordinate space. A polynomial
invariant under each rational translation has no dependence on those
coordinates in characteristic zero, which proves the claimed integral ring
description, not just equality of rational dimensions.
