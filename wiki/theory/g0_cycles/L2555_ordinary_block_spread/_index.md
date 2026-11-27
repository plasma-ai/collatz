---
name: theory/g0_cycles/L2555_ordinary_block_spread
desc: "An order inversion in a primitive ordinary block cycle forces a numerator spread of at least twice the sum of its slopes."
tags: []
sources: []
id: L2555
statement: |
  Let m>=3 be odd, b a nonzero odd integer, and w a primitive literal
  mx+b odd cycle consisting of d>=2 consecutive blocks with common
  counts (k,a). Write C_s for the block word numerators. If all actual
  phases are ordinary integers, then
  abs(b)*(max_s C_s-min_s C_s)>=2*(2^a+m^k).
  More generally, if their common reduced denominator is q, then
  abs(b)*q*(max_s C_s-min_s C_s)>=2*(2^a+m^k).
  Consequently no primitive ordinary unit-forcing 3x+1 cycle is a
  concatenation of two or more blocks each of counts (3,5).
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:13:25Z
updated: 2026-10-28T01:13:25Z
---

# theory/g0_cycles/L2555_ordinary_block_spread

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2555_ordinary_block_spread/_proof|_proof]]: A nonidentity permutation of distinct odd block boundaries reverses an ordered pair.

***

**Standing.** Author-recorded proof, tier 0, in
[_proof.md](_proof.md). This excludes a structural class of sources;
it does not establish balanced partitions for arbitrary cycles.

**Verification.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_traces/evidence/main.py`.
The exact checks replay the rational grid inequality and the offset-59
equality case. The universal bound follows from the written order argument.

## Roadmap

The stated bound is complete at author standing. The
[[research/g0_cycles/higher_support_literal_descent/source_traces/_index|large-spread source and unbalanced projection examples]]
describe the remaining ordinary decoding problem beyond its excluded range.
