---
name: research/g2_divergence/c2/congruence_counting_class_l15/doors/raise_the_certified_ladder
desc: |
  Open door: push the certified fixed-game exponent ladder -- higher
  levels k, bigger Bellman search caps, richer weight seeds -- toward
  the decisive sup question sup_k gamma*_k = 1. The k = 4 two-sided
  bracket and the realization caps at k = 2, 3 bound the arena; the
  windowed schema (L58) is the proven way to extend rungs without
  leaving the class.
tags: []
sources: []
status: open
created: 2026-07-23T20:15:00Z
updated: 2026-10-07T21:02:06Z
---

# research/g2_divergence/c2/congruence_counting_class_l15/doors/raise_the_certified_ladder

[[research/g2_divergence/c2/congruence_counting_class_l15/doors/_index|..]]

***

**Status: open.**

**The approach.** The table on [_proof.md](../../../../../../theory/g2_divergence/c2/L15_congruence_counting_class/_proof.md) is cut off by
its search caps (e <= 14, o <= 9, 30 Bellman rounds), which bind at
k = 3, 4. Raising the caps, seeding the Bellman iteration with better
weight vectors, or moving to higher levels k raises the certified
rungs; the level state space is 3^k, so the direct game stays
computable well past k = 4. Two proven structural facts frame the
climb. Downward pressure: realization barriers (siblings L88, L89,
L113, filed separately) cap the level optima -- gamma*_2 <=
log2(191/125) < 0.6118 and gamma*_3 < 0.7875 -- so no amount of search
at k = 2 or 3 passes those lines. Upward pressure: the certified floor
provably rises somewhere between k = 2 and k = 9, since the windowed
k = 9 rung 6887/10000 (L58) exceeds the k = 2 cap (the k = 4 floor of
L164 already does).

**The decisive question.** Does sup_k gamma*_k = 1? Either answer is
structural: yes means congruence counting alone certifies trees of
full polynomial growth (and the co-completeness barrier of L16
self-strengthens toward x^{1-o(1)}); no means a uniform sub-1 barrier
holds across all levels, a wall for the entire method family. The
freshest data points are a two-sided k = 4 bracket (gamma*_4 in
[0.6420, 0.8406), the floor already above the k = 2 cap -- the
bracket claim L164, this theme) and the monotone model-projection
structure on the barrier side (L113, with the realization-barrier
siblings). Named concrete moves: push the k = 4 floor past the k = 3
cap 0.7875 (the next cross-level comparison), and tighten the k = 4
ceiling through L164's tighten_the_ceiling door (triples,
annealing-style walks, lifted level-3 runners-up -- exhaustive sweeps
are out of reach at k = 4, per L432).

**Why this door stays on this claim.** gamma*_k is this claim's
object; every rung raised here mechanically strengthens the barrier
theorems downstream (the certified exponent gamma-hat of L16's
falsifier and of L57's threshold theorem) with no new argument.
