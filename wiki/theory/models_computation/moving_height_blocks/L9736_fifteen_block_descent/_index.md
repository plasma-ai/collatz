---
name: theory/models_computation/moving_height_blocks/L9736_fifteen_block_descent
desc: |
  L9736: fifteen-boundary descent is false; five explicit sources first descend at boundary sixteen.
tags: []
sources: []
id: L9736
statement: |
  For every positive odd integer x>1 there exists j with 1<=j<=15 such
  that B^j(x)<x, where B is the accelerated 3x+1 block stopped when its
  valuation sum first exceeds the starting height floor(log2 y), or at 1,
  with 1 absorbing.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T04:24:50Z
---

# theory/models_computation/moving_height_blocks/L9736_fifteen_block_descent

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9736_fifteen_block_descent/_refutation|_refutation]]: The exact sixteen-boundary calculation at 493122600554790303 refuting fifteen-boundary descent.

***

**Standing.** Refuted at author-recorded tier 0 by x=493122600554790303.
Its first fifteen boundary endpoints are at least x and its sixteenth is
21139580240621<x. The [_refutation.md](_refutation.md) exposes the full
boundary calculation. This does not refute sixteen-boundary descent.

**Provenance.** Four of the five retained source integers occur in
Eliahou, Fromentin, and Simonetto's [jump study, Section 2.1.2](https://arxiv.org/pdf/2107.11160v4).
Their convention is a shortcut jump, distinct from B; no novelty of those
integers is claimed. Every B-boundary assertion here is independently
recomputed by the author's exact checker.

**Evidence.** The
[[theory/models_computation/moving_height_blocks/evidence/_index|shared evidence retains all five exact sources and replays the moving clock]].

## Roadmap

The stated fifteen-boundary claim is refuted. The remaining question is
[[theory/models_computation/moving_height_blocks/L9738_sixteen_block_descent/_index|D16]],
which retains the original x and permits descent at any of its first sixteen
boundaries.
