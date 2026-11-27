---
name: theory/g0_cycles/L1105_far_cycle_spacing_counterexample
title: "A far rational cycle passes every integer spacing bound"
desc: "An exact positive primitive source-one 73-cycle passes all 2628 two-sided unit-spacing tests at a far cell."
tags: []
sources: []
id: L1105
statement: "There exists a primitive positive rational cycle of the shortcut 3x+1 map with A=73, K=46, reduced denominator 581794846086789331463 and minimum 22475745860862630277721/581794846086789331463. Its least positive Bezout choice is (h,u)=(29,46), with 2^u>3^h. For every pair of distinct states, if their maximal common forward parity length is r and their maximal common backward parity block contains o odd steps, then the absolute difference divided by 2^r*3^o is at least 667536653470799287211/581794846086789331463>1."
status: proved
tier: 0
depends_on: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T14:06:33Z
---

# A far rational cycle passes every integer spacing bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1105_far_cycle_spacing_counterexample/_proof|_proof]]: The exact parity word, rational point, and complete pairwise verification contract.

[[theory/g0_cycles/L1105_far_cycle_spacing_counterexample/evidence/_index|evidence/]]: Exact finite spacing and residue witnesses, replayed through the shared entry point.

***

## Statement and standing

The exact existence statement in the frontmatter has author standing,
tier 0. [_proof.md](_proof.md) gives the witness and its finite verification.
No independent or Lean verification is asserted.

The witness refutes the proposed exclusion of far cycles from positivity,
the actual unit-source word, and the real spacing bounds alone. Those bounds
are necessary for integer cycles, but the witness is rational, not integral.
It therefore does not refute L526 or the original far integer-cycle gap.
[[research/g0_cycles/integer_cycle_divisibility/spacing_limits|The scope analysis]]
also retains its actual minimum ordering and odd-run size bounds.

## Evidence

From the repository root, run `uv run --no-sync python wiki/theory/g0_cycles/L1105_far_cycle_spacing_counterexample/evidence/main.py`.
The full check reconstructs the point and all 2628 pairs, with exact integer
and rational arithmetic. It takes a few seconds and also replays the other
retained spacing controls. Its scope is finite.

## Roadmap

The witness is complete. Any renewed far-cell exclusion must use information
beyond these real lower bounds, or construct a different contradiction.
