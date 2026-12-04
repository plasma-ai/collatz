---
name: theory/models_computation/sparse_transport/L8081_quotient_coset_lift_bounds
title: "L8081: Exact quotient selection with complete integer lift costs"
desc: "Exact quotient selection with complete integer lift costs."
tags: []
sources: []
id: "L8081"
statement: "Let K be an integer lattice in Z^N with an integer linear map Phi from K to Z^2 of rank q<=2, and let E=ker Phi. Suppose a congruence functional K to Z/mZ, m>=1, vanishes on E and its prescribed fiber a+K_0 in K is nonempty. Choose full bases of E and Phi(K), with integer lifts of the latter. Orthogonal projection off span(E) reduces the fiber to a rank-q lattice coset. If delta is its exact Euclidean distance from zero and R_E^2 is one quarter of the sum of squared Gram--Schmidt lengths of the chosen E basis, every full representative has l1 norm at least ceil(delta), and an explicitly lifted representative has l1 norm at most ceil(sqrt(N(delta^2+R_E^2))). Replacing delta^2 by the corresponding projected lattice covering bound gives a uniform coset bound. For q<=2 the distance is computed exactly by one-dimensional rounding or Gauss reduction and four second-coordinate candidates. The zero-rank case has only homogeneous congruence value. No uniform bound on delta or R_E as the input grows is asserted."
status: "proved"
tier: 0
depends_on: ["L8080", "L8079"]
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T21:37:56Z
---

# L8081: Exact quotient selection with complete integer lift costs

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L8081_quotient_coset_lift_bounds/_proof|_proof]]: Complete author proof with its exact scope.

***

Let K be an integer lattice in Z^N with an integer linear map Phi from K to Z^2 of rank q<=2, and let E=ker Phi. Suppose a congruence functional K to Z/mZ, m>=1, vanishes on E and its prescribed fiber a+K_0 in K is nonempty. Choose full bases of E and Phi(K), with integer lifts of the latter. Orthogonal projection off span(E) reduces the fiber to a rank-q lattice coset. If delta is its exact Euclidean distance from zero and R_E^2 is one quarter of the sum of squared Gram--Schmidt lengths of the chosen E basis, every full representative has l1 norm at least ceil(delta), and an explicitly lifted representative has l1 norm at most ceil(sqrt(N(delta^2+R_E^2))). Replacing delta^2 by the corresponding projected lattice covering bound gives a uniform coset bound. For q<=2 the distance is computed exactly by one-dimensional rounding or Gauss reduction and four second-coordinate candidates. The zero-rank case has only homogeneous congruence value. No uniform bound on delta or R_E as the input grows is asserted.

**Dependency roles.** The general quotient argument is elementary. [[theory/models_computation/sparse_transport/L8080_saturated_window_deflation/_index|L8080 identifies the complete exact-zero lattice in the stated window application]]. [[theory/models_computation/sparse_transport/L8079_prescribed_past_residue_coset/_index|L8079 supplies its prescribed-residue fiber and source-height consumer]].
## Standing and verification

Complete author-recorded proof, tier 0. No independent review or formal
verification is asserted. The [proof](_proof.md) supplies the general
argument; the finite checks do not supply an asymptotic rate.

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/window_quotients/_index|The exact evidence reconstructs full integer lattices, fixed sources and arithmetic controls]].

## Roadmap

No obligation remains for this stated finite construction or identity.
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/affine_quotient_selection|The source-specific selection sketch retains the missing all-height rate and full positive exits]].
