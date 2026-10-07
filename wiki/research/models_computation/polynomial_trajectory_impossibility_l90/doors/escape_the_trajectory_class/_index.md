---
name: research/models_computation/polynomial_trajectory_impossibility_l90/doors/escape_the_trajectory_class
desc: |
  Dormant door: the residual gap outside the exactly bounded killed
  class — non-integer growth exponents, super-polynomial forms,
  polynomial pieces keyed on unbounded 2-adic data (not a
  finite-modulus form), lexicographic/ordinal-valued targets, and
  measures whose trajectories do not factor through Q>=0. Surviving
  per-step or MS boundary shapes must consume data no fixed modulus
  captures (unbounded 2-adic keying, for one), genuine
  non-polynomial growth, or values that do not factor through Q>=0;
  no candidate is formulated to decision-ready shape.
tags: []
sources: []
status: dormant
created: 2026-07-23T18:25:00Z
updated: 2026-10-07T21:11:07Z
---

# research/models_computation/polynomial_trajectory_impossibility_l90/doors/escape_the_trajectory_class

[[research/models_computation/polynomial_trajectory_impossibility_l90/doors/_index|..]]

***

**Dormant** (nothing is wrong; nobody has pushed).

**What survives the kill.** The claim's boundary is exact: one
fixed modulus, finitely many residue classes, polynomial pieces of
bounded degree, values factoring through Q_{>=0}. Everything
outside remains live; the known shapes are:

- Non-integer growth exponents (t(n) ~ n^alpha, alpha not in N)
  and exponential or otherwise super-polynomial forms.
- Polynomial pieces keyed on unbounded 2-adic data — e.g.
  coefficients keyed on v_2(n + 1) with unboundedly many keys.
  This is NOT a finite-modulus form, and the proof's three uses of
  finiteness (degree multiset, lambda extrema, endgame class
  count) all fail for it. The chain families n = -1 (mod 2^j) are
  exactly the high-v_2(n+1) classes, so this shape sits closest to
  the proof's own machinery.
- Lexicographic and ordinal-valued targets: pairs (affine or
  polynomial in n, then 2-adic data) under lexicographic order, and
  W beyond order-embeddable-in-Q generally.
- Measures whose trajectories do not factor through Q_{>=0} with
  W's order agreeing on the values — the factoring proviso is
  carried in-statement and is a genuine boundary, not a
  convenience.

**Why the door matters.** Through K3' the same boundary shapes the
macro-step search: MS boundary trajectories must be
non-POLYNOMIAL, so a surviving certificate's boundary trajectory
lies outside the killed class: one of the shapes above, or another
form no fixed modulus captures. A push on this door means
formulating one of these shapes to decision-ready form (a finite
parameterization with a soundness argument) and running the
corresponding harness; none exists at that standard.
