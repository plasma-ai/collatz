---
name: theory/spine_potential/paid_excursion/L11419_short_span_suffix_rounding/_proof
title: "L11419: Proof"
desc: "A robust real positive point in a short integer kernel span gives an explicit integer height bound without clearing the real point denominator."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# L11419: Proof

***

Coordinate rounding gives |n_i-Ta_i|<=1/2. Since every b^(i)
kills all the original rows, so does c, and for every j

    |L_j(c)-T L_j(v)|<=E_j<T L_j(v).

Hence all suffixes are positive. The coefficient error satisfies

    ||c-Tv||_infinity<=R.

Also |L_j(b)|<=||b||_infinity/(1-beta), so
T<=R/((1-beta)eta)+1. Combining these inequalities proves the
height bound. For an unnormalized point use eta=min L_j(v)/||v||
and rescale before choosing T. A large coordinate a_i is harmless:
its rounding error, not its size or denominator, enters the estimate.

Divide c by its positive coefficient gcd. Its signs are unchanged and
its height can only decrease.
[[theory/spine_potential/paid_excursion/L11418_integer_suffix_conic_selection/_index|L11418 recovers the primitive conic object and pays its original and endpoint]].
The stated asymptotic hypotheses give height exp((a+b)h+o(h));
L11418's rate consumer applies. No such joint estimate is supplied here.

The real point must belong to the selected span. For any c, polynomial
division and the literal native recurrence give the exact identity

    S_0(c)/rho^K=Z_0 L_0(c)
       +((p-q)/p)sum_(j<K)e_j beta^j L_(j+1)(c).

If every selected b^(i) has S_0=0, the nonnegative weights
w_0=Z_0>0 and w_(j+1)=((p-q)/p)e_j beta^j annihilate all their
suffix vectors and exclude a positive-suffix direction in that span.
This applies to a binary zero-source direction as well as to the
full-alphabet positive ceiling control. Merely knowing that the full
kernel has a positive point does not repair an unsuitable short span.

The strict-margin hypothesis is sufficient, not a claim that every
finite feasible cone has a strict point at a useful width. The result
also says nothing about the height of a complete lattice basis.
