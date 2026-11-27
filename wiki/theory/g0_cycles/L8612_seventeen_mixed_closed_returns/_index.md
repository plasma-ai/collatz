---
name: theory/g0_cycles/L8612_seventeen_mixed_closed_returns
desc: "Closed mixed-source returns repay both count clocks and the intercept in additional slope-seventeen families."
tags: []
sources: []
id: L8612
statement: |
  Use source labels R_s=(1^s,2,2), s in {0,1,2}, and charts
  Y=17*2^h*3^j*w+b at x=18w+1. The twenty-three rows displayed
  in the proof are exact affine identities. Every closed path in
  these rows matches the source's total odd and division counts.
  If a positive nontrivial ordinary source cycle's primitive word admits such
  a path with at least one target exponent at least three, the path
  gives a positive nontrivial ordinary target of strictly smaller
  primitive rank (A-K, number of exponents above one). For a rational
  source, the target denominator divides the source denominator.
  In particular W=(1,-1,7/3) has closed generators 1, 2 0^d 2
  for d>=3, and 211 0^c 2 for c>=1. A cyclic concatenation containing
  either of the latter generators is strict. The last generator has
  counts (2c+14,4c+22) and target block count 6 for c=1, and 2c+3
  for c>=2, against source block count 2c+8. The exact connectors
  U --0^c2--> W, W --2 0^d 1--> U and W --2002--> U hold for
  c>=1,d>=2, with U=(1,0,3). Arbitrary paired coverage is not asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:32:22Z
updated: 2026-10-28T00:32:22Z
---

# theory/g0_cycles/L8612_seventeen_mixed_closed_returns

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8612_seventeen_mixed_closed_returns/_proof|_proof]]: Exact mixed-return rows, closed generator words, full-conductor integrality and primitive rank.

[[theory/g0_cycles/L8612_seventeen_mixed_closed_returns/evidence/_index|evidence/]]: Exact replay of every affine row, closed generator samples, rational fixtures and signed controls.

***

**Standing.** Author-recorded proof and exact executable evidence, tier 0.
These are conditional descents on explicitly closed paths, not a uniform
ordinary-source selector or a whole-pillar conclusion.

The construction repays the single ternary debt left by the zero-to-two
seam, and permits several such seams to concatenate. It extends the
[[theory/g0_cycles/L8610_seventeen_zero_run_descent/_index|three-state zero-run construction]]
inside the [non-one return argument](../../../research/g0_cycles/nonone_returns/_index.md).
The proof states the complete count and conductor conditions; a local
affine edge alone is not asserted to have native exponents on every source.

## How to verify

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L8612_seventeen_mixed_closed_returns/evidence/main.py
```

## Roadmap

The stated closed families are complete at author standing. Selecting
a strict closed path for every remaining ordinary paired source is open.
