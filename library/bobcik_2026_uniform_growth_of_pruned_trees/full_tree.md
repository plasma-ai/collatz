---
name: bobcik_2026_uniform_growth_of_pruned_trees/full_tree
title: "Full and pruned levels"
desc: |
  At exact depth the full count is at most eight times the pruned count.
tags: []
sources: []
created: 2026-12-24T17:23:56Z
updated: 2026-12-24T17:23:56Z
---

# Full and pruned levels

[[bobcik_2026_uniform_growth_of_pruned_trees/_index|Source digest]]

***

**Read status: claims checked.** Section 10.1, p. 20.

At each signed root prime to three, count all signed preimages at
exact depth $k$ and compare with the count after excluding starts
divisible by three. The source bounds the first by eight times
the second. Both include earlier visits.

The proof bounds how many paths can first encounter a multiple
of three at each depth and uses growth over blocks of four
steps. The [[../wiki/theory/models_computation/tao_power_rate/L15022_pruning_at_exact_depth/_index|sharp comparison]] reduces eight to two
and treats first visits as a separate assertion.
