---
name: theory/g0_cycles/L2129_boundary_height_sufficiency
desc: "Boundary heights do not capture every ordinary strip target: a forcing-47 source requires interior heights."
tags: []
sources: []
id: L2129
statement: |
  For every positive odd integer d and primitive positive ordinary
  3x+d source of length 2t and total 2a, with positive integers
  t,a satisfying 3^t<2^a<4^t
  and nonconstant absolute half-height H, suppose its normalized
  strip admits a closed integer q with 0<=q_i<=H_i,
  v_i=alpha_i+q_(i+1)-q_i>=1, and an ordinary literal forcing-d
  target with exponent word v. Then some such ordinary target
  uses only q_i in {0,H_i}.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T00:45:00Z
updated: 2026-10-27T00:50:57Z
---

# theory/g0_cycles/L2129_boundary_height_sufficiency

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2129_boundary_height_sufficiency/_refutation|_refutation]]: Complete boundary-word residues and a literal interior target for the same primitive forcing-47 source.

***

The [refutation](_refutation.md) exhausts the boundary choices of one
ordinary forcing-47 source and exhibits a target using interior
heights. Rotating the cut cannot restore a boundary target.

**Standing.** Author-recorded refutation, tier 0. This refutes the
general odd-forcing statement, not its unit-forcing specialization
or the original scoped selector. It identifies a necessary enlargement
of that attempted general construction.

## Roadmap

The full-strip integrality consumer
[[theory/g0_cycles/L2123_dyadic_strip_target_consumer/_index|L2123]]
allows interior heights. Its ordinary unit-source supplier is open;
the successful interior witness is a tested repair, not that supplier.
