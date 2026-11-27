---
name: theory/models_computation/L5873_integral_local_swap_rigidity
title: "L5873 \u2014 rigidity of small integral swaps in a complete cycle"
desc: "An exact numerator defect makes every integral swap of blocks of length at most three trivial when the full conductor exceeds 171."
tags: []
sources: []
id: L5873
statement: |
  For a positive integer shortcut 3x+1 cycle word w=P U V S with
  nonempty U,V, let D=2^|w|-3^|w|_1 and
  kappa=(2^|U|-3^|U|_1)B(V)-(2^|V|-3^|V|_1)B(U).
  The periodic point of P V U S is integral iff D divides kappa.
  If |U|,|V|<=3 and D>171, this happens iff UV=VU, so the swap
  does not change w. Consequently no chain of such swaps preserving
  integrality at every intermediate whole cycle changes that word.
  This excludes neither larger blocks nor joint swaps with nonintegral
  intermediate words. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T10:17:11Z
---

# L5873 — rigidity of small integral swaps in a complete cycle

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5873_integral_local_swap_rigidity/_proof|_proof]]: An exact numerator defect makes every integral swap of blocks of length at most three trivial when the full conductor exceeds 171.

***

Small swaps cannot prepare a new deletion site while keeping each intermediate complete cycle integral in the stated conductor range.

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent
review or formal verification is asserted. The
[[theory/models_computation/L5873_integral_local_swap_rigidity/_proof|proof gives the complete argument and its scope]].

**Evidence.** The shared
[[research/models_computation/integer_geometry_transfers/cycle_compression/evidence/_index|exact checks reconstruct the witnesses and test the stated finite obligations]].
Run from the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/integer_geometry_transfers/cycle_compression/evidence/main.py
~~~

## Roadmap

The stated result is complete at author standing. It supplies no universal
integer-cycle selector. The
[[research/models_computation/integer_geometry_transfers/cycle_compression/_index|compression sketch identifies the remaining selection obligation]].
