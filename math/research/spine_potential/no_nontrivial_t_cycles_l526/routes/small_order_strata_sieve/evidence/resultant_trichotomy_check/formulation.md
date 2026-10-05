---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/resultant_trichotomy_check/formulation
title: Probed formulation
desc: |
  The probed formulation, verbatim: exact Sylvester resultants of Phi_d
  against relation polynomials at d in {6,18,28}, the three-case
  classification, and the prime-divisibility law checked by polynomial
  gcd over F_p through p = 97.
tags: []
sources: []
created: 2026-07-31T16:10:51Z
updated: 2026-07-31T16:10:51Z
---

# Probed formulation

***

Use the route's cyclotomic toy systems Phi_d(T) = 0, d in {6, 18, 28}.
For relation polynomial R, compute the exact Sylvester resultant and
classify three cases: R = 0 (global), Res(Phi_d, R) != 0 (exceptional
primes divide the resultant), or R != 0 with Phi_d | R
(cyclotomic-degenerate). Include the recorded d = 6 witness
R = (T-1)(T^3+1) and
generic controls. Check for every prime p <= 97 that p | Res iff the
reductions have a common root over the algebraic closure, using exact
polynomial gcd over F_p. This is the univariate toy instantiation of
the published systems theorem; a first-run rational-root check was
rejected (resultants detect common roots over the closure) and the
preserved script uses the finite-field gcd.
