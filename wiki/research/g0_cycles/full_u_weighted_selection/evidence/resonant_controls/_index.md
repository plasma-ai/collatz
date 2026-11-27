---
name: research/g0_cycles/full_u_weighted_selection/evidence/resonant_controls
desc: "Exact simultaneous-image, constant-block graph, resonant-order and clock-repair controls for the scoped selection arguments."
tags: []
sources: []
created: 2026-10-29T05:25:07Z
updated: 2026-10-29T05:35:49Z
---

# research/g0_cycles/full_u_weighted_selection/evidence/resonant_controls

[[research/g0_cycles/full_u_weighted_selection/evidence/_index|..]]

[[research/g0_cycles/full_u_weighted_selection/evidence/resonant_controls/main.py|main.py]]: ...

***

Run [main.py](main.py) from the repository root:

    uv run --no-sync python -O wiki/research/g0_cycles/full_u_weighted_selection/evidence/resonant_controls/main.py

The owner is [the resonant selection argument](../../resonant_selection.md).
Inputs are the literal template and positive words in
`wiki/theory/g0_cycles/L11060_anticycle_conductor_resonance/evidence/assets/template.json`
and the local `util/` implementation. Python uses exact integers and
fractions. A C++17 compiler builds the complete bounded constant-block
graph; the wrapper requires its exact edge count, unique cycle and full
shortcut replay to agree. Intermediate integer bounds are checked.
All Python obligations remain active under optimization.

The default run checks the following finite domains and certificates:

- The twisted phase sum on 300 deterministic signed-excess orders,
  all proper divisors of the conductor core, and the four prime images.
- One common ordinary seven-block window, with both physical tracks,
  all four integer images and unequal endpoints; truncated valuations
  at primes 5, 7 and 11 through exponent three; native control cycles.
- Every odd constant-block boundary from 844 through 18418738,
  giving 211207 edges and the sole cycle 27781,29287; fixed residues
  at the specified small moduli and full periods modulo 251 and 251 squared.
- The nine old pairs on $(4,6,6,7,5)$, complete enlarged clock graphs
  with coefficient denominators dividing 64 and actual next-letter
  integrality, for those pairs and parameters 45,85,87,111, and the compressed
  resonant order with 4543567 blocks.
- The finite portions and exact two-adic tails of the L11063 coefficient
  obstruction, both virtual clock-borrowing cycles, and both anchors
  on the macros $8,4^k$ for every k from zero through forty.

The run takes about a minute and under 0.2 GiB for the compiled graph.
Only the binary is written, under ignored `output/` or the selected
`--outdir`. The `--quick` flag keeps the same scope. No cache, private
scratch file, source census or independent verification is required.
The infinite-tail and arbitrary-modulus conclusions use the owner's
algebraic arguments; finite checks alone do not establish them.
