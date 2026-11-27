---
name: theory/models_computation/fixed_source_rigidity/L11321_integral_type_refinement/_proof
title: "L11321: Integral type-refinement lifts — proof"
desc: "An exact feature-lattice order controls a new class split without pricing the joint useful quotient."
tags: []
sources: []
created: "2026-10-30T03:38:30Z"
updated: 2026-10-30T03:49:24Z
---

# L11321: Integral type-refinement lifts — proof

***

Let g_j in Z^k be the individual feature at position j and let
m_a=sum_(j in I_a)g_j. An old type-constant coefficient vector c gives
an exact contact precisely when sum_a c_a m_a=0.

For a refined row, use its coefficient on I_0 as the old coefficient
on I, and write delta for the coefficient on I_1 minus that on I_0.
Its contact equation is

    sum_a c_a m_a+delta v=0.                         (1)

If v is outside span_Q L, (1) forces delta=0, and the refined contact
is exactly an old contact. Splitting adds one variable and one rank,
so the kernel dimension does not change.

If v belongs to span_Q L, the subgroup {b in Z:b v in L} is nonzero:
clearing one rational expression of v in the integer generators supplies
such a b. Hence it is dZ for a unique d>=1. Equation (1) says d divides
delta. Conversely, choose integers x_a with sum_a x_a m_a=d v. The row

    lambda=d 1_(I_1)-sum_a x_a 1_(I_a)

has zero feature sum and child difference d. The difference map from
the refined contact lattice onto dZ is therefore surjective, with the
old contact lattice as its kernel. This is an exact integral statement;
a rational right inverse alone would not identify d.

For child coefficients u,u+delta, their contribution to the l1 norm is

    |I_0||u|+|I_1||u+delta|
    >= min(|I_0|,|I_1|)(|u|+|u+delta|)
    >= min(|I_0|,|I_1|)|delta|.

Every other class contributes nonnegatively. A nonzero delta has
absolute value at least d, proving the stated lower bound. It concerns
this one split, not old directions or simultaneous combinations.

## Exact construction and source price

A unimodular row-Hermite reduction of [M|I_t], where M has rows m_a,
retains both a Z-basis of L and expressions for that basis in the old
rows. Write v in this basis over Q. Independence makes the coordinates
unique, and d is their least common denominator. The identity block
then gives the integers x_a without multiplying unrelated denominators.
This also handles v=0, with d=1.

For the scalar recurrence q y_(j+1)=p y_j+(p-q)e_j, take
 g_j=(e_j,...,e_(j+k-1)). If the full prefix through R+k belongs to
one positive integer and gcd(p,q)=1, summing its k-step identities gives

    q^k sum_j lambda_j y_(j+k)=p^k Phi,
    Phi=sum_j lambda_j y_j.

Thus q^k divides Phi. This does not force Phi to be nonzero. For the
unchanged chart y0=(a n+b)/h put C_j=q^j y_j-p^j y0. Then

    alpha=sum_j lambda_j p^j q^(R-j),
    Gamma=sum_j lambda_j C_j q^(R-j),
    (A,B)=(a alpha,b alpha+h Gamma),
    A n+B=h q^R Phi.

For Phi nonzero, let g=gcd(A,B), W=sum_j |lambda_j|y_j. When q is a
power of two, the guaranteed conductor and complete state price obey

    K=(R+k)log2(q)+v2(h)-v2(g),
    P=h q^R W/g,
    P/2^K=odd(h)W/(odd(g)q^k).

Actual extra valuation requires its own numerator check. A shifted
start also retains its p^m factor and every earlier carry. No short-row
bound, usefulness guarantee or source-uniform threshold is asserted.

The [[research/models_computation/source_arithmetic_tools/rigidity/type_refinements/lifts|finite split and joint-lattice examples]]
show why the new-direction lower bound is not a bound on the joint
useful optimum.
