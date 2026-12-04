---
name: theory/models_computation/sparse_transport/L8081_quotient_coset_lift_bounds/_proof
title: "Exact quotient selection with complete integer lift costs \u2014 proof"
desc: "Complete author proof with its exact scope."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: "2026-10-27T00:00:00Z"
---

# Exact quotient selection with complete integer lift costs — proof

**Dependency roles.** The general quotient argument is elementary. [[theory/models_computation/sparse_transport/L8080_saturated_window_deflation/_index|L8080 identifies the complete exact-zero lattice in the stated window application]]. [[theory/models_computation/sparse_transport/L8079_prescribed_past_residue_coset/_index|L8079 supplies its prescribed-residue fiber and source-height consumer]].

## Complete quotient coordinates

Let e_i be an integer basis of E and f_j integer lifts of a basis of
Phi(K). Every element of K differs from a unique integer combination
of the f_j by an element of E. Thus e_i,f_j form a full basis of K.
Projection P onto span(E) perpendicular inside span(K) sends the f_j
to a rank-q lattice basis. Because the congruence functional kills E,
the prescribed fiber projects to a lattice coset, and every point of
that coset has an integer lift to the original fiber.

For q=0 the functional on K is zero. In the application the prescribed
residue is nonzero, so the fiber is empty. A nonempty homogeneous
fiber contains zero and has the asserted zero-distance bound.
For q=1 or 2, ordinary integer congruence elimination produces a full
basis of the homogeneous projected lattice and a representative.

For every full representative c,

    ||c||_1 >= ||c||_2 >= ||P c||_2 >= delta.             (1)

Since the first norm is an integer, its lower bound is ceil(delta).

## Exact distance in rank at most two

Rank one is nearest-integer rounding along its single basis vector.
In rank two, use exact rational dot products to Gauss-reduce a basis
g_1,g_2, so ||g_1||<=||g_2|| and
|<g_1,g_2>|<=||g_1||^2/2. Gram--Schmidt gives

    ||g_2*||^2 >= (3/4)||g_1*||^2.

Nearest-plane rounding of the target produces squared radius r^2
at most (||g_1*||^2+||g_2*||^2)/4, strictly less than ||g_2*||^2.
Any closer lattice point must have its second coefficient within
one of the target's second Gram--Schmidt coordinate. The four
integers from floor(alpha)-1 through floor(alpha)+2 include all
possibilities. For each, the nearest first coefficient minimizes
the remaining one-dimensional distance. The least of these exact
rational squared distances is delta^2.

This is a closest point for the projected Euclidean problem, not
necessarily for the original l1 problem.

## Integer lift and covering cost

Lift a minimizing projected point by the f_j. Reduce its E component
by nearest-plane rounding in the e_i. The resulting c remains in the
prescribed integer fiber; its two orthogonal components satisfy

    ||c||_2^2 <= delta^2+R_E^2,
    R_E^2=(1/4)sum_i ||e_i*||^2.

Cauchy--Schwarz gives the upper bound in the statement. If g_j is
any basis of the projected homogeneous lattice, nearest-plane
rounding also gives delta^2<=R_Q^2=(1/4)sum_j||g_j*||^2. Thus

    ||c||_1 <= ceil sqrt(N(R_Q^2+R_E^2)).                (2)

The lift cost R_E is indispensable. A closest projected point can
have a worse integer lift than a slightly more distant point.

For the window lattice of L8080, choose e_i=(BX-A)h_i from a full
basis h_i of the smaller kernel. Multiplication by BX-A has Euclidean
operator norm at most A+B. Comparing each projected distance to the
image of the preceding smaller-kernel span gives

    R_E^2 <= ((A+B)^2/4)sum_i ||h_i*||^2.                (3)

This is an exact reduction, not a uniform estimate of its right side.
The integer-lattice construction of L8079 supplies the nonzero past
residue fiber. Every selected actual form must still pay the complete
original-source height in that result.
