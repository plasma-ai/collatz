---
name: theory/models_computation/L9568_binary_macro_exclusion
desc: "The explicit positive-integer exclusion for infinite concatenations of the two five-odd seven-step macro words remains open."
tags: []
sources: []
id: L9568
statement: |
  No positive integer has an infinite 3x+1 shortcut parity word
  belonging to {1101110,1110110}^N. Equivalently, the least positive
  source mu_bin(j) of any j-block prefix tends to infinity as j tends
  to infinity. Eventually periodic macro codes are already excluded;
  the arbitrary nonperiodic case is the open assertion.
status: open
depends_on: ["L9567"]
created: 2026-10-28T14:40:00Z
updated: 2026-10-28T17:44:44Z
---

# theory/models_computation/L9568_binary_macro_exclusion

[[theory/models_computation/_index|..]]

***

**Standing.** Open. Neither the exclusion nor a positive integer counterexample is established.

The [[research/record_depth_duality/escaping_images/record_clocks/_index|record-clock sketch]] states the complete conditional boundedness argument and its gaps. Its [[research/record_depth_duality/escaping_images/record_clocks/evidence/_index|executable evidence]] reconstructs the finite witnesses; it does not prove a uniform bound.

**Dependency role.** [[theory/models_computation/L9567_binary_macro_interface/_index|L9567]] identifies this exclusion with an unbounded least-positive-source floor and excludes only eventually periodic macro codes.

## Roadmap

The [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/_index|source-certificate analysis]]
proves an exact stopped-ceiling dictionary and limits full-language scalar
enclosures. Source-dividing carry graphs and a contraction filter still lack
actual-source coverage. These results leave this exclusion open.

Prove a uniform unbounded source floor through arbitrary nonperiodic concatenation, or exhibit one fixed positive integer whose entire parity word stays in the grammar. Finite CRT lifts do neither.
