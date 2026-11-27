---
name: theory/g2_divergence/L8778_inverse_source_cylinder_cover
title: "Exact ternary covers for contracting inverse paths"
desc: "Finite ternary source cylinders describe literal inverse contractions with exact precision bounds."
tags: []
sources: []
id: L8778
statement: |
  For every depth D>=1, let C_(D,K) consist of the ternary unit source
  cylinders admitting an inverse odd-spine path whose intermediate exact
  valuations and terminal contraction threshold use at most K source digits.
  These sets are finite computable unions of cylinders, increase with K,
  and their union is precisely the set of ternary units admitting a finite
  strict-leading contracting inverse path. Every such path has total binary
  exponent a with 2^a<3^K. Every positive odd integer in a successful cylinder
  has a positive ordinary inverse ancestor with smaller original core.
  The unit 1 belongs to none of these covers. A fixed path can require a
  union of cylinders, not one residue class.
status: proved
tier: 0
depends_on: ["L8774"]
created: 2026-10-28T04:07:56Z
updated: 2026-10-28T04:20:01Z
---

# Exact ternary covers for contracting inverse paths

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L8778_inverse_source_cylinder_cover/_proof|_proof]]: Author-recorded argument with literal integer scope, dependency roles and controls.

***

**Standing.** Author-recorded by Plasma AI, tier 0. The argument and
exact checks have no independent review or formal verification. This is
not a proof of L528.

## How to verify

Read the [argument](_proof.md). The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/spine_contours/coverage/evidence/_index|shared local evidence]]
checks the finite witnesses and algebra at its stated scope; the quantified
conclusions use the written argument.

## Roadmap

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/spine_contours/coverage/_index|original-source coverage sketch]] states how this
result constrains the proposed descent and preserves the unresolved
minimum-conditioned supplier. No further obligation is claimed for this
statement beyond its author-recorded verification standing.
