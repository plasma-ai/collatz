---
name: theory/g0_cycles/L2785_small_error_clock_rigidity
desc: "Small additive carry error forbids erased ordinary steps and forces the height clock."
tags: []
sources: []
id: L2785
statement: |
  Suppose 2^e*x_next=3x+d with d>0 and positive integer e, and
  y_i=alpha*2^(-h_i)*x_i+d*epsilon_i,
  where 0<alpha<=1, h_i are nonnegative integers, and |epsilon_i|<=B with
  B>=1. Erasing this edge (y_next=y) requires y/d<=7B+alpha. If a literal
  target edge 2^f*y_next=3y+d with positive integer f is emitted and both target values divided by
  d are at least 3B+1, then f=e+h_next-h. Consequently an ordered cyclic
  zero-or-one-edge coupling of one primitive positive ordinary source
  traversal to exactly one primitive nontrivial ordinary target traversal,
  with B<=5, has no erased edges and preserves both odd and dyadic counts.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T10:38:05Z
updated: 2026-10-27T10:38:05Z
---

# theory/g0_cycles/L2785_small_error_clock_rigidity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2785_small_error_clock_rigidity/_proof|_proof]]: Dyadic separation and an elementary ordinary floor fix every small-error target clock.

***

This prevents a period reduction by the stated small-error construction.
It does not prevent a same-count maximum decrease, large errors, or a
different clock convention. The
[[research/g0_cycles/nonaffine_words/adaptive_clocks|adaptive-clock construction]]
has actual period decreases on changed-forcing controls, where the
normalized target values are small.

**Standing.** Author-recorded proof, tier 0. Read [_proof.md](_proof.md).
The [[research/g0_cycles/nonaffine_words/evidence/_index|exact evidence]]
checks the finite ordinary floor and the literal control witnesses; the
inequalities and their uniform scope are proved in the text.

## Roadmap

The stated rigidity result is complete at author standing. Large-error or
otherwise different state maps still require a full ordinary coverage proof.
