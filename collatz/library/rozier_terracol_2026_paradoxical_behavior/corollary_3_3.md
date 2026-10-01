---
name: library/rozier_terracol_2026_paradoxical_behavior/corollary_3_3
title: "Corollary 3.3: a sufficient finiteness condition for Collatz"
desc: |
  Finiteness of all paradoxical finite segments implies universal positive-integer convergence.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-09-05T00:00:00Z
---

# Corollary 3.3: a sufficient finiteness condition for Collatz

[[library/rozier_terracol_2026_paradoxical_behavior/_index|Source digest]]

***

## Statement

If the set of all paradoxical finite Collatz segments is finite, then every positive integer eventually reaches 1 under the shortcut map.

“Paradoxical” has the exact definition and map convention in [[library/rozier_terracol_2026_paradoxical_behavior/theorem_3_2|Theorem 3.2's source-result page]]: a start greater than 2, at least one step, coefficient less than one, and endpoint at least as large as the start. Finiteness ranges over both starts and lengths, not merely segments within a bounded computational search.

## Source argument and limitation

**Read status: claims checked; proof not independently verified.** Corollary 3.3 and its short argument were read on page 10 of [arXiv v5](https://arxiv.org/pdf/2502.00948v5). The source argues contrapositively: an orbit avoiding 1 has a smallest term with infinite stopping time; Theorem 3.2 then produces infinitely many paradoxical segments. The theorem on which this argument depends has not been independently verified here.

The corollary supplies an implication, not the finiteness premise. It also does not assert that universal convergence implies finiteness. Computed segment lists and heuristic tail estimates therefore have to be assessed separately before being proposed as a way to discharge this sufficient condition.
