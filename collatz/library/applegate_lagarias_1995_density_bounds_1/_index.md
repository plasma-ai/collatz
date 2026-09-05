---
name: library/applegate_lagarias_1995_density_bounds_1
desc: |
  Applegate-Lagarias (1995), part I: tree-search density bounds -- pruned
  backward trees to depth 30 certify pi_a(x) >= x^0.65.
tags: []
sources: []
created: 2026-07-23T19:53:05Z
updated: 2026-09-05T00:54:50Z
---

# library/applegate_lagarias_1995_density_bounds_1

[[library/_index|..]]

[[library/applegate_lagarias_1995_density_bounds_1/applegate_lagarias_1995_density_bounds_1.pdf|applegate_lagarias_1995_density_bounds_1.pdf]]: ...

***

## Source

[[library/applegate_lagarias_1995_density_bounds_1/applegate_lagarias_1995_density_bounds_1.pdf|applegate_lagarias_1995_density_bounds_1.pdf]] is the canonical source.

## Digest and reading status

David Applegate and Jeffrey C. Lagarias, *Density bounds for the 3x+1
problem. I. Tree-search method*, Math. Comp. 64 (1995) 411-426 (AMS
open back issues, S0025-5718-1995-1270612-0; 16 pp.). For the shortcut
map T: exhaustive search of pruned backward trees to depth 30 gives
(1.302)^k <= n_k(a) <= (1.359)^k for the level-k counts of the inverse
tree, hence pi_a(x) >= x^0.65. Held as the tree-search opening of the
density-bound line this shelf carries forward (part II, then
krasikov_lagarias_2003); hook prospective -- no corpus claim consumes
the tree-search method itself. The nearest live front is
[[theory/g2_divergence/b1/_index|the b1 program's C-native
predecessor-pressure ladder]], the same backward-tree counting
mathematics rebuilt with exact Perron certificates.

Read status: unread — no consumer; the card summarizes Theorem 1.2's bound ((1.302)^k <= n_k(a) <= (1.359)^k, hence pi_a(x) >= x^0.65) without a clause-by-clause read, and the pages that open the held PDF are open leads, not consumers: L83's tree_search_cycle_root lead reads Theorem 1.2 and Theorem 2.1's proof (display (2.15)) off the source for a door route, and L191's tree_search_fence_bypass and L564's four_move_supply_weld leads cite it at survey grade; no claim consumes the tree-search method. Proofs not verified.
