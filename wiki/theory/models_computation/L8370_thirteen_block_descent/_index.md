---
name: theory/models_computation/L8370_thirteen_block_descent
title: "Thirteen moving-height blocks do not suffice"
desc: "The literal source 4934522710657 first descends below itself at its fourteenth ordinary-height valuation block."
tags: []
sources: []
id: L8370
statement: |
  For every positive odd integer x > 1, the accelerated map
  S(n) = (3n+1)/2^v2(3n+1) reaches 1 or a block boundary strictly below x
  within at most thirteen blocks. Each block starting at n > 1 uses
  k = floor(log2 n) and ends when its cumulative valuation first exceeds k;
  the computation stops immediately if it reaches 1.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T19:15:56Z
updated: 2026-10-27T19:15:56Z
---

# Thirteen moving-height blocks do not suffice

[[theory/models_computation/_index|..]]

[[theory/models_computation/L8370_thirteen_block_descent/_refutation|_refutation]]: All thirteen earlier boundaries exceed the same positive source, with exact block lengths and valuations.

[[theory/models_computation/L8370_thirteen_block_descent/evidence/_index|evidence/]]: Edge-by-edge replay of the positive source whose first block-boundary descent is fourteen.

***

**Statement.** The frontmatter fixes the literal positive-integer orbit,
changing height, strict crossing and first-descent conventions. A comparison
is with the original source, not the preceding block's start.

**Refutation.** At \(x=4934522710657\), the first thirteen complete
boundaries are all at least \(x\). The fourteenth boundary is
\(64516450421<x\). The [refutation](_refutation.md) gives every endpoint,
and the local evidence recomputes every edge and stopping time.

**Standing.** Author-recorded, tier 0. The evidence is an exact finite
calculation with two valuation implementations. It gives no independent
verification tier, counterexample to the sixteen-block statement, or
counterexample to Collatz.

**How to verify.** From the repository root, run
`uv run --no-sync python wiki/theory/models_computation/L8370_thirteen_block_descent/evidence/main.py`.
The check takes under one second and reads the retained boundary witness by
path. The shared helper is in the research evidence named below.

## Roadmap

The thirteen-block statement is refuted. The
[[research/models_computation/moving_height_blocks/_index|sixteen-block route and its separate fixed-endpoint variant]]
remain open beyond their stated finite tests.
