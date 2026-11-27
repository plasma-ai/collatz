---
name: theory/g0_cycles/L2106_integer_zero_height_return/evidence
desc: "Exact finite checks of integer cone entry, zero-height rounding, physical endpoints and long pump lifts."
tags: []
sources: []
created: 2026-10-26T08:59:22Z
updated: 2026-10-26T08:59:22Z
---

# theory/g0_cycles/L2106_integer_zero_height_return/evidence

[[theory/g0_cycles/L2106_integer_zero_height_return/_index|..]]

[[theory/g0_cycles/L2106_integer_zero_height_return/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/theory/g0_cycles/L2106_integer_zero_height_return/evidence/main.py`.
The shared `tools.Checker` makes every failed obligation return a nonzero
status, including under optimized Python.

The helper and compact pump input live in
`wiki/research/g0_cycles/coupled_height_excursions/evidence/`.
The arithmetic uses integers and exact fractions. A bounded actual-pair scan
has $3\le H_0\le9$, positive odd $r$ with $3r<2^{H_0}-1$, odd
$1\le Y\le257$, and a cap of 80 steps to the first negative height.
It checks all 641 qualifying small returns, including 164 through zero,
and all three possible entrance states. It does not infer a universal
theorem from this finite scan.

Least and next ordinary lifts of the retained pump are checked at
0, 1, 2, 16, 64 and 128 repetitions, through 2229 steps and a 3538-bit
least start. Every intermediate literal valuation, normalized integer
coordinate, rounded residual and scaled closing boundary is checked.
The rational reference is separately checked to lose the cone at a zero
landing, confirming that the integer hypothesis changes the argument.
The evidence runs in seconds; the universal warrant is the prose proof.
