---
name: research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/code_bridges/util
desc: Exact word, potential, dyadic-head and Haar-measure computations shared by the local evidence entrypoint.
tags: []
sources: []
created: 2026-10-27T04:13:59Z
updated: 2026-12-03T23:31:41Z
---

# research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/code_bridges/util

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/code_bridges/_index|..]]

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/code_bridges/util/bridge_checks.py|bridge_checks.py]]: ...

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/code_bridges/util/measure_checks.py|measure_checks.py]]: ...

***

Two modules that the evidence entry point of the parent folder imports.
Neither is run by itself.

- `bridge_checks.py`: exact finite checks for the bridges at negative
  centers and for capped optimality: the identities, the finite
  obstructions, the ordinary realizers and the controls on the map. It
  needs no library file, no cache and no private input, and its checks
  stay active under `-O`. The statements for all sizes are proved on
  L1553 and L1554.
- `measure_checks.py`: finite, exact certificates for the means of the
  inverse codes, also safe under `-O`.
