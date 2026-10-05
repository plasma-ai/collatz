---
name: research/g2_divergence/c2/level4_barrier_bracket_l164/doors/tighten_the_ceiling
desc: |
  Door on L164: lower the level-4 ceiling 1 + log2(44769/50000) by
  finding a better steering schedule. Single- and pair-move local
  search is exhausted (independent runs converge to the same raw
  Perron value, winner pair-stable); untried move classes remain --
  triples, annealing-style walks, structured lifts of level-3
  runners-up. Open.
tags: []
sources: []
status: open
created: 2026-07-23T22:05:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/c2/level4_barrier_bracket_l164/doors/tighten_the_ceiling

[[research/g2_divergence/c2/level4_barrier_bracket_l164/doors/_index|..]]

***

**Target.** A steering schedule on the 27 available classes mod 81
whose Perron ratio beats 44769/50000, lowering the certified ceiling
1 + log2(lam) below 0.8406 -- or evidence that the current schedule
is optimal among schedules, which would harden the ceiling into a
candidate value for gamma*_4 itself.

**What the search has already ruled out.** The certified schedule is
the winner of the P2 steering search (3000 restarts, live coordinates
only -- the schedule's 18 non-trap coordinates; trap-child
coordinates are fixed, which scopes the search without weakening
verification, since the certificate is re-checked on the full
81-state automaton). The winner is locally optimal under single-lift
moves and under all pair moves (pair-stable), and independent search
runs converge to the identical raw Perron value 0.89537502... --
strong evidence the SINGLE/PAIR local landscape around the winner is
exhausted, and only that.

**Untried move classes.** Triple moves (the first move class not
swept); deterministic annealing-style walks that accept temporary
Perron regressions to cross valleys; and structured lifts of the
level-3 runner-up schedules -- the level-3 search produced near-winner
schedules whose lifts mod 81 populate a very different region of the
schedule space than the level-4 winner's basin.

**Why it matters.** The ceiling is the search-best endpoint of the
bracket, named as such in the claim. Every improvement propagates
directly: a smaller lam sharpens the barrier consequence (d) of the
claim, and narrows the gap toward the floor 321/500 that the
missing-ingredient analysis (L151, this theme) prices against.

**Status.** Open: singles and pairs exhausted; richer move classes
untried by any engine.
