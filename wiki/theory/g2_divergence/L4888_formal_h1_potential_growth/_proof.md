---
name: theory/g2_divergence/L4888_formal_h1_potential_growth/_proof
title: "Logarithmic bursts with polynomial valley multipliers"
desc: "An explicit block construction, complete depth bounds, reciprocal summability, and lower bounds on every late potential."
tags: []
sources: []
created: 2026-10-28T06:41:53Z
updated: 2026-10-28T06:41:53Z
---

# Logarithmic bursts with polynomial valley multipliers

***

All arguments have author standing. Use the definitions of the
[statement](_index.md), with clocks starting at zero.

## The word and its valleys

Let J=256, alpha=log_2(3/2), and, for j>=1, define

    R_j=j+J,
    ell_j=floor((1/2)log_2 R_j),
    B_j=sum_(i<=j)ell_i,
    z_j=floor(alpha B_j-2log_2(R_j/J)), z_0=0,
    b_j=z_j-z_(j-1).

Take

    w=1^ell_1 0^b_1 1^ell_2 0^b_2 ... .           (1)

Here ell_j>=4 and is nondecreasing. The difference of the expressions
inside the two floors defining b_j is

    alpha ell_j-2log_2(R_j/(R_j-1)).

It exceeds one: alpha>1/2 and
2log_2(257/256)<1, with the latter term decreasing thereafter.
The floor difference therefore gives

    1<=b_j<=alpha ell_j+1.                        (2)

Thus each displayed run is maximal and finite. Let v_j be the clock
following block j, and put v_0=0. Exactly B_j ones and z_j zeros
have occurred there. The floor defining z_j gives

    P(v_j)=(3/2)^B_j/2^z_j,
    (R_j/J)^2<=P(v_j)<2(R_j/J)^2.                (3)

Inside block j the multiplier first increases and then decreases.
Its minimum is one of the endpoint valleys, hence is at least
(R_j-1)^2/J^2. This proves P(t)->infinity. The block length is
O(log R_j), so

    sum_t 1/P(t) <= sum_j O(log R_j)/(R_j-1)^2
                 < infinity.                    (4)

The finite initial valley causes no difficulty. Every F(t) is finite
by (4).

## Complete H1 envelope

At a clock in the one-part of block j, let r be the number of ones
remaining. The current run and the next run supply scores

    3r, 3ell_(j+1)-2(r+b_j).

The maximum is at least their convex combination with weights 2/5
and 3/5. By ell_(j+1)>=ell_j and (2), it is at least

    (9/5)ell_j-(6/5)b_j
      >=((9-6alpha)/5)ell_j-6/5.                 (5)

At a clock in the zero-part, the next run has delay at most b_j and
supplies at least

    3ell_(j+1)-2b_j >= (3-2alpha)ell_j-2.        (6)

Both lower bounds tend to infinity. They cover every sufficiently
late clock, proving D(t)->infinity, not just an unbounded subsequence.

Every D(t) is finite. The number of the block containing a future
clock is at most that clock plus one. Its one-run length is therefore
O(log(t+u+J)); the score 3d(t+u)-2u tends to minus infinity as
u tends to infinity for fixed t. A finite initial set of clocks has
finite depths, so its supremum is finite.

## Potential debt on the whole tail

Fix t in block j, including its final valley. There are at least R_j
future valleys with their R-index between R_j and 2R_j. By (3),
each of their multipliers is at most 8R_j^2/J^2, whereas
P(t)>=(R_j-1)^2/J^2. Each contributes at least 1/32 to F(t),
since R_j>=2. Hence

    F(t)>=R_j/32.                                (7)

In particular F(t)->infinity. At the start tau_j=v_(j-1) of the
one-run, ell_j<=(1/2)log_2 R_j. For any fixed A>1/2,

    F(tau_j)/2^(ell_j/A)
      >=R_j^(1-1/(2A))/32 -> infinity.           (8)

This proves every clause of the statement. It also permits any fixed
multiplicative constant in front of the exponential debt.

## Real affine shadows and the ordinary-source boundary

For context, prescribe the branches Z'=(3/2)Z at a one and
Z'=(Z+1)/2 at a zero, starting from an irrational Z_0>1.
Their exact composition is

    Z_t/P(t)=Z_0+sum_(u<t, w_u=0)1/P(u).

All Z_t-1 are positive, tend to infinity, and have finite positive
normalized completion by (3)-(4). At two distinct clocks the rational
coefficients P(t) of Z_0 differ: equality would require a nontrivial
equality of a power of two and a power of three. Their constant terms
are rational, so irrational Z_0 prevents repeated values.

The prescribed labels are formal branches. They are not parities of
ordinary integers. Finite word prefixes have ordinary realizations,
as replayed in the evidence, but their least sources vary with the
horizon. No positive ordinary realization of the infinite word is
provided, nor is the simultaneous bounded-lag half-source relation.
