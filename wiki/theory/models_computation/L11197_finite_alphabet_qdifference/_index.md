---
name: theory/models_computation/L11197_finite_alphabet_qdifference
title: "A finite alphabet obstruction to linear q-difference closure"
desc: "A nonperiodic finite alphabet multiplied by two positive exponential scales prevents a finite linear fixed-base difference equation."
tags: []
sources: []
id: L11197
statement: |
  Let 0<Q<1, let (zeta_k) take values in a finite subset of R without
  being ultimately periodic, let 0<alpha0<alpha1, and let c0*c1!=0.
  The formal series T(X)=sum_(k>=0) Q^binom(k,2)*zeta_k*
  (c0*alpha0^k+c1*alpha1^k)*X^k satisfies no identity
  sum_(j=0..m) R_j(X)T(Q^j X)=R(X) with rational functions over R
  and not all R_j zero. Consequently the complete paired Thue series
  G of L11198 belongs to no finite-dimensional R(X)-space stable
  under F(X)->F(QX). In particular it admits no finite rational
  linear fixed-Q difference system with forward evolution.
status: proved
tier: 0
depends_on: [L11198]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T17:23:08Z
---

# A finite alphabet obstruction to linear q-difference closure

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11197_finite_alphabet_qdifference/_proof|_proof]]: A dominant exponential scale forces an eventual finite-alphabet recurrence, hence periodicity.

***

**Standing.** Author-recorded, tier 0. The general finite alphabet lemma
has an elementary coefficient proof. Its consequence for the complete
source uses
[[theory/models_computation/L11198_paired_quadratic_conductor/_index|the exact paired identity]],
not a theorem about a single partial component.

The [[theory/models_computation/L11197_finite_alphabet_qdifference/_proof|proof]]
allows rational inhomogeneous terms and finitely many untwisted theta
auxiliaries. It addresses linear equations with one fixed Q. It says
nothing against branching transformations that change Q, nonlinear
equations or relations only at one value.

**Integrality and controls.** This is a formal-function result. It makes
no integer-orbit exclusion. Periodic alphabets, including periodic native
cycle clocks, fail its nonperiodicity hypothesis. An arithmetic application
still needs the unchanged original, useful nonvanishing and every price.

**How to verify.** Read the coefficient proof. The shared evidence's
`--part nonlinear_relations` checks the paired identity and the odd-half
equation as controls, and excludes explicitly bounded nonlinear boxes.
Those finite checks are not a proof of a general nonlinear obstruction.

## Roadmap

The fixed-base linear closure obstruction is proved. Useful value
relations and nonlinear functional closure remain open.
