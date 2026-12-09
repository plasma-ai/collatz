---
name: theory/models_computation/burst_compression/L9963_point_and_degree_polynomial_recovery
title: "Point independence can be recovered without increasing degree"
desc: "Primitive polynomial elimination and predictable degree restore rational-point independence at the original degree, without a height bound."
tags: []
sources: []
id: L9963
statement: |
  Let T be a polynomial matrix over Q, let q be rational, and let B_1,...,B_r be integral polynomial kernel rows independent over Q(Y), each of degree at most D. There exist r integral polynomial rows in the same ambient kernel, each of degree at most D, whose values at q are independent. The conclusion makes no coefficient-height or paid-evaluation assertion.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T22:00:00Z
updated: 2026-12-09T08:08:24Z
---

# Point independence can be recovered without increasing degree

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L9963_point_and_degree_polynomial_recovery/_proof|_proof]]: Complete author argument with the arithmetic scope and missing quantitative inputs stated.

***

The [proof](_proof.md) combines primitive fraction-free point elimination with reduction of a module containing the original rows. [[theory/models_computation/burst_compression/L9964_same_space_integral_height_repair/_index|An exact basis-height failure and same-space repair]] show why its missing height assertion matters.

## Roadmap

The stated degree-preserving rational-point recovery theorem is closed at author standing (tier 0; no independent review or Lean formalization). Supplying the missing height control required by [[theory/models_computation/burst_compression/L9965_cofinal_paid_ghost_supplier/_index|the open cofinal paid ghost supplier L9965]] remains open.
