---
name: shaik_2026_positive_density_every_rate/theorem_i_2
title: 'Theorem I.2: every fixed target coprime to three'
desc: |
  For every positive y with 3 not dividing y there is an effectively defined
  d_y > 0 such that, for every c > 3/log(4/3), the starts reaching y within
  c log x ordinary steps have lower natural density at least d_y, whatever
  the orbit does after y.
tags: []
sources:
- Idris Ali Shaik, Positive density of Collatz convergence at every rate above
  3/log(4/3), Hexagon preprint hexagon:2610.00523, version 1, Theorem I.2.
created: 2026-11-02T19:52:09Z
updated: 2026-11-02T19:52:09Z
---

# Theorem I.2: every fixed target coprime to three

[[shaik_2026_positive_density_every_rate/_index|Source digest]]

***

## Statement

With the ordinary map, the hitting time τ_y and natural logarithms of
[[shaik_2026_positive_density_every_rate/theorem_i_1|Theorem I.1]], write
G_c(y) = {x ≥ 1 : τ_y(x) ≤ c log x} and c_0 = 3/log(4/3). For every positive
integer y with 3 ∤ y there is an effectively defined d_y > 0 such that the
lower natural density of G_c(y) is at least d_y for every c > c_0 (page 2).
The constant is fixed before c, and the estimate holds whatever the orbit
does after it reaches y, so y may lie on a cycle.

The restriction on y is exact: a multiple of 3 is reached only from its
doublings, a set of density zero. Since the predecessor sets of two targets
neither of which reaches the other are disjoint, no positive constant can be
uniform over all admissible targets (page 2).

## Proof and read status

The fixed-target root construction and its one-period refinement
(D.oneperiodscore) supply the root score for y; the rest of the argument is
that of Theorem I.1. The Lean development proves an existence form, one
positive lower-density constant for each target not divisible by three
(page 98). Claims checked against the print; proof not verified here.

## Scope and corpus use

The theorem is an effective form of
[[mazur_2026_positive_lower_density_predecessors/theorem_1_1|Mazur's
predecessor-density theorem]], whose constants are not effective, with a
clock added.
[[lau_2026_explicit_positive_lower_density/theorem_1_3|Lau's Theorem 1.3]]
reaches the same kind of statement with the explicit constant
t^(−25/11)/D_A at the clock 10.46; this theorem defines d_y by a recipe and
covers every clock above c_0. Either makes the dichotomy of
[[mazur_2026_positive_lower_density_predecessors/corollary_1_2|Mazur's
corollary]] effective. No corpus page consumes it.
