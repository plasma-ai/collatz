---
name: theory/models_computation/L11209_polynomial_value_consumer
title: "A fully paid polynomial useful-direction consumer"
desc: "A useful polynomial relation with a quadratic coefficient surcharge below the explicit threshold would force irrationality of the complete source."
tags: []
sources: []
id: L11209
statement: |
  For one fixed binary tape in L11178, let xi be its complete source.
  For unbounded positive integers n put d=ceil(3n/2), J=floor(9n/4),
  D=ceil(21n^2/25), and use L11207's polynomial kernel.
  Suppose constants C>=0 and 0<=eta<Cpol exist such that for each of
  those n there is an integral polynomial kernel tuple P of degree<=D,
  coefficient supremum<=2^(eta*n^2+C*n), and nonzero specialization whose
  primitive actual integral kernel vector has lambda_n odd, where
  Cpol=1645/16-(6297/100)log_2(3)>9781/3280.
  Then xi is irrational over Q. The complete primitive original pair has
  exact finite binary precision minus coefficient bit height at least
  (Cpol-eta)*n^2-O(n+log(n+1)). For a hypothetical one fixed positive
  ordinary original xi=M, log_2(M+1) is still charged; it is eventually
  smaller than this margin. This implication supplies no native acquisition.
status: proved
tier: 0
depends_on: [L11178, L11207]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T22:36:21Z
---

# A fully paid polynomial useful-direction consumer

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11209_polynomial_value_consumer/_proof|_proof]]: A useful polynomial relation with a quadratic coefficient surcharge below the explicit threshold would force irrationality of the complete source.

***

**Standing.** Author-recorded, tier 0; no independent whole-statement review.

The [proof](_proof.md) combines
[[theory/models_computation/L11178_quadratic_source_odd_conductor/_index|the exact useful conductor and whole source denominator]]
with [[theory/models_computation/L11207_polynomial_quadratic_kernel/_index|the explicit weighted specialization price]].
This is a conditional theorem. The
[[theory/models_computation/L11210_useful_polynomial_selection/_index|useful polynomial bound for the actual Thue source]]
is open; homogeneous small coefficients do not discharge it.

## Roadmap

The implication and its price accounting are complete as author-recorded
arguments. The useful-coset hypothesis, every unchanged-source native bridge,
and a strictly weaker classification against the campaign target remain open.
