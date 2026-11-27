---
name: research/spine_potential/g1_tower_kill_l527/nonlinear_values/coefficient_bodies/evidence/util
title: Exact coefficient-body arithmetic
desc: |
  Rational kernel, polygon, all-root, correction-product and signed-control helpers used by the owning evidence entry point.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# Exact coefficient-body arithmetic

***

These modules are called by the [owning entry point](../_index.md). They reconstruct full integer kernels and rational quotient bodies; outputs are disposable, and every mathematical check raises on failure even when Python optimization is enabled. The generators state their finite parameter domains in code and in the [test account](../../finite_tests.md).
