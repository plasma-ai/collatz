---
name: theory/models_computation/L5871_cyclic_boundary_terminal_decoder
title: "L5871 \u2014 terminal recovery from cyclic boundary congruences"
desc: "Modulo 21 corrections at length-two or length-three source blocks force any terminal image to have a terminal source."
tags: []
sources: []
id: L5871
statement: |
  Let a complete shortcut 3x+1 positive integer cycle be partitioned
  cyclically into blocks of length 2 or 3. Let a complete target cycle
  have corresponding boundary states. If every target boundary state
  minus the corresponding source boundary state lies in 21Z and the
  target is the terminal orbit {1,2}, then the source is terminal.
  The target block lengths may vary. More generally, for source blocks
  of lengths at most h>=1, the same conclusion holds with 21 replaced
  by any odd M>3^(h+1)-2^(h+1). [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T10:17:11Z
---

# L5871 — terminal recovery from cyclic boundary congruences

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5871_cyclic_boundary_terminal_decoder/_proof|_proof]]: Modulo 21 corrections at length-two or length-three source blocks force any terminal image to have a terminal source.

***

This supplies terminal recovery for a whole-cycle arithmetic condition. It leaves full target integrality and the existence of a shorter replacement open.

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent
review or formal verification is asserted. The
[[theory/models_computation/L5871_cyclic_boundary_terminal_decoder/_proof|proof gives the complete argument and its scope]].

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
