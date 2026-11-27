---
name: theory/spine_potential/paid_excursion/L11413_positive_difference_price_obstruction/_proof
title: "L11413: Proof"
desc: "Exact increasing binary-window scores rule out every positive-difference filter that could meet the slab price at four stated parameter choices."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# L11413: Proof

***

Put s_j=(e_j,...,e_(j+h-1)). The condition R_i((x-1)b)=0 for
i<h is exactly sum_j b_j(s_(j+1)-s_j)=0. If every supported
column has w.(s_(j+1)-s_j)>0, this is impossible for nonzero b>=0.

The word construction is finite and exact. With old=e_j, n the
number of current ones and M the sum of their positions, expansion
of the quadratic weights gives score increments

    Delta_0=old-(Ah+1)n+2AM,
    Delta_1=Delta_0+Ah+h-1.

The retained integer algorithm chooses zero when Delta_0>0, otherwise
one when Delta_1>0, and stops otherwise. Independently recomputed
prefix sums of e_j, j e_j and j^2 e_j evaluate every sliding score
and verify the increments. The exact lengths are

| h | K |
| --- | --- |
| 32 | 166 |
| 128 | 2326 |
| 1024 | 135546 |

The executable witness in the linked evidence is this deterministic
algorithm, including every endpoint and an independent moment check.
It verifies all positive increments and the stopping condition, not
maximality over other weights or words.

Thus every admissible b must have some integer b_j>=1 at j>=K.
Consequently

    c(rho)=(rho-1)sum_j b_j rho^j >= (rho-1)rho^K.

Exact integer comparison verifies, for each of the four displayed rows,

    2(p-q)p^K >= q^(h+K+1).

This implies 2c(rho)>=q^h. Since Z_0+1>=2, the real term alone
prevents the strict slab of
[[theory/spine_potential/paid_excursion/L11408_finite_binary_slab_and_carry/_index|L11408]].
Any further coefficients have nonnegative contribution to c(rho),
so adding arbitrarily many columns does not repair this filter class.

These are moving finite words. Each admits a positive finite original
by its usual residue class, but no infinite positive admission is
asserted. They begin with h zeros, so c=1 is a different positive
relation; the theorem does not refute all positive-source filters.
Nor does it refute useful subsequences of windows at a fixed source.
The repair replaces the restricted factor x-1 by qx-p together with
an independent positive constant, and retains primitive cancellation.
